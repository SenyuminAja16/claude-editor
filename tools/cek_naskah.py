#!/usr/bin/env python3
"""Cek naskah (script.json) sebelum TTS: sumber, durasi, hook.

  python3 tools/cek_naskah.py <video-dir> [--strict]      → renders/naskah.md; --strict: exit 1 bila ada GAGAL

Kontrak script.json (lihat skill /naskah):
  "hook_bank": {"id": "TT-1", "en": "TT-1"}       baris bank hook di hooks.md tiap channel
  tiap adegan ber-"vo": "klaim": [3, 4]            nomor klaim di research.md yang mendukung kalimatnya
                        "klaim": "cta" | "transisi" | "pertanyaan"   (sengaja tanpa fakta)
meta.json "legacy": true → aturan sumber & hook bank hanya PERINGATAN (video lama sebelum aturan ini).
"""
import re, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import (L, wps, DUR_MAX, hook_rows, hooks_file, ordered, report, research_claims,
                    series_duration, video, videos, vo_scenes, words)

OPENERS_BAN = [r"^(halo|hai|hallo)\b", r"^assalamu", r"^(hi|hello|hey) (guys|everyone)", r"^welcome back",
               r"^di video (kali )?ini", r"^in this video"]
OPENERS_LIMIT = [r"^tau (gak|nggak|ga) sih", r"^did you know"]   # maks. 1 dari 5 episode
NOFACT = {"cta", "transisi", "pertanyaan"}


def nums(t):
    return {n.replace(".", "").replace(",", "") for n in re.findall(r"\d[\d.,]*\d|\d", t or "")}


