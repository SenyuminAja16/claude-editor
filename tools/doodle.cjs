#!/usr/bin/env node
/* Doodle skin: redraw every SVG shape of HyperFrames sub-compositions with rough.js.
 *
 * Usage: node tools/doodle.cjs <compositions-dir> [--skip chrome,captions] [--boil 0.1]
 *
 * - Each <rect|circle|ellipse|line|polygon|polyline|path .../> outside <defs> becomes
 *   <g {same attributes minus geometry} class="... r-TAG"> with N seeded rough variants
 *   (<g class="CID-rv0">, -rv1, -rv2). The scene timeline flips between them every --boil
 *   seconds (deterministic "line boil"); nothing is random at render time.
 * - Shapes with data-norough (e.g. DrawSVG targets, textPath arcs) keep their tag and only gain class r-TAG.
 * - Selectors in the scene script that name a bare tag ("#x rect") are rewritten to ".r-rect".
 * Big filled shapes get a light pencil hachure on top.
 */
const fs = require("fs");
const path = require("path");
const rough = require("./vendor/rough.cjs.js");

const args = process.argv.slice(2);
const dir = args[0];
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const skip = new Set(opt("--skip", "chrome,captions").split(","));
const BOIL = parseFloat(opt("--boil", "0.1"));
const N = 3;
const INK = opt("--ink", "#1D3557");
const gen = rough.generator();

const TAGS = "rect|circle|ellipse|line|polygon|polyline|path";
const GEOM = {
  rect: ["x", "y", "width", "height", "rx", "ry"], circle: ["cx", "cy", "r"], ellipse: ["cx", "cy", "rx", "ry"],
  line: ["x1", "y1", "x2", "y2"], polygon: ["points"], polyline: ["points"], path: ["d"],
};

function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return (h >>> 0) % 100000 + 1; }
function parseAttrs(s) { const a = {}; s.replace(/([:\w-]+)\s*=\s*"([^"]*)"/g, (_, k, v) => { a[k] = v; }); return a; }
const num = (v, d = 0) => (v === undefined || v === "" ? d : parseFloat(v));

function roundRect(x, y, w, h, rx, ry) {
  rx = Math.min(rx, w / 2); ry = Math.min(ry || rx, h / 2);
  return `M${x + rx} ${y} H${x + w - rx} A${rx} ${ry} 0 0 1 ${x + w} ${y + ry} V${y + h - ry} A${rx} ${ry} 0 0 1 ${x + w - rx} ${y + h} ` +
    `H${x + rx} A${rx} ${ry} 0 0 1 ${x} ${y + h - ry} V${y + ry} A${rx} ${ry} 0 0 1 ${x + rx} ${y} Z`;
}

function bbox(tag, a) {
  switch (tag) {
    case "rect": return [num(a.width), num(a.height)];
    case "circle": return [2 * num(a.r), 2 * num(a.r)];
    case "ellipse": return [2 * num(a.rx), 2 * num(a.ry)];
    case "line": return [Math.abs(num(a.x2) - num(a.x1)), Math.abs(num(a.y2) - num(a.y1))];
    default: {
      const ns = (a.d || a.points || "").match(/-?\d*\.?\d+/g) || [];
      const xs = ns.filter((_, i) => i % 2 === 0).map(Number), ys = ns.filter((_, i) => i % 2 === 1).map(Number);
      if (!xs.length) return [0, 0];
      return [Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)];
    }
  }
}

function drawable(tag, a, o) {
  switch (tag) {
    case "rect": {
      const x = num(a.x), y = num(a.y), w = num(a.width), h = num(a.height), rx = num(a.rx, num(a.ry));
      return rx > 0 ? gen.path(roundRect(x, y, w, h, rx, num(a.ry, rx)), o) : gen.rectangle(x, y, w, h, o);
    }
    case "circle": return gen.circle(num(a.cx), num(a.cy), 2 * num(a.r), o);
    case "ellipse": return gen.ellipse(num(a.cx), num(a.cy), 2 * num(a.rx), 2 * num(a.ry), o);
    case "line": return gen.line(num(a.x1), num(a.y1), num(a.x2), num(a.y2), o);
    case "polygon": case "polyline": {
      const ns = (a.points.match(/-?\d*\.?\d+/g) || []).map(Number); const pts = [];
      for (let i = 0; i + 1 < ns.length; i += 2) pts.push([ns[i], ns[i + 1]]);
      return tag === "polygon" ? gen.polygon(pts, o) : gen.linearPath(pts, o);
    }
    case "path": return gen.path(a.d, o);
  }
}

