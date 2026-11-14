#!/usr/bin/env python3
"""Siapkan folder composition/ HyperFrames untuk satu video (dipanggil tools/new_video.py).

Usage: python3 tools/hf/init_comp.py <composition-dir> --pillar P --series S --episode NNN [--refresh-assets]

- Menyalin aset dasar library/hf-base/assets (font, vendor, sfx, musik, data) ke <comp>/assets.
- Menulis hyperframes.json, package.json, sfx.json, dan script.json kerangka (tidak menimpa yang sudah ada).
--refresh-assets: salin ulang aset dasar (mis. setelah library diperbarui) tanpa menyentuh vo/ dan script.
"""
import argparse, json, pathlib, shutil, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = REPO / "library/hf-base/assets"
HFV = "0.9.19"


OUTRO = {"dunia-negara": ("Negara mana berikutnya?", "Which country next?"),
         "tubuh-sains": ("Bagian tubuh mana berikutnya?", "Which body secret next?"),
         "kisah-sejarah": ("Kisah apa berikutnya?", "Which story next?"),
         "_": ("Topik apa berikutnya?", "What should we cover next?")}


def mid_scene(pillar):
    """Adegan tengah kerangka: globe hanya untuk Dunia & Negara; pilar lain mulai dari kartu dokumen netral."""
    if pillar == "dunia-negara":
        return {"id": "g01", "type": "globe", "vo": {"id": "...", "en": "..."},
                "text": {"id": "Judul globe", "en": "Globe title", "src_id": "Sumber", "src_en": "Source"}}
    return {"id": "g01", "type": "doc", "vo": {"id": "...", "en": "..."},
            "text": {"id": "Judul adegan", "en": "Scene title", "src_id": "Sumber", "src_en": "Source"}}


def channel_voices(pillar, long=False):
    """Suara brand tiap channel dari channels/<pilar>/<channel>/channel.json → "voice" (ElevenLabs).
    ID → set "id-<nama>", EN → set "en". Tanpa channel.json bersuara → Edge (Ardi/Andrew) seperti dulu."""
    voices = {"id-ardi": {"voice": "id-ID-ArdiNeural", "rate": "+18%"}, "en": {"voice": "en-US-AndrewNeural", "rate": "+8%"}}
    default = "id-ardi"
    for p in sorted((REPO / "channels" / pillar).glob("*/channel.json")):
        c = json.loads(p.read_text()); v = (c.get("voice_long") if long else None) or c.get("voice") or {}
        if v.get("engine") != "elevenlabs" or not v.get("voice_id"): continue   # suara belum dipilih (channel baru) → Edge
        key = "en" if c["language"] == "en" else f"id-{v['name'].lower()}"
        voices.pop("id-ardi" if key != "en" else "en", None)
        voices[key] = {k: v[k] for k in ("engine", "voice_id", "model", "speed", "stability", "language_code", "context", "ucapan") if k in v}
        if key != "en": default = key
    if not any(json.loads(p.read_text())["language"] == "en" for p in (REPO / "channels" / pillar).glob("*/channel.json")):
        voices.pop("en", None)   # channel EN diarsip (2026-11-09): tanpa set suara EN
    return {"default_voice": {"id": default}, "voices": voices}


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
    sys.path.insert(0, str(REPO / "tools"))
    from studio import series_rules
    LONG = series_rules(a.pillar, a.series).get("format") == "16:9"
    if LONG:   # video panjang 16:9 (2026-11-11): suara voice_long, tanpa caption karaoke, adegan digambar sendiri (tanpa type)
        w("script.json", {
            "episode": a.episode, "pillar": a.pillar, "series": a.series, "format": "16:9", "captions": False,
            **({"country": {"iso2": "", "num": "", "lat": 0, "lon": 0, "name_id": "", "name_en": ""}} if a.pillar == "dunia-negara" else {}),
            **channel_voices(a.pillar, long=True),
            "chrome": {"kicker": False},
            "order": {"id": ["h00", "h01", "x01"]},
            "scenes": [
                {"id": "h00", "babak": 0, "beat": "hook", "vo": {"id": "Hal paling aneh, langsung ditunjukkan."}, "text": {"id": ""}},
                {"id": "h01", "babak": 0, "beat": "janji", "loop": {"buka": "L1"}, "vo": {"id": "Pertanyaan inti + misi Om Apes?"}, "text": {"id": ""}},
                {"id": "x01", "babak": 4, "beat": "bekal", "loop": {"tutup": "L1"}, "vo": {"id": "Satu kalimat bekal."}, "text": {"id": ""}},
            ],
        })
        return
    w("script.json", {
        "episode": a.episode, "pillar": a.pillar, "series": a.series,
        **({"country": {"iso2": "", "num": "", "lat": 0, "lon": 0, "name_id": "", "name_en": ""}} if a.pillar == "dunia-negara" else {}),
        **channel_voices(a.pillar),
        "order": {"id": ["h00", "g01", "x01"], "en": ["h0e", "g01", "x01"]},
        "scenes": [
            {"id": "h00", "lang": "id", "type": "title", "p": {"sub": "..."}, "vo": {"id": "Hook ID (beda pola dengan EN)."}, "text": {"id": "Hook ID"}},
            {"id": "h0e", "lang": "en", "type": "title", "p": {"sub": "..."}, "vo": {"en": "EN hook (different pattern)."}, "text": {"en": "EN hook"}},
            mid_scene(a.pillar),
            {"id": "x01", "type": "outro", "vo": {"id": "CTA ID.", "en": "EN CTA."}, "text": dict(zip(("id", "en"), OUTRO.get(a.pillar, OUTRO["_"])))},
        ],
    })
    print(comp)


if __name__ == "__main__":
    main()
