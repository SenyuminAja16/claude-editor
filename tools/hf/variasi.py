#!/usr/bin/env python3
"""Cek variasi antar-episode (anti-template): bandingkan satu video dengan N episode sebelumnya di pilar yang sama.

Usage: python3 tools/hf/variasi.py <video-dir> [--n 5] [--strict]
Butuh composition/build-<lang>.json (hasil tools/hf/build.py). Menulis renders/variasi.md.
Aturan: guidelines/visual.md → "Variasi antar-episode". --strict: exit 1 bila ada GAGAL.
"""
import json, pathlib, re, sys
from collections import Counter

args = sys.argv[1:]
N = int(args[args.index("--n") + 1]) if "--n" in args else 5
STRICT = "--strict" in args
vid = pathlib.Path(args[0]).resolve()
nomor = lambda p: int(re.match(r"[LS]?(\d{3})", p.name).group(1))
num = nomor(vid)
huruf = re.match(r"[LS]?", vid.name).group()   # bandingkan hanya dengan seri yang sama (L = panjang, S = Short)
videos = sorted(p for p in vid.parent.iterdir() if re.fullmatch(huruf + r"\d{3}-.+", p.name))
prev = [p for p in videos if nomor(p) < num][-N:]


def man(v, lang):
    f = v / "composition" / f"build-{lang}.json"
    return json.loads(f.read_text()) if f.exists() else None


fails = []
pillar_has_om = vid.parent.parent.name == "dunia-negara"   # tokoh Om Apes (Turis Apes)
out = [f"# Cek variasi — {vid.name}", "", f"Dibanding {len(prev)} episode sebelumnya: "
       + (", ".join(p.name.split("-")[0] for p in prev) or "—"), ""]
