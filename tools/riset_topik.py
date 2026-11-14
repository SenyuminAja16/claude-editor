#!/usr/bin/env python3
"""Riset topik channel Gara-Gara. Dua kerangka menurut meta.json "series":
  shorts  : kejadian besar → aturan/kebiasaan sekarang (A Sekarang … E Jejak).
  panjang : cerita kejadiannya saja, sebelum → sesudah (A Latar … F Pembanding). Tanpa bagian "aturan yang lahir"/"jejak"
            (pemilik 2026-11-13: video panjang murni cerita sejarah; "mengubah dunia" hanya syarat memilih topik).

  python3 tools/riset_topik.py --kerangka <video-dir> [--pertanyaan "Kenapa …?"] [--kejadian "…"] [--kode GG01]
      Tulis research.md berformat channel (channels/gara-gara/riset-fakta.md). Tidak menimpa research.md yang sudah diisi.
  python3 tools/riset_topik.py --cek <video-dir> [--strict]
      Cek research.md: bagian lengkap, tiap klaim bersumber + tanggal akses + kekuatan, bagian D (aturan yang lahir) ≥ 1 klaim
      dengan ≥ 2 sumber, bagian E (jejak sekarang) ada klaim dengan akses ≤ 60 hari, hook & bahan naskah terisi, mitos di "Dibuang".
      Lalu jalankan tools/cek_sumber.py. Hasil → renders/riset.md. --strict: exit 1 bila ada GAGAL.
  python3 tools/riset_topik.py --tabel <hasil.json>
      Baris markdown siap tempel ke bank-topik.md dari hasil `cek_topik.py --batch --json` (skor C terisi, kolom lain kosong).
"""
import argparse, datetime as dt, json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from studio import REPO, report, research_claims

PILAR = REPO / "channels/gara-gara"
BAGIAN = ["A. Sekarang", "B. Kejadian", "C. Apa yang salah", "D. Aturan yang lahir", "E. Jejak hari ini & Indonesia"]
SEKSI = ["pertanyaan sekarang", "klaim", "dibuang", "pertanyaan terbuka", "sensitivitas", "permintaan & sudut", "hook terpilih", "bahan naskah"]
BAGIAN_P = ["A. Latar & tanda-tanda", "B. Kejadian", "C. Mekanisme", "D. Puncak", "E. Sesudahnya", "F. Pembanding & bantahan"]
SEKSI_P = ["kejadian", "klaim", "tokoh poros", "dibuang", "pertanyaan terbuka", "sensitivitas", "permintaan & sudut", "hook terpilih", "bahan naskah"]


def jenis(vdir, text=""):
    """'panjang' bila meta.json series = panjang (kecuali research.md lama berkerangka Short, mis. 002 Krakatau)."""
    m = pathlib.Path(vdir) / "meta.json"
    s = json.loads(m.read_text()).get("series", "") if m.exists() else ""
    if "### A. Sekarang" in text: return "shorts"
    return "panjang" if s == "panjang" else "shorts"
SEGAR_HARI = 60


def kerangka(vdir, pertanyaan, kejadian, kode):
    vdir = pathlib.Path(vdir).resolve()
    f = vdir / "research.md"
    if f.exists() and any(c["text"].strip() for c in research_claims(vdir).values()):
        sys.exit(f"{f} sudah berisi klaim; tidak ditimpa.")
    meta = json.loads((pathlib.Path(vdir) / "meta.json").read_text()) if (pathlib.Path(vdir) / "meta.json").exists() else {}
    title = (meta.get("title") or {}).get("id") or pathlib.Path(vdir).name
    today = dt.date.today().isoformat()
    if jenis(vdir) == "panjang":
        return kerangka_panjang(f, title, kejadian or pertanyaan, kode, today)
    t = [f"# Riset — {title}", "",
         f"Format & aturan: `channels/gara-gara/riset-fakta.md`. Kode topik: {kode or '—'}. Dibuat {today}.", "",
         "## Pertanyaan sekarang", pertanyaan or "<pertanyaan ≤ 10 kata dari benda/kebiasaan akrab>", "",
         f"Kejadian: {kejadian or '<nama kejadian, tempat, tahun>'}", "",
         "## Klaim"]
    for b in BAGIAN:
        t += [f"### {b}", "<n. klaim — sumber (url, diakses YYYY-MM-DD) — kuat/sedang/lemah>", ""]
    t += ["## Dibuang", "- <mitos asal-usul yang beredar> — <bantahan + sumber>", "",
          "## Pertanyaan terbuka", "- ", "",
          "## Sensitivitas", "- Korban: <cara menyebut, visual yang dilarang>", "- Aturan seri: hormat, tanpa lelucon pada korban, tanpa rekonstruksi mengerikan", "",
          "## Permintaan & sudut", "- cek_topik: median …, ≥ 1 jt: …, sudut video teratas: …", "- Sudut kita: …", "",
          "## Hook terpilih", "<kalimat pertama: jangkar akrab + pertanyaan; rujuk nomor klaim>", "",
          "## Bahan naskah", "- sekarang: klaim …", "- kejadian: klaim …", "- salah: klaim …", "- aturan: klaim …", "- jejak: klaim …", "- bekal: <satu kalimat yang diceritakan ulang penonton>", ""]
    f.write_text("\n".join(t))
    print(f"→ {f.relative_to(REPO)}")


