#!/usr/bin/env python3
"""Cek naskah (script.json) sebelum TTS: sumber, durasi, hook.

  python3 tools/cek_naskah.py <video-dir> [--strict]      → renders/naskah.md; --strict: exit 1 bila ada GAGAL

Kontrak script.json (lihat skill /naskah):
  "hook_bank": {"id": "TT-1", "en": "TT-1"}       baris bank hook di hooks.md tiap channel
  tiap adegan ber-"vo": "klaim": [3, 4]            nomor klaim di research.md yang mendukung kalimatnya
                        "klaim": "cta" | "transisi" | "pertanyaan"   (sengaja tanpa fakta)
                        "beat": "hook"|"janji"|"kira"|"tapi"|"maka"|"twist"|"jawaban"|"bekal"  (+ "kuis", "cta")
                        struktur beat: guidelines/naskah-dan-hook.md; cek struktur = PERINGATAN/INFO (tidak memblokir).
meta.json "legacy": true → aturan sumber & hook bank hanya PERINGATAN (video lama sebelum aturan ini).
"""
import re, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import (L, wps, DUR_MAX, hook_rows, hooks_file, ordered, report, research_claims,
                    series_duration, series_rules, video, videos, vo_scenes, words)

OPENERS_BAN = [r"^(halo|hai|hallo)\b", r"^assalamu", r"^(hi|hello|hey) (guys|everyone)", r"^welcome back",
               r"^di video (kali )?ini", r"^in this video"]
OPENERS_LIMIT = [r"^tau (gak|nggak|ga) sih", r"^did you know"]   # maks. 1 dari 5 episode
NOFACT = {"cta", "transisi", "pertanyaan"}
BEATS = ["hook", "janji", "kira", "tapi", "maka", "twist", "jawaban", "bekal"]   # urutan kanonik (reports/Framework struktur konten video pendek.md)
EXTRA = {"kuis", "cta"}
# kata sambung: rantai sebab ("tapi/makanya") vs daftar ("lalu/terus") — South Park/ABT
BUT = {"id": r"\b(tapi|tetapi|namun|padahal|makanya|jadi|karena itu|sehingga|akibatnya|ternyata)\b",
       "en": r"\b(but|yet|however|so|therefore|which means|that's why|turns out)\b"}
AND = {"id": r"\b(lalu|terus|kemudian|selain itu|juga)\b", "en": r"\b(and then|then|also|plus|next)\b"}
YOU_ID = r"\b(kamu|kalian|kita|anda|indonesia|orang kita)\b|\w+(mu|nya kita)\b"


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
    R = series_rules(v["pilar"], v["series"])
    prev = [video(p) for p in videos(v["pilar"]) if p.name[:1] == v["name"][:1] and int(re.match(r"[LS]?(\d{3})", p.name).group(1)) < v["num"]]   # per seri (L/S)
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
        if lang == "id":   # guidelines/naskah-dan-hook.md: sebut "di Indonesia"/nama daerah, bukan "di sini" (pemilik 2026-11-09, 001 Finlandia)
            sini = [s["id"] for s in sc if re.search(r"\b(di|ke|dari|orang) sini\b", L(s["vo"], lang), re.I)]
            if sini:
                add("PERINGATAN", f"{H}: \"di sini\" di {', '.join(f'`{i}`' for i in sini)} — sebut \"di Indonesia\" atau nama daerahnya.")
        longs = [(s["id"], len(words(x))) for s in sc for x in re.split(r"(?<=[.?!])\s+", L(s["vo"], lang)) if len(words(x)) > 15]
        if longs:
            add("PERINGATAN", f"{H}: {len(longs)} kalimat > 15 kata: " + ", ".join(f"`{i}` ({n})" for i, n in longs[:6]))
        # --- durasi
        n = sum(len(words(L(s["vo"], lang))) for s in sc)
        b = v["build"][lang]
        rate = wps(v["pilar"], lang)
        est = b.get("total") if b.get("total") else n / rate
        how = "terukur (build)" if b.get("total") else f"perkiraan {n} kata ÷ {rate} kata/dtk"
        cap = R.get("max", DUR_MAX)
        if est > cap:
            add("GAGAL", f"{H}: durasi {est:.0f} dtk > batas {cap} dtk ({how}).")
        elif R.get("kata") and n > R["kata"]:
            add("GAGAL", f"{H}: {n} kata > maks. {R['kata']} kata (format seri; riset 2026-11-11: Shorts yang tembus ≤ 62 dtk, median ±100 kata).")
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
                    if lp == bank[code] and not cfg.get("hook_ulang"):   # hook_ulang = alasan pemilik mengizinkan pola sama
                        add(soft, f"{H}: pola {lp} sama dengan episode sebelumnya `{last['name']}` (gilir pola).")
        (struktur_panjang if R.get("format") == "16:9" else struktur)(ordered(cfg, lang), lang, H, v["build"][lang], rate, add, R)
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


