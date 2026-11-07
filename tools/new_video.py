#!/usr/bin/env python3
"""Buat folder video baru dari channels/_template/video.

Pemakaian: python3 tools/new_video.py <pilar> <seri> <slug> [--title "Judul ID"] [--title-en "Title EN"]
Contoh:    python3 tools/new_video.py dunia-negara cuma-di-negara-ini jepang-tanpa-tempat-sampah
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
    a = ap.parse_args()
    pil = CH / a.pilar
    if not (pil / "pilar.md").exists():
        sys.exit(f"pilar tidak dikenal: {a.pilar} (pilihan: {[p.name for p in CH.iterdir() if (p/'pilar.md').exists()]})")
    if not (pil / "series" / f"{a.seri}.md").exists():
        sys.exit(f"seri tidak dikenal: {a.seri} (pilihan: {[p.stem for p in (pil/'series').glob('*.md')]})")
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
    chans = [json.loads(p.read_text()) for p in sorted(pil.glob("*/channel.json"))]
    by_lang = {c["language"]: c for c in chans}
    vids = pil / "videos"; vids.mkdir(exist_ok=True)
    nums = [int(m.group(1)) for p in vids.iterdir() if (m := re.match(r"(\d{3})-", p.name))]
    vid = f"{(max(nums) + 1 if nums else 1):03d}-{a.slug}"
    dst = vids / vid
    shutil.copytree(CH / "_template" / "video", dst)
    title = a.title or a.slug.replace("-", " ").capitalize()
    subs = {"{{TITLE}}": title, "{{CHANNEL_ID}}": by_lang["id"]["name"], "{{CHANNEL_EN}}": by_lang["en"]["name"]}
    for f in dst.glob("*.md"):
        t = f.read_text()
        for k, v in subs.items(): t = t.replace(k, v)
        f.write_text(t)
    for c in chans: (dst / "final" / c["slug"]).mkdir(parents=True, exist_ok=True)
    for lang in by_lang: (dst / "audio" / lang).mkdir(parents=True, exist_ok=True)
    meta = {
        "id": vid, "pillar": a.pilar, "series": a.seri, "status": "riset",
        "title": {"id": a.title, "en": a.title_en},
        "created": date.today().isoformat(),
        "channels": {c["slug"]: {"language": c["language"],
                                 "uploads": {p: {"url": None, "date": None} for p in c["platforms"]},
                                 "metrics": {"48h": {}, "7d": {}}} for c in chans},
        **({"ulang_dari": a.ulang_dari, "sudut_baru": a.sudut_baru} if a.ulang_dari else {}),
        "history": [{"date": date.today().isoformat(), "status": "riset", "note": "dibuat"}],
    }
    (dst / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools/hf/init_comp.py"), str(dst / "composition"), "--pillar", a.pilar,
                    "--series", a.seri, "--episode", vid[:3]], check=True, stdout=subprocess.DEVNULL)
    print(dst.relative_to(ROOT))

if __name__ == "__main__":
    main()
