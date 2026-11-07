"""Convert React SVG component packages (Open Peeps / Humaaans, both CC0) into plain SVG files.

The packages ship each body part as compiled JS: a tree of React.createElement(tag, {props}, ...children).
This parses that tree statically (the package code is never executed) and writes .svg files.

Usage: python3 -I tools/react_svg.py <open-peeps.tgz> <humaaans.tgz> <out_dir>
"""
import json, re, sys, tarfile, pathlib

KEEP_CAMEL = {"viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform", "patternUnits",
              "patternTransform", "clipPathUnits", "maskUnits", "maskContentUnits", "stdDeviation",
              "spreadMethod", "markerWidth", "markerHeight", "refX", "refY", "textLength", "lengthAdjust"}
SPECIAL = {"className": "class", "xlinkHref": "xlink:href", "xmlnsXlink": "xmlns:xlink", "xmlSpace": "xml:space"}


def attr_name(k):
    if k in SPECIAL:
        return SPECIAL[k]
    if k in KEEP_CAMEL:
        return k
    return re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), k)


class Parser:
    def __init__(self, src, env):
        self.s, self.i, self.env = src, 0, env

    def ws(self):
        while True:
            m = re.compile(r"\s+|/\*.*?\*/|//[^\n]*", re.S).match(self.s, self.i)
            if not m or m.end() == self.i:
                return
            self.i = m.end()

    def peek(self, t):
        self.ws()
        return self.s.startswith(t, self.i)

    def eat(self, t):
        self.ws()
        if not self.s.startswith(t, self.i):
            raise ValueError(f"expected {t!r} at {self.i}: {self.s[self.i:self.i + 60]!r}")
        self.i += len(t)

    def string(self):
        self.ws()
        q = self.s[self.i]
        j, out = self.i + 1, []
        while self.s[j] != q:
            if self.s[j] == "\\":
                out.append(self.s[j + 1]); j += 2
            else:
                out.append(self.s[j]); j += 1
        self.i = j + 1
        return "".join(out)

    def value(self):
        """Returns a str/number, a dict (nested object), or None for unresolved expressions."""
        self.ws()
        c = self.s[self.i]
        if c in "'\"":
            return self.string()
        if c == "`":
            j = self.s.index("`", self.i + 1)
            raw = self.s[self.i + 1:j]; self.i = j + 1
            return None if "${" in raw else raw
        if c == "{":
            return self.obj()
        m = re.compile(r"-?(\d+\.?\d*|\.\d+)(e-?\d+)?").match(self.s, self.i)
        if m:
            self.i = m.end(); return m.group(0)
        m = re.compile(r"[A-Za-z_$][\w$.]*").match(self.s, self.i)
        if m:
            self.i = m.end(); name = m.group(0)
            if self.peek("("):          # function call we don't evaluate
                depth = 0
                while True:
                    ch = self.s[self.i]
                    depth += ch == "("; depth -= ch == ")"; self.i += 1
                    if depth == 0: break
                return None
            return self.env.get(name.split(".")[-1]) if name not in ("true", "false", "null") else name
        raise ValueError(f"bad value at {self.i}: {self.s[self.i:self.i + 40]!r}")

    def obj(self):
        self.eat("{"); d = {}
        while not self.peek("}"):
            self.ws()
            if self.s[self.i] in "'\"":
                k = self.string()
            else:
                k = re.compile(r"[\w$]+").match(self.s, self.i).group(0)
                self.i += len(k)
            self.eat(":"); d[k] = self.value()
            if self.peek(","): self.eat(",")
        self.eat("}")
        return d

    def element(self):
        self.eat("React.createElement(")
        self.ws()
        if self.peek("React.Fragment"):
            self.i += len("React.Fragment"); tag = None
        else:
            tag = self.string()
        props = {}
        if self.peek(","):
            self.eat(",")
            if self.peek("null"): self.i += 4
            else: props = self.obj()
        children = []
        while self.peek(","):
            self.eat(",")
            if self.peek("React.createElement("):
                children.append(self.element())
            elif self.s[self.i] in "'\"":
                children.append(self.string())
            else:
                self.value()
        self.eat(")")
        return (tag, props, children)


