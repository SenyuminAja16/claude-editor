#!/usr/bin/env python3
"""Catat & ringkas metrik setelah tayang (siklus belajar: hook bank + rubrik topik).

Catat (pemilik menyalin angka dari YouTube Studio / TikTok / IG / FB):
  python3 tools/catat_metrik.py <video-dir> <id|en|channel-slug> <youtube|tiktok|instagram|facebook> <48h|7d> \\
      views=12345 viewed=71.2 avd=34 retensi3=80 likes=900 komentar=40 share=120 simpan=55 subs=12
  Kunci bebas (angka); yang dipakai ringkasan: views, viewed (% Viewed vs Swiped = "Stayed to watch", YouTube; alias stayed=),
  avd (detik), apv (% rata-rata ditonton), retensi3 (%), subs.
  Jendela: 48h | 7d | 28d (28d untuk video panjang — Keputusan B, reports/Video panjang Turis Apes.md).
  Video panjang (YouTube): intro (% masih menonton di dtk 30), apv, ctr (% CTR impresi), jam (jam tonton), dari_shorts (views dari Shorts).
  Facebook: views (3 dtk), views1m (views 1 menit), menit (menit ditonton) — hanya qualified views yang dibayar.

Ringkas satu pilar:
  python3 tools/catat_metrik.py --ringkas <pilar> [--tulis]
  → per video & channel: pola hook, skor topik, views & viewed% 7d (cadangan 48h); rata-rata per pola;
    korelasi Spearman skor topik ↔ views (≥ 5 video). --tulis memperbarui tabel "Yang terbukti berhasil"
    di hooks.md tiap channel (blok otomatis di antara penanda) + docs/evaluasi-<pilar>.md.
"""
import datetime as dt, json, re, statistics, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from studio import CH, REPO, L, channels_of, hook_rows, hooks_file, ordered, video, videos

PLAT = ("youtube", "tiktok", "instagram", "facebook")
MA, MB = "<!-- metrik:auto -->", "<!-- /metrik:auto -->"


def resolve_channel(v, key):
    chs = channels_of(v["pilar"])
    if key in chs:
        return chs[key][0], key
    for lang, (slug, _) in chs.items():
        if slug == key:
            return slug, lang
    sys.exit(f"channel tidak dikenal: {key} (pilihan: {[(l, s) for l, (s, _) in chs.items()]})")


def catat(a):
    vdir, chk, plat, win, *kv = a
    if plat not in PLAT or win not in ("48h", "7d", "28d"):
        sys.exit(__doc__)
    v = video(vdir); slug, lang = resolve_channel(v, chk)
    m = v["meta"]; ch = m.setdefault("channels", {}).setdefault(slug, {"language": lang})
    met = ch.setdefault("metrics", {}).setdefault(win, {})
    row = met.setdefault(plat, {})
    for x in kv:
        k, _, val = x.partition("=")
        k = {"stayed": "viewed", "avp": "apv"}.get(k, k)   # avp = % rata-rata ditonton (ambil_metrik)   # "Stayed to watch" = Viewed vs swiped away (YouTube Studio Shorts)
        s = val.rstrip("%")
        if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s):       # 3,200 / 3.200 = ribuan
            row[k] = float(re.sub(r"[.,]", "", s))
        elif re.fullmatch(r"\d+([.,]\d+)?", s):          # 68,5 / 68.5 = desimal
            row[k] = float(s.replace(",", "."))
        else:
            row[k] = val
    row["dicatat"] = dt.date.today().isoformat()
    (v["dir"] / "meta.json").write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n")
    print(f"{v['name']} · {slug} · {plat} · {win}: {row}")


def topic_score(pilar, code):
    if not code:
        return None
    for line in (CH / pilar / "bank-topik.md").read_text().splitlines():
        if line.startswith(f"| {code} |"):
            m = re.search(r"\*\*(\d+)\*\*", line)
            if m:
                return int(m.group(1))
    return None


def pick(metrics):
    for win in ("7d", "48h"):
        w = (metrics or {}).get(win) or {}
        if any(w.values()):
            views = sum(p.get("views", 0) for p in w.values() if isinstance(p, dict))
            yt = w.get("youtube", {})
            return win, views, yt.get("viewed"), yt.get("avd"), yt.get("retensi3")
    return None, None, None, None, None


def spearman(x, y):
    def rank(a):
        o = sorted(range(len(a)), key=lambda i: a[i]); r = [0] * len(a)
        for k, i in enumerate(o):
            r[i] = k + 1
        return r
    rx, ry = rank(x), rank(y); n = len(x)
    return 1 - 6 * sum((a - b) ** 2 for a, b in zip(rx, ry)) / (n * (n * n - 1))


