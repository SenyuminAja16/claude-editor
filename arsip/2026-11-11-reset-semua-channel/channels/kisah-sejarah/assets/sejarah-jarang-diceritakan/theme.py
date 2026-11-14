"""Tema seri Sejarah yang Jarang Diceritakan / History They Didn't Teach You (DNA kulit: ../_kulit.py).
Device: berkas kasus — tab map "ARSIP TERLUPA", bilah sensor terkelupas ↔ pelat museum "Fig. 1" + catatan kaki."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("sj", {"id": "SEJARAH JARANG DICERITAKAN", "en": "UNTOLD HISTORY"}, "tab", {"id": "ARSIP TERLUPA", "en": "UNTOLD"},
                   bg="#B23A2B", accent="#5B3A6B", focus="#E3A72F", en_accent="#6E1F2A", en_focus="#4E7C7A")
THEME["colors"]["bad"] = "#7A1F14"   # bg sudah merah bata
THEME["outro"] = "timeline"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