function variant(tag, a, seed) {
  const [w, h] = bbox(tag, a);
  const size = Math.max(w, h);
  const fillAttr = a.fill;
  const hasFill = tag !== "line" && tag !== "polyline" && fillAttr !== "none";
  const base = { seed, roughness: size < 40 ? 0.45 : size < 160 ? 0.9 : 1.25, bowing: size < 40 ? 0.4 : 1.1,
    preserveVertices: tag === "path" && size < 120, maxRandomnessOffset: size < 40 ? 0.8 : 2 };
  let out = "";
  if (hasFill) {
    const d = drawable(tag, a, { ...base, fill: "#000", fillStyle: "solid", stroke: "none" });
    for (const s of d.sets) if (s.type === "fillPath") out += `<path d="${gen.opsToPath(s)}" stroke="none"/>`;
  }
  const outline = drawable(tag, a, { ...base, stroke: "#000", disableMultiStroke: size < 40 });
  for (const s of outline.sets) if (s.type === "path") out += `<path d="${gen.opsToPath(s)}" fill="none"/>`;
  if (hasFill && /^#[0-9a-f]{3,6}$/i.test(fillAttr || "") && w * h > 22000 && tag !== "path") {
    const hd = drawable(tag, a, { ...base, fill: INK, fillStyle: "hachure", hachureGap: 16, hachureAngle: -41, fillWeight: 2, stroke: "none" });
    for (const s of hd.sets) if (s.type === "fillSketch") out += `<path d="${gen.opsToPath(s)}" fill="none" stroke="${INK}" stroke-width="2" opacity="0.16"/>`;
  }
  return out;
}

function addClass(attrStr, cls) {
  if (/\sclass="/.test(attrStr)) return attrStr.replace(/\sclass="([^"]*)"/, (_, c) => ` class="${c} ${cls}"`);
  return `${attrStr} class="${cls}"`;
}

function processFile(file) {
  let src = fs.readFileSync(file, "utf8");
  const cid = (src.match(/data-composition-id="([^"]+)"/) || [])[1];
  if (!cid || skip.has(cid)) return null;
  // keep <defs> and <script> untouched while converting shapes
  const keep = [];
  const stash = (m) => { keep.push(m); return `\u0000${keep.length - 1}\u0000`; };
  src = src.replace(/<defs>[\s\S]*?<\/defs>/g, stash).replace(/<script>[\s\S]*?<\/script>/g, stash);
  let n = 0;
  src = src.replace(new RegExp(`<(${TAGS})\\b([^>]*?)\\/>`, "g"), (m, tag, attrStr) => {
    const a = parseAttrs(attrStr);
    if (/\sdata-norough\b/.test(attrStr)) return `<${tag}${addClass(attrStr, "r-" + tag)}/>`;
    if (tag === "path" && !a.d) return m;
    const rest = attrStr.replace(/([:\w-]+)\s*=\s*"([^"]*)"/g, (all, k) => (GEOM[tag].includes(k) ? "" : all));
    const base = hash(`${cid}:${n++}`);
    let inner = "";
    for (let k = 0; k < N; k++) {
      inner += `<g class="${cid}-rv${k}"${k ? ' opacity="0"' : ""}>${variant(tag, a, base + k * 7919)}</g>`;
    }
    return `<g${addClass(rest, "r-" + tag)}>${inner}</g>`;
  });
  src = src.replace(/\u0000(\d+)\u0000/g, (_, i) => keep[+i]);
  // scripts: bare-tag selectors -> .r-tag; inject line boil before the timeline is registered
  src = src.replace(/<script>([\s\S]*?)<\/script>/g, (_, js) => {
    js = js.replace(/"([^"]*)"/g, (all, s) => {
      if (!/[#.\s>]/.test(s) || /^[\w.()-]+$/.test(s) && !/\s/.test(s)) return all;
      return `"${s.replace(new RegExp(`(^|[\\s>,])(${TAGS})(?=$|[\\s,:.\\[>])`, "g"), "$1.r-$2")}"`;
    });
    const boil = `
      for (let i = 0; i * ${BOIL} < D + ${BOIL}; i++) {
        for (let k = 0; k < ${N}; k++) tl.set(".${cid}-rv" + k, { opacity: i % ${N} === k ? 1 : 0 }, +(i * ${BOIL}).toFixed(3));
      }
      window.__timelines[`;
    js = js.replace(/\n\s*window\.__timelines\[/, boil);
    return `<script>${js}</script>`;
  });
  fs.writeFileSync(file, src);
  return [cid, n];
}

const res = fs.readdirSync(dir).filter((f) => f.endsWith(".html")).map((f) => processFile(path.join(dir, f))).filter(Boolean);
console.log("doodle:", res.map(([c, n]) => `${c}:${n}`).join(" "));
