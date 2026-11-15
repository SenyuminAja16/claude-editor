#!/usr/bin/env python3
"""Cek duplikat konten: apakah topik/narasi/visual sebuah short sudah pernah dibuat di episode sebelumnya.

Dua mode:
  1) Saat memilih topik (sebelum video dibuat):
       python3 tools/cek_duplikat.py --topik "Longyearbyen dilarang mati" [--negara no]
     Mencari di SEMUA episode semua pilar (judul ID/EN, slug, meta.topik, negara).
  2) Saat produksi (dipanggil tools/produce.sh, setelah build):
       python3 tools/cek_duplikat.py <video-dir> [--strict]
     Membandingkan dengan SEMUA episode sebelumnya di pilar yang sama. Menulis renders/duplikat.md.
     --strict: exit 1 bila ada GAGAL.

Topik boleh diulang, asal sudut, narasi, dan visualnya benar-benar baru (aturan: guidelines/pemilihan-topik.md →
"Topik ulang"). Tandai di meta.json:  "topik": "...",  "ulang_dari": "001-...",  "sudut_baru": "apa yang beda".
Perbandingan narasi/visual selalu per bahasa yang sama (ID vs ID, EN vs EN); pasangan ID+EN satu video memang berbagi topik.
"""
import hashlib, json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parents[1]
STOP = set("""di ke dari yang dan atau ini itu ada tidak tak bisa harus cuma hanya kok untuk dengan pada dalam jadi
kenapa mengapa bagaimana apa siapa sebuah satu para the a an of in on to is are was be you your it its and or for with
why how what this that no not only can cannot must at by from as""".split())
TOPIC_THR = 0.5      # kemiripan kata kunci judul/topik → dianggap topik sama
VO_FAIL, VO_WARN = 0.35, 0.20   # kemiripan narasi (3-gram kata)
LAYOUT_MAX, ICON_MAX = 0.5, 0.3  # batas tumpang-tindih visual untuk topik ulang
GAP_MIN = 30          # jarak minimal episode untuk topik ulang (±1 bulan pada 1 video/hari)


def words(t):
    return re.findall(r"\w+", (t or "").lower())


def keys(t):
    return {w[:5] for w in words(t) if w not in STOP and len(w) > 2 and not w.isdigit()}


def L(v, lang):
    return v.get(lang, "") if isinstance(v, dict) else (v or "")


def load(v):
    j = lambda p: json.loads(p.read_text()) if p.exists() else {}
    meta, cfg = j(v / "meta.json"), j(v / "composition/script.json")
    return {"dir": v, "name": v.name, "num": int(re.match(r"[LS]?(\d{3})", v.name).group(1)), "meta": meta, "cfg": cfg,
            "build": {g: j(v / f"composition/build-{g}.json") for g in ("id", "en")}}


def topic_keys(x):
    m = x["meta"]
    t = " ".join([L(m.get("title", {}), "id"), L(m.get("title", {}), "en"), m.get("topik", ""),
                  re.sub(r"^[LS]?\d{3}-", "", x["name"]).replace("-", " ")])
    return keys(t)


def country(x):
    c = x["cfg"].get("country") or {}
    return (c.get("iso2") or c.get("iso") or "").lower() if isinstance(c, dict) else str(c).lower()


def tsim(a, b):
    return len(a & b) / max(1, min(len(a), len(b)))


def vo_text(x, lang):
    return " ".join(L(s.get("vo", {}), lang) for s in x["cfg"].get("scenes", []) if s.get("lang", lang) == lang)


def grams(t, n=3):
    w = words(t)
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def vsim(a, b):
    ga, gb = grams(a), grams(b)
    return len(ga & gb) / max(1, min(len(ga), len(gb))) if ga and gb else 0.0


def sig(x, lang):
    sc = x["build"][lang].get("scenes", [])
    lay = {(s["type"], s.get("variant")) for s in sc if s["type"] not in ("custom",)}
    ico = {i for s in sc for i in s.get("icons", [])}
    src = set()
    for f in sorted((x["dir"] / "composition/src").glob("*.html")):
        src.add(hashlib.md5(re.sub(r"\s+", " ", f.read_text()).encode()).hexdigest())
    hook = " ".join(words(x["build"][lang].get("hook", ""))[:5])
    return {"lay": lay, "ico": ico, "src": src, "hook": hook, "music": x["build"][lang].get("music"),
            "open": (sc[0]["type"], sc[0].get("variant")) if sc else None}


def jac(a, b):
    return len(a & b) / max(1, len(a | b)) if (a or b) else 0.0


def all_videos(extra=()):
    out = {}
    for p in list(REPO.glob("channels/*/videos/*")) + list(extra):
        if p.is_dir() and re.match(r"[LS]?\d{3}-", p.name):
            out[p.resolve()] = p.resolve()
    return [load(p) for p in sorted(out)]