def ringkas(pilar, tulis):
    chs = channels_of(pilar)
    out = [f"# Evaluasi {pilar} — {dt.date.today().isoformat()}", ""]
    for lang, (slug, _) in chs.items():
        bank = hook_rows(hooks_file(pilar, lang))
        rows, by_pat, sc, by_arm = [], {}, [], {}
        for p in videos(pilar):
            v = video(p)
            code = (v["cfg"].get("hook_bank") or {}).get(lang)
            pat = bank.get(code, "?") if code else "?"
            win, views, viewed, avd, r3 = pick((v["meta"].get("channels", {}).get(slug) or {}).get("metrics"))
            hook = next((L(s.get("vo", {}), lang) for s in ordered(v["cfg"], lang) if L(s.get("vo", {}), lang)), "")
            ts = topic_score(pilar, v["meta"].get("kode_topik"))
            if v["cfg"].get("format") == "16:9":
                continue   # video panjang punya tabel sendiri (panjang_tabel)
            rows.append((v["name"], code, pat, hook, win, views, viewed, avd, r3, ts))
            if views is not None:
                by_pat.setdefault(pat, []).append((views, viewed))
                arm = v["meta"].get("lengan")
                if arm:
                    by_arm.setdefault(arm, []).append((views, viewed))
                if ts is not None:
                    sc.append((ts, views))
        out += [f"## {slug} ({lang})", "", "| Video | Hook (pola) | Viewed % | Retensi 3 dtk | AVD | Views | Jendela | Skor topik |",
                "|---|---|---|---|---|---|---|---|"]
        tab = []
        for name, code, pat, hook, win, views, viewed, avd, r3, ts in rows:
            if views is None:
                continue
            line = (f"| {name} | {code} ({pat}) \"{hook[:60]}…\" | {viewed if viewed is not None else '–'} | "
                    f"{r3 if r3 is not None else '–'} | {avd if avd is not None else '–'} | {int(views):,} | {win} | {ts or '–'} |")
            tab.append(line)
        out += tab or ["| (belum ada metrik) | | | | | | | |"]
        if by_pat:
            out += ["", "Rata-rata per pola: " + " · ".join(
                f"{p}: {statistics.mean(v for v, _ in xs):,.0f} views"
                + (f", viewed {statistics.mean(w for _, w in xs if w is not None):.1f}%" if any(w is not None for _, w in xs) else "")
                + f" (n={len(xs)})" for p, xs in sorted(by_pat.items()))]
        if by_arm:   # lengan uji topik A/B/C (bank-topik.md; reports/Topik penahan penonton brainrot.md)
            out.append("Per lengan (A uang · B misteri terpecahkan · C bahaya): " + " · ".join(
                f"{a}: viewed {statistics.mean(w for _, w in xs if w is not None):.1f}%" if any(w is not None for _, w in xs) else f"{a}: –"
                for a, xs in sorted(by_arm.items())) + ". Naik jadi format utama bila unggul ≥ 5 poin di 2 dari 3 videonya.")
        if len(sc) >= 5:
            out.append(f"Spearman skor topik ↔ views: **{spearman(*zip(*sc)):.2f}** (n={len(sc)}). < 0,3 → tinjau bobot rubrik.")
        else:
            out.append(f"Korelasi skor topik ↔ views: butuh ≥ 5 video bermetrik (sekarang {len(sc)}).")
        out.append("")
        out += panjang_tabel(pilar, slug)
        if tulis:
            hf = hooks_file(pilar, lang); t = hf.read_text()
            hdr = re.search(r"## Yang terbukti berhasil[^\n]*\n(\|[^\n]*\n\|[-| ]+\|\n)", t)
            block = MA + "\n" + "\n".join(
                f"| {r[0]} | {r[1]} ({r[2]}) {r[3][:50]}… | {r[8] if r[8] is not None else (str(r[6]) + '% viewed' if r[6] is not None else '–')} | {int(r[5]):,} | {r[4]} |"
                for r in rows if r[5] is not None) + "\n" + MB + "\n"
            if MA in t:
                t = re.sub(re.escape(MA) + r".*?" + re.escape(MB) + r"\n", block, t, flags=re.S)
            elif hdr:
                t = t[:hdr.end()] + block + t[hdr.end():]
            hf.write_text(t)
    text = "\n".join(out) + "\n"
    print(text)
    if tulis:
        (REPO / "docs" / f"evaluasi-{pilar}.md").write_text(text)


def panjang_tabel(pilar, slug):
    """Video panjang (format 16:9): metrik pilot + aturan Keputusan B (reports/Video panjang Turis Apes.md → Empat pilot)."""
    rows = []
    for p in videos(pilar):
        v = video(p)
        if v["cfg"].get("format") != "16:9":
            continue
        ms = (v["meta"].get("channels", {}).get(slug) or {}).get("metrics") or {}
        yt = lambda w: (ms.get(w) or {}).get("youtube", {})
        best = next((w for w in ("28d", "7d", "48h") if yt(w)), None)
        if not best:
            rows.append(f"| {v['name']} | – | – | – | – | – | (belum ada metrik) |"); continue
        y = yt(best); f = lambda k: y.get(k, "–")
        cek = []
        if isinstance(y.get("apv"), (int, float)):
            cek.append("APV ✓" if y["apv"] >= 30 else ("APV waspada" if y["apv"] < 25 else "APV sedang"))
        if isinstance(y.get("ctr"), (int, float)) and y["ctr"] < 2:
            cek.append("CTR < 2% → ganti judul/thumbnail")
        if isinstance(y.get("intro"), (int, float)):
            cek.append("Intro ✓" if y["intro"] >= 60 else ("Intro gagal → tulis ulang 0–30 dtk" if y["intro"] < 45 else "Intro sedang"))
        rows.append(f"| {v['name']} | {f('intro')} | {f('apv')} | {f('ctr')} | {int(y.get('views', 0)):,} ({best}) | {f('dari_shorts')} | {' · '.join(cek) or '–'} |")
    if not rows:
        return []
    return ["### Video panjang (pilot)", "", "| Video | Intro 30 dtk % | APV % | CTR % | Views | Dari Shorts | Catatan |", "|---|---|---|---|---|---|---|", *rows, "",
            "Keputusan B (±28 hari setelah P4): naik mingguan bila ≥ 2 dari 4 pilot APV ≥ 30% dan Intro di atas garis video serupa, "
            "≥ 1 video ≥ 1.000 views/28 hari, jam tonton bulanan naik (target laju 667 jam/bulan). Aturan rumah Intro: ≥ 60% aman, < 45% gagal.", ""]


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--ringkas":
        ringkas(a[1], "--tulis" in a)
    else:
        catat(a)