def kerangka_panjang(f, title, kejadian, kode, today):
    t = [f"# Riset — {title}", "",
         f"Format & aturan: `channels/gara-gara/riset-fakta.md` (video panjang). Kode topik: {kode or '—'}. Dibuat {today}.", "",
         "## Kejadian", kejadian or "<nama kejadian, tempat, tanggal>", "",
         "## Klaim"]
    for b in BAGIAN_P:
        t += [f"### {b}", "<n. klaim — sumber (url, diakses YYYY-MM-DD) — kuat/sedang/lemah>", ""]
    t += ["## Tokoh poros", "- <1–2 orang nyata bersumber yang diikuti dari sebelum sampai sesudah; apa yang tercatat tentang mereka di tiap beat>", "",
          "## Dibuang", "- <mitos/angka populer yang beredar> — <bantahan + sumber>", "",
          "## Pertanyaan terbuka", "- ", "",
          "## Sensitivitas", "- Korban: <cara menyebut, visual yang dilarang>", "",
          "## Permintaan & sudut", "- cek_topik: median …, ≥ 1 jt: …, sudut video teratas: …", "- Sudut kita: …", "",
          "## Hook terpilih", "<adegan bertanggal/berjam atau cuplikan klimaks; rujuk nomor klaim>", "",
          "## Bahan naskah", "- pembuka: klaim …", "- sebelum: klaim …", "- kejadian: klaim …", "- puncak: klaim …",
          "- sesudah (hari-hari berikutnya, nasib tokoh, korban sekali): klaim …", "- penutup (gambar pembuka kembali, satu pertanyaan): klaim …", ""]
    f.write_text("\n".join(t))
    print(f"→ {f.relative_to(REPO)} (kerangka video panjang)")


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip().lower(); out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def filled(s):
    """Bagian terisi = ada baris yang bukan placeholder <…>/'- ' kosong."""
    return any(l.strip() and l.strip() not in ("-", "1.") and not re.fullmatch(r"[-\d.\s]*<[^>]*>[\s.]*", l.strip()) for l in s.splitlines())


