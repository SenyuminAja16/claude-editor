#!/usr/bin/env python3
"""Siapkan folder composition/ HyperFrames untuk satu video (dipanggil tools/new_video.py).

Usage: python3 tools/hf/init_comp.py <composition-dir> --pillar P --series S --episode NNN [--refresh-assets]

- Menyalin aset dasar library/hf-base/assets (font, vendor, sfx, musik, data) ke <comp>/assets.
- Menulis hyperframes.json, package.json, sfx.json, dan script.json kerangka (tidak menimpa yang sudah ada).
--refresh-assets: salin ulang aset dasar (mis. setelah library diperbarui) tanpa menyentuh vo/ dan script.
"""
import argparse, json, pathlib, shutil

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = REPO / "library/hf-base/assets"
HFV = "0.9.19"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comp"); ap.add_argument("--pillar", required=True); ap.add_argument("--series", required=True)
    ap.add_argument("--episode", required=True); ap.add_argument("--refresh-assets", action="store_true")
    a = ap.parse_args()
    comp = pathlib.Path(a.comp).resolve()
    (comp / "src").mkdir(parents=True, exist_ok=True)
    for sub in BASE.iterdir():
        dst = comp / "assets" / sub.name
        if dst.exists() and a.refresh_assets:
            shutil.rmtree(dst)
        if not dst.exists():
            shutil.copytree(sub, dst)
    w = lambda name, obj: (comp / name).exists() or (comp / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n")
    w("hyperframes.json", {"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                           "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
                           "media": {"autoProxy": True}, "authoringSkill": "hyperframes"})
    w("package.json", {"name": comp.parent.name, "private": True, "type": "module",
                       "scripts": {"dev": f"npx --yes hyperframes@{HFV} preview", "check": f"npx --yes hyperframes@{HFV} check"}})
    w("sfx.json", [])
    w("script.json", {
        "episode": a.episode, "pillar": a.pillar, "series": a.series,
        "country": {"iso2": "", "num": "", "lat": 0, "lon": 0, "name_id": "", "name_en": ""},
        "default_voice": {"id": "id-ardi"},
        "voices": {"id-ardi": {"voice": "id-ID-ArdiNeural", "rate": "+18%"}, "en": {"voice": "en-US-AndrewNeural", "rate": "+8%"}},
        "order": {"id": ["h00", "g01", "x01"], "en": ["h0e", "g01", "x01"]},
        "scenes": [
            {"id": "h00", "lang": "id", "type": "title", "p": {"sub": "..."}, "vo": {"id": "Hook ID (beda pola dengan EN)."}, "text": {"id": "Hook ID"}},
            {"id": "h0e", "lang": "en", "type": "title", "p": {"sub": "..."}, "vo": {"en": "EN hook (different pattern)."}, "text": {"en": "EN hook"}},
            {"id": "g01", "type": "globe", "vo": {"id": "...", "en": "..."}, "text": {"id": "Judul globe", "en": "Globe title", "src_id": "Sumber", "src_en": "Source"}},
            {"id": "x01", "type": "outro", "vo": {"id": "CTA ID.", "en": "EN CTA."}, "text": {"id": "Negara mana berikutnya?", "en": "Which country next?"}},
        ],
    })
    print(comp)


if __name__ == "__main__":
    main()
