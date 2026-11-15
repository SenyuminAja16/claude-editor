#!/usr/bin/env python3
"""Buat folder video baru dari channels/_template/video.

Pemakaian: python3 tools/new_video.py <pilar> <seri> <slug> [--title "Judul ID"]
  Sejak 2026-11-09 studio fokus channel Indonesia (channel EN diarsip di arsip/2026-11-09-channel-en/), jadi --bahasa default "id".
  --bahasa en / id,en hanya jalan bila channel EN pilar itu dihidupkan lagi (channel.json ada di channels/<pilar>/).
Contoh:    python3 tools/new_video.py dunia-negara fakta longyearbyen-dilarang-mati
Nomor folder per seri (panjang → L001…, short → S001…, sejak 2026-11-14); nomor episode tampil (stempel "No. 004") dihitung per channel → script.json "nomor".
Juga menyiapkan composition/ (aset dasar + script.json kerangka) lewat tools/hf/init_comp.py.
Lalu: isi script.json → tools/produce.sh --animatic <folder> → --preview → tools/produce.sh <folder>.
"""
import argparse, json, re, shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CH = ROOT / "channels"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pilar"); ap.add_argument("seri"); ap.add_argument("slug")
    ap.add_argument("--title", default=""); ap.add_argument("--title-en", default="")
    ap.add_argument("--negara", default="", help="kode iso2, untuk cek duplikat topik")
    ap.add_argument("--ulang-dari", default="", help="NNN-slug episode lama bila topik sengaja diulang")
    ap.add_argument("--sudut-baru", default="", help="apa yang beda dari episode lama")
    ap.add_argument("--lengan", default="", choices=["", "A", "B", "C"], help="lengan uji topik (bank-topik.md): A uang · B misteri terpecahkan · C bahaya")
    ap.add_argument("--bahasa", default="id", choices=["id", "en", "id,en", "en,id"],
                    help="channel tujuan (default id; EN diarsip sejak 2026-11-09)")
    a = ap.parse_args()
    pil = CH / a.pilar
    if not (pil / "pilar.md").exists():
        sys.exit(f"pilar tidak dikenal: {a.pilar} (pilihan: {[p.name for p in CH.iterdir() if (p/'pilar.md').exists()]})")
    if not (pil / "series" / f"{a.seri}.md").exists():
        sys.exit(f"seri tidak dikenal: {a.seri} (pilihan: {[p.stem for p in (pil/'series').glob('*.md')]})")
    if m0 := re.match(r"[LS]?\d{3}-", a.slug):  # nomor dipasang otomatis; "002-rendang" → "rendang" (temuan 2026-11-10)
        a.slug = a.slug[m0.end():]; print(f"catatan: nomor di slug dibuang, dipakai '{a.slug}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        sys.exit("slug harus huruf kecil/angka dengan tanda '-'")
    import subprocess
    q = " ".join(x for x in [a.title, a.title_en, a.slug.replace("-", " ")] if x)
    chk = subprocess.run([sys.executable, str(ROOT / "tools/cek_duplikat.py"), "--topik", q]
                         + (["--negara", a.negara] if a.negara else []), capture_output=True, text=True).stdout
    if "TOPIK SAMA?" in chk and not a.ulang_dari:
        sys.exit(chk + "\nTopik ini sepertinya sudah pernah dibuat. Kalau sengaja diulang, tambahkan "
                 "--ulang-dari <NNN-slug> --sudut-baru \"...\" (guidelines/pemilihan-topik.md → Topik ulang).")
    if not chk.startswith("OK"):
        print(chk, file=sys.stderr)
    langs = sorted(a.bahasa.split(","))
    chans = [c for c in (json.loads(p.read_text()) for p in sorted(pil.glob("*/channel.json"))) if c["language"] in langs]
    by_lang = {c["language"]: c for c in chans}
    if missing := [l for l in langs if l not in by_lang]:
        sys.exit(f"tidak ada channel aktif berbahasa {missing} di {a.pilar} (channel EN diarsip 2026-11-09: arsip/2026-11-09-channel-en/)")
    vids = pil / "videos"; vids.mkdir(exist_ok=True)
    # nomor PER SERI (pemilik 2026-11-14): video panjang L001, L002 …; Short S001, S002 … (seri lain: tanpa huruf, nomor bersama)
    huruf = {"panjang": "L", "short": "S", "shorts": "S"}.get(a.seri, "")
    nums = [int(m.group(1)) for p in vids.iterdir() if (m := re.fullmatch(rf"{huruf}(\d{{3}})-.+", p.name))]
    vid = f"{huruf}{(max(nums) + 1 if nums else 1):03d}-{a.slug}"
    # nomor episode per CHANNEL = 1 + jumlah video pilar ini untuk channel itu (meta.json → channels.<slug>).
    # Bukan per bahasa: channel baru (Turis Apes, rombak 2026-11-09) mulai dari 001 walau channel lama sebahasa punya video (temuan 001 Finlandia).
    def has(p, lang):
        m = json.loads((p / "meta.json").read_text()) if (p / "meta.json").exists() else {}
        return by_lang[lang]["slug"] in m.get("channels", {})
    nomor = {l: f"{1 + sum(1 for p in vids.iterdir() if re.fullmatch(rf'{huruf}\d{{3}}-.+', p.name) and has(p, l)):03d}" for l in langs}
    dst = vids / vid
    shutil.copytree(CH / "_template" / "video", dst)
    title = a.title or a.slug.replace("-", " ").capitalize()
    subs = {"{{TITLE}}": title, "{{CHANNEL_ID}}": by_lang.get("id", {}).get("name", "—"), "{{CHANNEL_EN}}": by_lang.get("en", {}).get("name", "—")}
    for l in ("id", "en"):
        if l not in langs and (dst / f"script.{l}.md").exists():
            (dst / f"script.{l}.md").unlink()
    for f in dst.glob("*.md"):
        t = f.read_text()
        for k, v in subs.items(): t = t.replace(k, v)
        f.write_text(t)
    for c in chans: (dst / "final" / c["slug"]).mkdir(parents=True, exist_ok=True)
    for lang in by_lang: (dst / "audio" / lang).mkdir(parents=True, exist_ok=True)
    meta = {
        "id": vid, "pillar": a.pilar, "series": a.seri, "status": "riset", "bahasa": langs, "nomor": nomor,
        "title": {l: (a.title if l == "id" else a.title_en) for l in langs},
        "created": date.today().isoformat(),
        "channels": {c["slug"]: {"language": c["language"],
                                 "uploads": {p: {"url": None, "date": None} for p in c["platforms"]},
                                 "metrics": {"48h": {}, "7d": {}}} for c in chans},
        **({"ulang_dari": a.ulang_dari, "sudut_baru": a.sudut_baru} if a.ulang_dari else {}),
        **({"lengan": a.lengan} if a.lengan else {}),
        "history": [{"date": date.today().isoformat(), "status": "riset", "note": "dibuat"}],
    }
    (dst / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools/hf/init_comp.py"), str(dst / "composition"), "--pillar", a.pilar,
                    "--series", a.seri, "--episode", vid[:3]], check=True, stdout=subprocess.DEVNULL)
    sj = dst / "composition" / "script.json"
    if sj.exists():
        cfg = json.loads(sj.read_text())
        cfg["bahasa"], cfg["nomor"] = langs, nomor
        cfg["scenes"] = [s for s in cfg.get("scenes", []) if s.get("lang", langs[0]) in langs]
        if isinstance(cfg.get("order"), dict):
            cfg["order"] = {l: o for l, o in cfg["order"].items() if l in langs}
        sj.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    print(dst.relative_to(ROOT), "· bahasa", ",".join(langs), "· nomor", nomor)

if __name__ == "__main__":
    main()