def cek(vdir, strict):
    vdir = pathlib.Path(vdir).resolve()
    f = vdir / "research.md"
    rows = []
    add = lambda lv, msg: rows.append((lv, msg))
    if not f.exists():
        add("GAGAL", "research.md tidak ada (buat dengan --kerangka).")
        return finish(vdir, rows, strict)
    text = f.read_text()
    sec = sections(text)
    P = jenis(vdir, text) == "panjang"
    bagian, seksi = (BAGIAN_P, SEKSI_P) if P else (BAGIAN, SEKSI)
    for s in seksi:
        if s not in sec:
            add("GAGAL", f"bagian `## {s}` tidak ada.")
        elif s not in ("pertanyaan terbuka",) and not filled(sec[s]):
            add("GAGAL" if s in ("pertanyaan sekarang", "kejadian", "tokoh poros", "klaim", "hook terpilih", "bahan naskah", "dibuang") else "PERINGATAN", f"bagian `## {s}` masih kosong.")
    claims = {n: c for n, c in research_claims(vdir).items() if c["text"].strip()}
    if not claims:
        add("GAGAL", "tidak ada klaim bernomor di `## Klaim`.")
        return finish(vdir, rows, strict)
    today = dt.date.today()
    by_part = {}
    for n, c in claims.items():
        by_part.setdefault(c["bagian"][:1], []).append((n, c))
        rujuk = re.search(r"url (klaim \d+|di atas)", c["text"])   # sumber diwarisi dari klaim lain (format riset-fakta.md)
        if not c["urls"] and not rujuk:
            add("GAGAL", f"klaim {n}: tanpa URL sumber.")
        if not re.search(r"diakses \d{4}-\d{2}-\d{2}", c["text"]) and not rujuk:
            add("GAGAL", f"klaim {n}: tanpa tanggal akses.")
        if not c["kekuatan"]:
            add("GAGAL", f"klaim {n}: tanpa label kuat/sedang/lemah.")
    for b in bagian:
        k = b[:1]
        if k not in by_part:
            add("GAGAL" if k in ("BDE" if P else "BCD") else "PERINGATAN", f"bagian `### {b}` tanpa klaim.")
    if P:
        return selesai_cek(vdir, rows, strict, claims, by_part, sec, bagian)
    # D: sebab-akibat ≥ 2 sumber pada minimal satu klaim
    d = by_part.get("D", [])
    if d and not any(len(set(c["urls"])) >= 2 for _, c in d):
        add("GAGAL", "bagian D (aturan yang lahir): belum ada klaim sebab-akibat dengan ≥ 2 sumber independen (rubrik G2).")
    elif d:
        add("OK", f"bagian D: {sum(len(set(c['urls'])) >= 2 for _, c in d)} klaim sebab-akibat dengan ≥ 2 sumber.")
    # E: jejak sekarang, akses segar
    e = by_part.get("E", [])
    dates = [dt.date.fromisoformat(m) for _, c in e for m in re.findall(r"diakses (\d{4}-\d{2}-\d{2})", c["text"])]
    if e and dates and (today - max(dates)).days > SEGAR_HARI:
        add("PERINGATAN", f"bagian E (jejak hari ini): akses terbaru {max(dates)} (> {SEGAR_HARI} hari); cek ulang aturan masih berlaku (rubrik G3).")
    if e and not any(re.search(r"indonesia|\bUU\b|\bPP\b|Permen|SNI|Perda|Kemen|Jakarta", c["text"], re.I) for _, c in e):
        add("PERINGATAN", "bagian E: belum ada klaim tentang jejak di Indonesia (rubrik I).")
    return selesai_cek(vdir, rows, strict, claims, by_part, sec, BAGIAN)


def selesai_cek(vdir, rows, strict, claims, by_part, sec, bagian):
    add = lambda lv, msg: rows.append((lv, msg))
    lemah = [n for n, c in claims.items() if c["kekuatan"] == "lemah"]
    if lemah:
        add("INFO", f"klaim lemah (jangan jadi klaim inti): {lemah}.")
    hook = sec.get("hook terpilih", "")
    if hook and not re.search(r"klaim\s*\d|\b\d{1,3}\b", hook):
        add("PERINGATAN", "hook terpilih tidak merujuk nomor klaim.")
    if "dibuang" in sec and filled(sec["dibuang"]) and "mitos" not in sec["dibuang"].lower() and "salah" not in sec["dibuang"].lower():
        add("INFO", "`## Dibuang` ada, tapi tidak menyebut mitos asal-usul; cari 'yang dikira orang' untuk beat kira → tapi.")
    add("OK", f"{len(claims)} klaim: " + ", ".join(f"{b[:1]} {len(by_part.get(b[:1], []))}" for b in bagian))
    return finish(vdir, rows, strict)


def finish(vdir, rows, strict):
    text = report(vdir, "riset", "Cek riset Gara-Gara", rows)
    print(text)
    cs = REPO / "tools/cek_sumber.py"
    if (vdir / "research.md").exists() and cs.exists():
        r = subprocess.run([sys.executable, str(cs), str(vdir)], capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip())
    gagal = sum(lv == "GAGAL" for lv, _ in rows)
    if strict and gagal:
        sys.exit(1)
    return gagal


def tabel(hasil):
    res = json.loads(pathlib.Path(hasil).read_text())
    print("| Kode | Kat | Pertanyaan sekarang → kejadian | K | P | C | G | I | V | Skor | Bekal | Catatan |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in res:
        tops = []
        for q, s in r.get("kueri", {}).items():
            t = (s.get("top") or [None])[0]
            if t:
                tops.append(f"{(t.get('views') or 0)/1e6:.1f} jt {str(t.get('channel') or '')[:14]} ({q[:18]})")
        print(f"| {r.get('kode', '')} |  |  |  |  | {r.get('C', '')} |  |  |  |  |  | teratas: {'; '.join(tops)} |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kerangka", metavar="VIDEO-DIR"); ap.add_argument("--cek", metavar="VIDEO-DIR"); ap.add_argument("--tabel", metavar="HASIL.JSON")
    ap.add_argument("--pertanyaan", default=""); ap.add_argument("--kejadian", default=""); ap.add_argument("--kode", default="")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    if a.kerangka:
        kerangka(a.kerangka, a.pertanyaan, a.kejadian, a.kode)
    elif a.cek:
        cek(a.cek, a.strict)
    elif a.tabel:
        tabel(a.tabel)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
