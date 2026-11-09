"""Tema seri Kisah Nyata Luar Biasa / Unbelievable True Stories (DNA kulit: ../_kulit.py).
Device: penghitung hari ("HARI KE-49" di sobekan kalender ↔ "Log, Day 49"), rute benang merah / garis tinta.
Kicker ID TIDAK memakai "KISAH NYATA" (lekat dengan konten sensasional) → "INI BENAR TERJADI"."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("kn", {"id": "INI BENAR TERJADI", "en": "TRUE STORIES"}, "calendar", {"id": "BERTAHAN", "en": "SURVIVED"},
                   bg="#2C3E6B", accent="#E86A33", focus="#2E7D7A", en_accent="#B3261E", en_focus="#D9A441")
THEME["outro"] = "calendar"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
