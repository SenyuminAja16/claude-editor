#!/usr/bin/env python3
"""Cek kepatuhan otomatis (guidelines/kepatuhan.md) untuk satu video.

  python3 tools/cek_kepatuhan.py <video-dir> [--strict] [--final]   → renders/kepatuhan.md

Aturan teks ada di guidelines/kepatuhan-cek.json (regex per pilar/seri/bahasa) + cek khusus:
  - seri keselamatan: research.md wajib ≥ N domain sumber resmi
  - Kisah Islami: tanpa musik, ayat ber-rujukan QS, reviu ustaz disetujui (wajib dengan --final)
  - Asal-Usul Merek: deskripsi upload memuat "Tidak berafiliasi / Not affiliated" (dengan --final)
Yang tidak bisa dideteksi dari teks (visual, nada) tetap dicek manual saat review.
"""
import hashlib, json, re, sys, urllib.parse
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import L, REPO, ordered, report, research_claims, video

RULES = json.loads((REPO / "guidelines/kepatuhan-cek.json").read_text())


def fields(v, lang):
    cfg, meta = v["cfg"], v["meta"]
    out = {"vo": [], "text": [], "title": [L(meta.get("title", {}), lang)], "kicker": [], "src": []}
    for s in ordered(cfg, lang):
        out["vo"].append((s["id"], L(s.get("vo", {}), lang)))
        tx = s.get("text", {})
        if isinstance(tx, dict):
            out["text"] += [(s["id"], str(x)) for k, x in tx.items() if k == lang or k.endswith("_" + lang)]
        elif tx:
            out["text"].append((s["id"], str(tx)))
    out["kicker"] = [("brand", L((cfg.get("brand") or {}).get(lang, {}).get("kicker", ""), lang) or
                      (cfg.get("brand") or {}).get(lang, {}).get("kicker", ""))]
    out["title"] = [("judul", out["title"][0])]
    for f in sorted((v["dir"] / "composition/src").glob("*.html")):
        out["src"].append((f.name, re.sub(r"<[^>]+>", " ", f.read_text()) + " " + f.read_text()))
    return out


def applies(r, v, lang):
    return ((not r.get("pilar") or v["pilar"] in r["pilar"]) and (not r.get("seri") or v["series"] in r["seri"])
            and (not r.get("lang") or r["lang"] == lang))


def main(a):
    v = video(a[0]); strict, final = "--strict" in a, "--final" in a
    rows = []; add = lambda lv, m: rows.append((lv, m))
    seen = set()
    for lang in ("id", "en"):
        F = fields(v, lang)
        for r in RULES["aturan"]:
            if not applies(r, v, lang):
                continue
            for where in r["di"]:
                for sid, txt in F.get(where, []):
                    if txt and re.search(r["re"], txt, re.I | re.M):
                        key = (r["id"], lang if where != "src" else "*", sid)
                        if key in seen:
                            continue
                        seen.add(key)
                        hit = re.search(r["re"], txt, re.I | re.M).group(0)
                        add(r["level"], f"{lang.upper() if where != 'src' else 'SRC'} `{sid}` [{r['id']}] \"{hit}\": {r['pesan']} ({r['asal']})")
    s = v["series"]
    # sumber resmi untuk seri keselamatan
    need = RULES["seri_wajib_sumber_resmi"].get(s)
    if need:
        doms = set()
        for c in research_claims(v["dir"]).values():
            for u in c["urls"]:
                h = urllib.parse.urlparse(u).hostname or ""
                if any(h == d or h.endswith("." + d.lstrip(".")) or (d.startswith(".") and h.endswith(d)) for d in RULES["sumber_resmi"]):
                    doms.add(h)
        (add("GAGAL", f"seri {s}: hanya {len(doms)} domain sumber resmi di research.md (min. {need}): {sorted(doms)}")
         if len(doms) < need else add("OK", f"sumber resmi: {sorted(doms)}"))
    if s in RULES["seri_tanpa_musik"]:
        for lang in ("id", "en"):
            if v["build"][lang].get("music"):
                add("GAGAL", f"{lang.upper()}: seri {s} wajib tanpa musik, build memakai {v['build'][lang]['music']}.")
    if s in RULES["seri_wajib_reviu_ustaz"]:
        txt = (v["dir"] / "research.md").read_text() if (v["dir"] / "research.md").exists() else ""
        if not re.search(r"QS\.?\s*[\w'-]+\s*[:\[]?\s*\d+", txt):
            add("GAGAL", "Kisah Islami: research.md belum memuat rujukan ayat \"QS [surah]: [ayat]\".")
        R = v["meta"].get("reviu_ustaz") or {}
        rv = R.get("status")
        lv = "GAGAL" if final else "PERINGATAN"
        cur = hashlib.md5((v["dir"] / "composition/script.json").read_bytes()).hexdigest() \
            if (v["dir"] / "composition/script.json").exists() else None
        if rv == "disetujui" and R.get("naskah_md5") != cur:
            add(lv, "Kisah Islami: naskah berubah setelah disetujui ustaz → kirim ulang (/reviu-ustaz).")
        elif rv != "disetujui":
            add(lv, f"Kisah Islami: reviu ustaz belum disetujui (status: {rv or 'belum dikirim'}). Jalankan /reviu-ustaz.")
        else:
            add("OK", "reviu ustaz: disetujui.")
    if s in RULES["seri_wajib_disclaimer_merek"] and final:
        for lang, word in (("id", "berafiliasi"), ("en", "affiliated")):
            ups = list((v["dir"] / "final").glob(f"*/upload.md"))
            if ups and not any(word in u.read_text().lower() for u in ups):
                add("GAGAL", f"Asal-Usul Merek: upload.md belum memuat \"{word}\".")
    if not any(lv in ("GAGAL", "PERINGATAN") for lv, _ in rows):
        add("OK", f"{len(RULES['aturan'])} aturan teks lolos. Visual & nada tetap dicek manual.")
    print(report(v["dir"], "kepatuhan", "Cek kepatuhan", rows), end="")
    return 1 if strict and any(lv == "GAGAL" for lv, _ in rows) else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
