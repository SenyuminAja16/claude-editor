#!/usr/bin/env python3
"""Cek permintaan topik di YouTube (data publik via yt-dlp, tanpa login, tanpa unduh video).

Pakai:
  python3 tools/cek_topik.py "costa rica no army" "kosta rika tanpa tentara" [-n 15]
  python3 tools/cek_topik.py --batch kandidat.txt [--json hasil.json] [-n 15]
      kandidat.txt: satu topik per baris →  KODE | kueri EN | kueri ID   (baris '#' diabaikan)
      Hasil batch: tabel ringkas + skor C rubrik (guidelines/pemilihan-topik.md) per topik.
      --judul 3 → tampilkan 3 judul teratas per kueri; skor C otomatis bisa tertipu hasil tak relevan.
  --segar   abaikan cache (default: hasil disimpan 14 hari di tools/.cache/cek_topik/)

Untuk tiap kueri: daftar hasil teratas (views, channel, judul) + ringkasan median & jumlah video ≥ 1 jt.
Cara baca (lihat guidelines/pemilihan-topik.md):
  - banyak video ≥ 1 jt  → permintaan terbukti; cari sudut yang belum dipakai
  - semua < 50 rb        → permintaan belum terbukti (atau kata kunci salah); hati-hati
"""
import argparse, hashlib, json, pathlib, statistics, subprocess, sys, time

CACHE = pathlib.Path(__file__).resolve().parent / ".cache" / "cek_topik"
TTL = 14 * 86400


def search(q, n, fresh=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.md5(f"{q}|{n}".encode()).hexdigest() + ".json")
    if not fresh and f.exists() and time.time() - f.stat().st_mtime < TTL:
        return json.loads(f.read_text())
    cmd = ["yt-dlp", "--flat-playlist", "-J", "--no-warnings", f"ytsearch{n}:{q}"]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if out.returncode:
        sys.exit(f"yt-dlp gagal untuk {q!r}: {out.stderr.strip()[:300]}")
    es = [{"title": e.get("title"), "channel": e.get("channel"), "views": e.get("view_count") or 0,
           "duration": e.get("duration") or 0, "url": e.get("url")}
          for e in json.loads(out.stdout).get("entries", []) if e]
    f.write_text(json.dumps(es, ensure_ascii=False))
    return es


def summary(es):
    v = [e["views"] for e in es]
    return {"median": int(statistics.median(v)) if v else 0, "n1m": sum(x >= 1e6 for x in v),
            "n100k": sum(x >= 1e5 for x in v), "top": sorted(es, key=lambda e: -e["views"])[:3]}


def score_c(sums):
    """Skor C rubrik dari gabungan kueri EN + ID."""
    n1m = sum(s["n1m"] for s in sums); n100k = sum(s["n100k"] for s in sums)
    return 3 if n1m >= 3 else 2 if n1m >= 1 else 1 if n100k >= 1 else 0


def show(q, es):
    print(f"\n== {q}  ({len(es)} hasil)")
    for e in sorted(es, key=lambda x: -x["views"]):
        tag = "S" if e["duration"] and e["duration"] <= 180 else " "
        print(f"{e['views']:>12,} {tag} {str(e['channel'] or '')[:22]:22} {str(e['title'] or '')[:80]}")
    if es:
        s = summary(es)
        print(f"   median {s['median']:,} · ≥1 jt: {s['n1m']} · ≥100 rb: {s['n100k']} · S = ≤3 menit")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("queries", nargs="*")
    ap.add_argument("-n", type=int, default=15)
    ap.add_argument("--batch"); ap.add_argument("--json"); ap.add_argument("--segar", action="store_true")
    ap.add_argument("--judul", type=int, default=0, metavar="K",
                    help="batch: cetak K judul teratas per kueri (cek relevansi sebelum memakai skor C)")
    a = ap.parse_args()
    if not a.batch:
        for q in a.queries:
            show(q, search(q, a.n, a.segar))
        return
    res = []
    for line in pathlib.Path(a.batch).read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        code, qs = (parts[0], parts[1:]) if len(parts) > 1 else (parts[0][:12], parts)
        sums = {}
        for q in [q for q in qs if q]:
            sums[q] = summary(search(q, a.n, a.segar))
        res.append({"kode": code, "kueri": sums, "C": score_c(list(sums.values()))})
        print(f"{code:10} C={res[-1]['C']}  " + "  ·  ".join(
            f"{q[:30]!r}: med {s['median']:,}, ≥1jt {s['n1m']}, top {s['top'][0]['views'] if s['top'] else 0:,}"
            for q, s in sums.items()), flush=True)
        for q, s in sums.items() if a.judul else []:
            for t in [t for t in (s["top"] or []) if t][:a.judul]:
                print(f"{'':10}   {t.get('views') or 0:>11,}  {str(t.get('title') or '')[:64]} | {str(t.get('channel') or '')[:18]}")
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(f"→ {a.json}")


if __name__ == "__main__":
    main()