def struktur_panjang(scenes, lang, H, b, rate, add, R=None):
    """Video panjang 16:9 (series/panjang.md, riset 2026-11-11): loop buka/tutup, jawaban bertahap ±25/50/75%, pertanyaan < dtk 30, adegan ≤ 12 dtk."""
    sc = [s for s in scenes if L(s.get("vo", {}), lang) or s.get("dur")]
    tm = {x["id"]: x for x in (b.get("timing") or [])}
    t, T = 0.0, {}
    for s in sc:
        T[s["id"]] = (tm[s["id"]]["start"], tm[s["id"]]["dur"]) if s["id"] in tm else (t, len(words(L(s.get("vo", {}), lang))) / rate or float(s.get("dur", 2)))
        t = T[s["id"]][0] + T[s["id"]][1]
    total = t or 1
    opened, closed = {}, {}
    for s in sc:
        lp = s.get("loop") or {}
        for k, store in (("buka", opened), ("tutup", closed)):
            for x in ([lp[k]] if isinstance(lp.get(k), str) else lp.get(k, [])):
                store.setdefault(x, T[s["id"]][0])
    for x, t0 in opened.items():
        if x not in closed:
            add("PERINGATAN", f"{H}: loop `{x}` dibuka dtk {t0:.0f} tapi tidak pernah ditutup (penonton dijanjikan jawaban).")
        elif closed[x] < t0:
            add("PERINGATAN", f"{H}: loop `{x}` ditutup sebelum dibuka.")
    for x in closed:
        if x not in opened:
            add("PERINGATAN", f"{H}: loop `{x}` ditutup tanpa pernah dibuka.")
    marks = sorted(list(closed.values()) + [T[s["id"]][0] for s in sc if s.get("beat") == "jawaban"])
    for q in (0.25, 0.5, 0.75):
        if not any(abs(m / total - q) <= 0.08 for m in marks):
            add("PERINGATAN", f"{H}: tidak ada jawaban/penutupan loop di sekitar {q * 100:.0f}% durasi (dtk ±{q * total:.0f}) — model Kok Bisa?: jawab bertahap 25/50/75%.")
    q1 = next((T[s["id"]][0] for s in sc if "?" in L(s.get("vo", {}), lang)), None)
    if q1 is None or q1 > 30:
        add("PERINGATAN", f"{H}: pertanyaan inti belum diucapkan sebelum dtk 30 (YouTube: Intro = penonton tersisa di dtk 30).")
    babak = [s.get("babak") for s in sc]
    if not any(x is not None for x in babak):
        add("PERINGATAN", f"{H}: belum ada `\"babak\"` per adegan (0 pembuka … 4 klimaks).")
    elif babak != sorted(x for x in babak if x is not None) and None not in babak:
        add("PERINGATAN", f"{H}: urutan babak tidak naik: {babak}.")
    longs = [f"`{s['id']}` ({T[s['id']][1]:.0f} dtk)" for s in sc if T[s["id"]][1] > 12]
    if longs:
        add("PERINGATAN", f"{H}: {len(longs)} adegan > 12 dtk (perubahan visual tiap 4–8 dtk): " + ", ".join(longs[:6]))
    add("INFO", f"{H}: {len(opened)} loop dibuka, {len(closed)} ditutup; titik jawaban: " + ", ".join(f"{m / total * 100:.0f}%" for m in marks) + ".")