for lang in ("id", "en"):
    m = man(vid, lang)
    if not m or "scenes" not in m:
        out.append(f"## {lang.upper()}: belum ada build (jalankan tools/hf/build.py)"); continue
    ps = [(p.name.split("-")[0], man(p, lang)) for p in prev]
    ps = [(n, x) for n, x in ps if x and "scenes" in x]
    fmt = m.get("format", "9:16")   # Shorts dibanding Shorts, video panjang dibanding video panjang (2026-11-11)
    ps = [(n, x) for n, x in ps if x.get("format", "9:16") == fmt]
    res = []

    def add(level, msg):
        res.append(f"- **{level}** {msg}")
        if level == "GAGAL":
            fails.append(f"{lang}: {msg}")

    sc = m["scenes"]
    total = sum(x["dur"] for x in sc) or 1
    typed = [x for x in sc if x["type"] not in ("custom", "globe")]
    custom = [x for x in sc if x["type"] == "custom"]
    share = sum(x["dur"] for x in typed) / total
    (add("GAGAL", f"adegan dari pustaka {share:.0%} durasi (maks. 60%). Tambah adegan unik `src/`.") if share > 0.6 else
     add("PERINGATAN", f"adegan dari pustaka {share:.0%} durasi (target ≤ 50%).") if share > 0.5 else
     add("OK", f"adegan dari pustaka {share:.0%} durasi."))
    (add("GAGAL", f"hanya {len(custom)} adegan unik (min. 3).") if len(custom) < 3 else add("OK", f"{len(custom)} adegan unik."))
    cnt = Counter(x["type"] for x in typed)
    for t, k in cnt.items():
        if k >= 3:
            add("PERINGATAN", f"tipe `{t}` dipakai {k}× dalam satu episode (maks. 2).")
    for a, b in zip(sc, sc[1:]):
        if a["type"] == b["type"] and a["type"] != "custom":
            add("PERINGATAN", f"`{a['id']}` dan `{b['id']}` berurutan dengan tipe sama ({a['type']}).")
    icons = sorted({i for x in sc for i in x["icons"]})
    if len(icons) < 4:
        add("PERINGATAN", f"hanya {len(icons)} ikon berbeda. Tambah ikon (cari: `python3 tools/hf/icons.py cari <kata>`).")
    if ps:
        seen = {}
        for n, x in ps:
            for s in x["scenes"]:
                for i in s["icons"]:
                    seen.setdefault(i, []).append(n)
        rep = {i: sorted(set(seen[i])) for i in icons if i in seen}
        if rep:
            add("PERINGATAN", "ikon sudah dipakai di episode terakhir: "
                + "; ".join(f"`{i}` ({', '.join(v)})" for i, v in rep.items()) + ". Ganti dengan ikon lain.")
        else:
            add("OK", f"{len(icons)} ikon, tidak ada yang berulang dari {len(ps)} episode terakhir.")
        last_n, last = ps[-1]
        lv = {(s["type"], s.get("variant")) for s in last["scenes"] if s["type"] not in ("custom", "globe")}
        same = sorted({f"{s['type']}#{s.get('variant')}" for s in typed if (s["type"], s.get("variant")) in lv})
        if same:
            add("PERINGATAN", f"tata letak sama dengan episode {last_n}: {', '.join(same)}. Paksa varian lain dengan `\"v\"` di `p`.")
        if sc and last["scenes"] and (sc[0]["type"], sc[0].get("variant")) == (last["scenes"][0]["type"], last["scenes"][0].get("variant")) \
                and sc[0]["type"] != "custom":
            add("PERINGATAN", f"pembuka sama dengan episode {last_n} ({sc[0]['type']}). Hook visual wajib beda.")
        w = lambda h: " ".join(re.findall(r"\w+", h.lower())[:3])
        ulang = json.loads((vid / "composition/script.json").read_text()).get("hook_ulang")   # izin pemilik: pola hook boleh sama
        if m.get("hook") and w(m["hook"]) == w(last.get("hook", "")):
            add("INFO" if ulang else "GAGAL", f"3 kata pertama hook sama dengan episode {last_n} (\"{w(m['hook'])}\").")
        # nasib/akhir misi Om Apes wajib bervariasi (YPP inauthentic: "situasi sama, hasil sama"; riset monetisasi & video panjang 2026-11-11)
        # script.json → "misi": {"isi": …, "akhir": …} (Shorts boleh "nasib": "…"). Panjang: beda dari episode panjang terakhir.
        # Shorts: beda dari Short terakhir (PERINGATAN) dan dari 5 Short terakhir minimal 2 akhir berbeda (GAGAL).
        sj = lambda v: json.loads((v / "composition/script.json").read_text()) if (v / "composition/script.json").exists() else {}
        akhir_of = lambda d: (d.get("misi") or {}).get("akhir") or d.get("nasib")
        akhir = akhir_of(sj(vid))
        same_fmt = [q for q in prev if q.name.split("-")[0] in {n for n, _ in ps}]
        hist = [akhir_of(sj(q)) for q in same_fmt]
        if pillar_has_om and not akhir:
            add("PERINGATAN", "script.json belum punya `\"misi\": {\"isi\": …, \"akhir\": …}` (atau `\"nasib\"` di Shorts) — akhir cerita Om Apes.")
        elif akhir and hist and hist[-1] == akhir:
            add("GAGAL" if fmt == "16:9" else "PERINGATAN", f"akhir `{akhir}` sama dengan episode {last_n}. Ganti nasib Om Apes.")
        elif akhir and fmt != "16:9" and len(hist) >= 4 and len(set(hist[-4:] + [akhir])) < 2:
            add("GAGAL", f"5 Short terakhir berakhir sama (`{akhir}`). Minimal 2 akhir berbeda per 5 episode (turis-apes/profile.md).")
        elif akhir:
            add("OK", f"akhir `{akhir}` beda dari episode {last_n} (`{hist[-1] if hist else '—'}`).")
        mus = [x.get("music") for _, x in ps[-2:]]
        if mus and all(mm == m.get("music") for mm in mus):
            add("PERINGATAN", f"musik `{m.get('music')}` sama dengan {len(mus)} episode terakhir. Ganti trek (`\"music\"` di script.json).")
    out += [f"## {lang.upper()}", *res, ""]

text = "\n".join(out)
(vid / "renders").mkdir(exist_ok=True)
(vid / "renders" / "variasi.md").write_text(text + "\n")
print(text)
sys.exit(1 if STRICT and fails else 0)