def mode_topik(args):
    q = args[args.index("--topik") + 1]
    iso = args[args.index("--negara") + 1].lower() if "--negara" in args else ""
    k = keys(q)
    hits = []
    for x in all_videos():
        s = tsim(k, topic_keys(x))
        if s >= 0.34 or (iso and iso == country(x)):
            hits.append((s, x))
    if not hits:
        print(f"OK: topik \"{q}\" belum pernah dibuat."); return 0
    print(f"Episode yang mirip dengan \"{q}\":")
    for s, x in sorted(hits, key=lambda h: -h[0]):
        tag = "TOPIK SAMA?" if s >= TOPIC_THR else ("negara sama" if iso == country(x) else "agak mirip")
        print(f"- [{tag}] {x['dir'].relative_to(REPO) if REPO in x['dir'].parents else x['dir']} "
              f"({s:.0%}) — {L(x['meta'].get('title', {}), 'id')} [{x['meta'].get('status', '?')}]")
    if any(s >= TOPIC_THR for s, _ in hits):
        print("\nTopik boleh diulang hanya dengan sudut + narasi + visual baru (guidelines/pemilihan-topik.md → \"Topik ulang\").")
    return 0


def mode_video(args):
    vid = pathlib.Path(args[0]).resolve()
    strict = "--strict" in args
    me = load(vid)
    pil = [x for x in all_videos([*vid.parent.iterdir()]) if x["dir"].parent == vid.parent and x["num"] < me["num"]]
    other = [x for x in all_videos() if x["dir"].parent != vid.parent]
    fails, res = [], []

    def add(level, msg):
        res.append(f"- **{level}** {msg}")
        if level == "GAGAL":
            fails.append(msg)

    mk = topic_keys(me)
    declared = me["meta"].get("ulang_dari")
    same = [x for x in pil if tsim(mk, topic_keys(x)) >= TOPIC_THR or (declared and x["name"].startswith(declared[:3]))]
    for x in other:
        if tsim(mk, topic_keys(x)) >= TOPIC_THR:
            add("PERINGATAN", f"topik mirip episode pilar lain `{x['dir'].parent.parent.name}/{x['name']}`. Pastikan sudutnya beda.")
    if not same:
        add("OK", f"topik baru (dibanding {len(pil)} episode sebelumnya di pilar ini).")
    for x in same:
        gap = me["num"] - x["num"]
        add("INFO", f"**topik ulang** dari `{x['name']}` (jarak {gap} episode) → aturan ketat berlaku.")
        if not me["meta"].get("sudut_baru"):
            add("GAGAL", f"isi `\"sudut_baru\"` di meta.json (apa yang beda dari `{x['name']}`) dan `\"ulang_dari\": \"{x['name']}\"`.")
        if gap < GAP_MIN:
            add("PERINGATAN", f"jarak hanya {gap} episode dari `{x['name']}` (disarankan ≥ {GAP_MIN}).")
        if me["cfg"].get("series") == x["cfg"].get("series"):
            add("PERINGATAN", f"seri sama dengan `{x['name']}` ({me['cfg'].get('series')}); lebih aman pakai seri lain.")

    for lang in ("id", "en"):
        mine = vo_text(me, lang)
        if not mine:
            continue
        hdr = f"{lang.upper()}"
        worst = max(((vsim(mine, vo_text(x, lang)), x) for x in pil), key=lambda t: t[0], default=(0, None))
        s, x = worst
        if x is not None and s >= VO_FAIL:
            add("GAGAL", f"{hdr}: narasi {s:.0%} sama dengan `{x['name']}` (maks. {VO_FAIL:.0%}). Tulis ulang, jangan salin.")
        elif x is not None and s >= VO_WARN:
            add("PERINGATAN", f"{hdr}: narasi {s:.0%} mirip `{x['name']}`.")
        else:
            add("OK", f"{hdr}: narasi unik (kemiripan tertinggi {s:.0%}).")
        if not me["build"][lang]:
            continue
        m = sig(me, lang)
        for y in pil:
            if not y["build"][lang]:
                continue
            o = sig(y, lang)
            reused = m["src"] & o["src"]
            if reused:
                add("GAGAL", f"{hdr}: {len(reused)} adegan `src/` identik dengan `{y['name']}`. Buat adegan baru.")
            if y not in same:
                continue
            lay, ico = jac(m["lay"], o["lay"]), jac(m["ico"], o["ico"])
            (add("GAGAL", f"{hdr}: tata letak {lay:.0%} sama dengan `{y['name']}` (maks. {LAYOUT_MAX:.0%}). Paksa varian lain (`\"v\"`).")
             if lay > LAYOUT_MAX else add("OK", f"{hdr}: tata letak beda dari `{y['name']}` ({lay:.0%} sama)."))
            (add("GAGAL", f"{hdr}: ikon {ico:.0%} sama dengan `{y['name']}` (maks. {ICON_MAX:.0%}).")
             if ico > ICON_MAX else add("OK", f"{hdr}: ikon beda ({ico:.0%} sama)."))
            if m["hook"] and m["hook"] == o["hook"]:
                add("GAGAL", f"{hdr}: hook sama dengan `{y['name']}`.")
            if m["open"] == o["open"] and m["open"] and m["open"][0] != "custom":
                add("GAGAL", f"{hdr}: adegan pembuka sama dengan `{y['name']}`.")
            if m["music"] == o["music"]:
                add("PERINGATAN", f"{hdr}: musik sama dengan `{y['name']}`.")

    text = "\n".join([f"# Cek duplikat — {vid.name}", "", *res, ""])
    (vid / "renders").mkdir(exist_ok=True)
    (vid / "renders/duplikat.md").write_text(text + "\n")
    print(text)
    return 1 if strict and fails else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    sys.exit(mode_topik(a) if "--topik" in a else mode_video(a))