def struktur(scenes, lang, H, b, rate, add, R=None):
    R = R or {}
    canon = R.get("urutan") or BEATS
    """Struktur beat (guidelines/naskah-dan-hook.md → Struktur dasar). Semua PERINGATAN/INFO: tidak memblokir render."""
    sc = [s for s in scenes if L(s.get("vo", {}), lang) or s.get("dur")]
    tm = {x["id"]: x for x in (b.get("timing") or [])}
    t, T = 0.0, {}
    for s in sc:                                              # waktu: terukur (build) atau perkiraan kata
        if s["id"] in tm:
            T[s["id"]] = (tm[s["id"]]["start"], tm[s["id"]]["dur"])
        else:
            d = len(words(L(s.get("vo", {}), lang))) / rate or float(s.get("dur", 2))
            T[s["id"]] = (t, d)
        t = T[s["id"]][0] + T[s["id"]][1]
    total = t
    beats = [(s, s.get("beat")) for s in sc]
    if not any(bt for _, bt in beats):
        add("PERINGATAN", f"{H}: belum ada `\"beat\"` per adegan — tandai {'/'.join(BEATS)} (cek struktur dilewati sebagian).")
    else:
        bad = sorted({bt for _, bt in beats if bt and bt not in BEATS and bt not in canon and bt not in EXTRA})
        if bad:
            add("PERINGATAN", f"{H}: beat tidak dikenal {bad} (pakai {BEATS} + {sorted(EXTRA)}).")
        got = [bt for _, bt in beats if bt in BEATS]
        miss = [x for x in ("hook", "janji", "jawaban", "bekal") if x not in got]
        if miss:
            add("PERINGATAN", f"{H}: beat wajib belum ada: {miss}.")
        if "kira" not in got or "tapi" not in got:
            add("PERINGATAN", f"{H}: tidak ada pasangan `kira` → `tapi` (sebut anggapan penonton lalu bantah — Muller 2008, efek terkuat).")
        first = [x for x in dict.fromkeys(got)]
        order = [x for x in canon if x in first]
        if first != order:
            add("PERINGATAN", f"{H}: urutan beat {' → '.join(first)}; urutan baku {' → '.join(order)}.")
        at = lambda name, last=False: next((T[s["id"]] for s, bt in (reversed(beats) if last else beats) if bt == name), None)
        j = at("janji")
        if j and j[0] > 8:
            add("PERINGATAN", f"{H}: janji jawaban baru mulai dtk {j[0]:.0f} (target ≤ 8).")
        j1 = at("jawaban")
        if j1 and R.get("jawaban") and total and j1[0] > R["jawaban"] * total:
            add("PERINGATAN", f"{H}: jawaban inti baru mulai dtk {j1[0]:.0f} ({100 * j1[0] / total:.0f}% durasi; format seri ≤ {R['jawaban'] * 100:.0f}% — riset 2026-11-11: yang tembus menjawab di ±30–35%).")
        jw = at("jawaban", last=True)
        late = "twist" not in canon or canon.index("jawaban") > canon.index("twist")  # format v2: jawaban di depan, tail tidak dicek
        if jw and late:
            cta_t = sum(T[s["id"]][1] for s, bt in beats if bt == "cta")  # CTA bersuara wajib (2026-11-09) tidak dihitung
            tail = total - (jw[0] + jw[1]) - cta_t
            if tail > 8:
                add("PERINGATAN", f"{H}: {tail:.1f} dtk setelah jawaban di luar CTA (target ≤ 8: bekal lalu CTA singkat).")
        bk = [s for s, bt in beats if bt == "bekal"]
        if bk and len(re.split(r"(?<=[.?!])\s+", L(bk[0].get("vo", {}), lang).strip())) > 2:
            add("PERINGATAN", f"{H}: kalimat bekal `{bk[0]['id']}` lebih dari 2 kalimat (harus satu kalimat yang enak diulang).")
        # pemicu rasa ingin tahu: pertanyaan / beat pembuka celah; jarak antar-pemicu ≤ 20 dtk
        hooks = [T[s["id"]][0] for s, bt in beats if bt in ("hook", "janji", "tapi", "twist", "kuis") or "?" in L(s.get("vo", {}), lang)]
        gaps = [b_ - a_ for a_, b_ in zip(hooks, hooks[1:] + [total])]
        if gaps and max(gaps) > 20:
            add("PERINGATAN", f"{H}: {max(gaps):.0f} dtk tanpa pertanyaan/re-hook (target ≤ 20).")
    cta = [s for s in sc if (s.get("klaim") == "cta" or s.get("beat") == "cta") and L(s.get("vo", {}), lang)]
    if R.get("cta") is False:  # format v2 (2026-11-11): 0/10 Shorts yang tembus memakai ajakan bersuara
        if cta:
            add("PERINGATAN", f"{H}: ada ajakan bersuara `{cta[0]['id']}` — format seri tanpa CTA bersuara (pindahkan ke caption/komentar sematan; tutup dengan punchline).")
    elif not cta:  # pemilik 2026-11-09: CTA bersuara wajib
        add("PERINGATAN", f"{H}: outro tanpa CTA bersuara — tambahkan satu kalimat ajakan komentar (`\"klaim\": \"cta\"`).")
    q = next((T[s["id"]][0] for s in sc if "?" in L(s.get("vo", {}), lang)), None)
    if lang == "id":
        opening = " ".join(L(s.get("vo", {}), lang) for s in sc if T[s["id"]][0] < 8).lower()
        if opening and not re.search(YOU_ID, opening):
            add("PERINGATAN", f"{H}: 8 dtk pertama tidak menyapa penonton (kamu/kita/Indonesia…) — pintu masuk dari hidup penonton.")
    longs = [f"`{s['id']}` {T[s['id']][1]:.0f}" for s in sc if T[s["id"]][1] > 8.5]
    if longs:
        add("PERINGATAN", f"{H}: adegan > 8,5 dtk tanpa ganti visual: {', '.join(longs)} dtk — pecah adegan, atau (adegan src) beri gerak kedua di tengah, mis. pop pada `D * 0.5`.")
    txt = " ".join(L(s.get("vo", {}), lang) for s in sc).lower()
    nb, na = len(re.findall(BUT[lang], txt)), len(re.findall(AND[lang], txt))
    add("INFO", f"{H}: kata sambung sebab/bantah {nb} vs urutan {na}" + (f"; pertanyaan pertama dtk {q:.0f}" if q is not None else "; tanpa pertanyaan") + ".")


def finish(v, rows, strict):
    print(report(v["dir"], "naskah", "Cek naskah", rows), end="")
    return 1 if strict and any(lv == "GAGAL" for lv, _ in rows) else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