def render(node, prefix):
    if isinstance(node, str):
        return node.replace("&", "&amp;").replace("<", "&lt;")
    tag, props, children = node
    inner = "".join(render(c, prefix) for c in children)
    if tag is None:
        return inner
    attrs = []
    for k, v in props.items():
        if v is None or k in ("key", "ref"):
            continue
        if isinstance(v, dict):  # style object
            v = ";".join(f"{attr_name(a)}:{b}" for a, b in v.items() if b is not None)
        v = str(v)
        if k == "id":
            v = prefix + re.sub(r"[^\w-]+", "-", v)
        v = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#{prefix}{re.sub(r'[^\w-]+', '-', m.group(1))})", v)
        if k == "xlinkHref" and v.startswith("#"):
            v = "#" + prefix + re.sub(r"[^\w-]+", "-", v[1:])
        attrs.append(f'{attr_name(k)}="{v.replace(chr(34), "&quot;")}"')
    a = (" " + " ".join(attrs)) if attrs else ""
    return f"<{tag}{a}>{inner}</{tag}>" if inner else f"<{tag}{a}/>"


def component_root(src):
    """Position of the first createElement inside the component body (skips the Config object)."""
    m = re.search(r"(=>\s*|return\s*\(?\s*)React\.createElement\(", src)
    return m.start() + len(m.group(1))


def svg_doc(body, viewbox):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="{viewbox}">{body}</svg>\n')


def open_peeps(tgz, out):
    t = tarfile.open(tgz)
    manifest = {}
    for name in sorted(t.getnames()):
        m = re.match(r"package/build/((?:body/\w+|head|face|beard|accessory))/(\w+)\.js$", name)
        if not m or m.group(2) == "index":
            continue
        cat, part = m.groups()
        src = t.extractfile(name).read().decode()
        env = {k: v.strip("'\"") for k, v in
               re.findall(r"(\w+) = _\w+ === void 0 \? (\"[^\"]*\"|'[^']*') : _\w+", src)}
        vb = re.search(r"viewBox:\s*['\"]([^'\"]+)['\"]", src)
        p = Parser(src, env); p.i = component_root(src)
        body = render(p.element(), f"op-{part}-")
        (out / cat).mkdir(parents=True, exist_ok=True)
        (out / cat / f"{part}.svg").write_text(svg_doc(body, vb.group(1) if vb else "0 0 1000 1000"))
        manifest[f"{cat}/{part}"] = {"viewBox": vb.group(1) if vb else None, "colors": env}
    # per-type nudges the Effigy (bust) composer applies, e.g. hair "Bun" -> translate(-20 -30)
    eff = t.extractfile("package/build/Effigy.js").read().decode()
    offsets = {}
    for fn, key in (("createHair", "head"), ("createHead", "body"), ("createBeard", "beard"),
                    ("createAccessory", "accessory")):
        i = eff.index(f"var {fn}"); j = eff.find("var create", i + 10)
        block = eff[i:j if j > 0 else None]
        offsets[key] = dict(re.findall(r"\.type === \"(\w+)\"\) \{\s*return React\.createElement\(\"g\", "
                                       r"\{ transform: '([^']+)' \}", block))
    (out / "manifest.json").write_text(json.dumps({"parts": manifest, "effigy_offsets": offsets}, indent=1))
    return len(manifest)


def humaaans(tgz, out):
    """Parts keep the Human composer's coordinate system: every file uses the full-figure viewBox, so
    stacking head + torso + bottom (same size, same position) yields a complete character."""
    place = {"head": "translate(82,0)", "torso": "translate(22,82)", "standing": "translate(0,187)",
             "sitting": "translate(0,187)"}
    t = tarfile.open(tgz)
    n = 0
    for name in sorted(t.getnames()):
        m = re.match(r"package/lib/body-parts/(\w+)/(\w+)\.js$", name)
        if not m:
            continue
        cat, part = m.groups()
        src = t.extractfile(name).read().decode()
        p = Parser(src, {}); p.i = component_root(src)
        body = render(p.element(), f"hu-{cat}-{part}-")
        (out / cat).mkdir(parents=True, exist_ok=True)
        if cat == "scene":
            doc = svg_doc(body, "0 0 1000 800")   # refit by bbox pass
        else:
            h = 400 if cat == "sitting" else 480
            dy = 24 if cat == "sitting" else 31
            doc = svg_doc(f'<g transform="translate(40,{dy})"><g transform="{place[cat]}">{body}</g></g>', f"0 0 380 {h}")
        (out / cat / f"{part}.svg").write_text(doc)
        n += 1
    return n


if __name__ == "__main__":
    op_tgz, hu_tgz, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
    print("open-peeps parts:", open_peeps(op_tgz, out / "open-peeps"))
    print("humaaans parts:", humaaans(hu_tgz, out / "humaaans"))
