"""Tema seri Mitos atau Fakta? / Myth or Fact? (DNA kulit: ../_kulit.py).
Device: penyingkapan vonis (kartu balik ✗ MITOS / ✓ FAKTA / ½ SETENGAH BENAR ↔ panel hasil pindai) — bukan stempel.
Vonis selalu bentuk + kata, tidak hanya warna."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("mf", {"id": "MITOS ATAU FAKTA?", "en": "MYTH OR FACT?"}, "verdict", {"id": "MITOS", "en": "MYTH"},
                   bg="#D9C8FF", focus="#FF5D73", focus_en="#FF5FA2")
THEME["outro"] = "verdict"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