def main(a):
    v = video(a[0]); strict = "--strict" in a
    rows = []; add = lambda lv, m: rows.append((lv, m))
    legacy = bool(v["meta"].get("legacy"))
    soft = "PERINGATAN" if legacy else "GAGAL"
    cfg = v["cfg"]
    if not cfg.get("scenes"):
        add("GAGAL", "script.json belum punya adegan."); return finish(v, rows, strict)
    claims = research_claims(v["dir"])
    if len(claims) < 3:
        add(soft, f"research.md hanya punya {len(claims)} klaim bernomor (min. 3). Jalankan /riset-topik dulu.")
    lo, hi = series_duration(v["pilar"], v["series"])
    prev = [video(p) for p in videos(v["pilar"]) if int(p.name[:3]) < v["num"]]
    hb = cfg.get("hook_bank") or {}
    pats = {}
    for lang in ("id", "en"):
        sc = [s for s in ordered(cfg, lang) if L(s.get("vo", {}), lang)]
        if not sc:
            continue
        H = lang.upper()
        # --- sumber per kalimat
        for s in sc:
            k = s.get("klaim")
            if k is None:
                add(soft, f"{H} `{s['id']}`: tidak ada `\"klaim\"` (nomor klaim research.md, atau \"cta\"/\"transisi\"/\"pertanyaan\").")
                continue
            if isinstance(k, str):
                if k not in NOFACT:
                    add("GAGAL", f"{H} `{s['id']}`: klaim \"{k}\" tidak dikenal (pakai {sorted(NOFACT)}).")
                elif nums(L(s["vo"], lang)) - {"1", "2", "3"}:
                    add("PERINGATAN", f"{H} `{s['id']}`: ditandai \"{k}\" tapi memuat angka {sorted(nums(L(s['vo'], lang)))} — butuh klaim?")
                continue
            bad = [n for n in k if n not in claims]
            if bad and claims:
                add("GAGAL", f"{H} `{s['id']}`: klaim {bad} tidak ada di research.md.")
            weak = [n for n in k if claims.get(n, {}).get("kekuatan") == "lemah"]
            if weak:
                add("GAGAL", f"{H} `{s['id']}`: bersandar pada klaim lemah {weak}. Cari sumber kedua atau buang.")
            src = " ".join(claims.get(n, {}).get("text", "") for n in k)
            miss = {x for x in nums(L(s["vo"], lang)) - nums(src) if len(x) > 1 or x not in "123"}
            if miss and claims:
                add("PERINGATAN", f"{H} `{s['id']}`: angka {sorted(miss)} tidak ditemukan di klaim {k}. Cek atau tambah rujukan.")
        # --- kalimat panjang (guidelines/naskah-dan-hook.md: hindari > 15 kata)
        longs = [(s["id"], len(words(x))) for s in sc for x in re.split(r"(?<=[.?!])\s+", L(s["vo"], lang)) if len(words(x)) > 15]
        if longs:
            add("PERINGATAN", f"{H}: {len(longs)} kalimat > 15 kata: " + ", ".join(f"`{i}` ({n})" for i, n in longs[:6]))
        # --- durasi
        n = sum(len(words(L(s["vo"], lang))) for s in sc)
        b = v["build"][lang]
        rate = wps(v["pilar"], lang)
        est = b.get("total") if b.get("total") else n / rate
        how = "terukur (build)" if b.get("total") else f"perkiraan {n} kata ÷ {rate} kata/dtk"
        if est > DUR_MAX:
            add("GAGAL", f"{H}: durasi {est:.0f} dtk > batas {DUR_MAX} dtk ({how}).")
        elif est < lo * 0.85 or est > hi * 1.15:
            add("PERINGATAN", f"{H}: durasi {est:.0f} dtk di luar format seri {lo}–{hi} dtk ({how}).")
        else:
            add("OK", f"{H}: durasi {est:.0f} dtk (format {lo}–{hi}; {how}).")
        # --- hook
        h = sc[0]; ht = L(h["vo"], lang).strip()
        first = re.split(r"(?<=[.?!])\s", ht)[0]
        low = ht.lower()
        for p in OPENERS_BAN:
            if re.search(p, low):
                add("GAGAL", f"{H}: pembuka terlarang \"{first[:40]}\" (guidelines/naskah-dan-hook.md).")
        for p in OPENERS_LIMIT:
            if re.search(p, low):
                used = sum(1 for x in prev[-4:] if re.search(p, " ".join(L(s.get("vo", {}), lang) for s in ordered(x["cfg"], lang)[:1]).lower()))
                if used:
                    add("GAGAL", f"{H}: \"{first[:30]}\" sudah dipakai di 5 episode terakhir (maks. 1 dari 5).")
        if len(words(first)) > (12 if lang == "id" else 14):
            add("PERINGATAN", f"{H}: kalimat hook pertama {len(words(first))} kata; kata benda spesifik harus muncul ≤ 1 dtk.")
        tx = h.get("text", {})
        tt = " ".join(str(x) for k_, x in (tx.items() if isinstance(tx, dict) else []) if k_ == lang or k_.endswith("_" + lang) and k_.startswith("emph"))
        if tt and len(words(tt)) > 6:
            add("PERINGATAN", f"{H}: teks layar hook {len(words(tt))} kata (maks. 6).")
        # --- bank hook
        code = hb.get(lang)
        hf = hooks_file(v["pilar"], lang)
        if not code:
            add(soft, f"{H}: `hook_bank.{lang}` kosong — pilih baris dari `{hf.relative_to(hf.parents[3]) if hf else 'hooks.md'}`.")
        else:
            bank = hook_rows(hf) if hf else {}
            if code not in bank:
                add("GAGAL", f"{H}: baris hook `{code}` tidak ada di bank {hf.parent.name if hf else ''}/hooks.md.")
            else:
                pats[lang] = bank[code]
                last = next((x for x in reversed(prev) if (x["cfg"].get("hook_bank") or {}).get(lang)), None)
                if last:
                    lp = hook_rows(hf).get(last["cfg"]["hook_bank"][lang])
                    if lp == bank[code]:
                        add(soft, f"{H}: pola {lp} sama dengan episode sebelumnya `{last['name']}` (gilir pola).")
    if len(pats) == 2:
        if pats["id"] == pats["en"]:
            add(soft, f"pola hook ID dan EN sama ({pats['id']}); wajib beda pola, bukan terjemahan.")
        else:
            add("OK", f"pola hook ID {pats['id']} ≠ EN {pats['en']}.")
    hid = {lang: next((s["id"] for s in ordered(cfg, lang) if L(s.get("vo", {}), lang)), None) for lang in ("id", "en")}
    if hid["id"] and hid["id"] == hid["en"]:
        add("PERINGATAN", f"ID dan EN dibuka dengan adegan yang sama `{hid['id']}` → hook cenderung terjemahan; buat adegan hook per bahasa.")
    if not any(lv == "GAGAL" for lv, _ in rows):
        add("OK", f"{len(claims)} klaim research, semua adegan bernarasi punya rujukan.")
    return finish(v, rows, strict)


def finish(v, rows, strict):
    print(report(v["dir"], "naskah", "Cek naskah", rows), end="")
    return 1 if strict and any(lv == "GAGAL" for lv, _ in rows) else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
