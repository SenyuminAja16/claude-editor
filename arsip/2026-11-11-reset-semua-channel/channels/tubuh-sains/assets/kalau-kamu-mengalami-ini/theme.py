"""Tema seri Kalau Kamu Mengalami Ini… / If This Ever Happens to You… (DNA kulit: ../_kulit.py).
Device: meter bahaya 3 tingkat (Aman/Waspada/Bahaya ↔ risk gauge HUD), langkah bernomor dari lembaga resmi.
Puncak bahaya ≤ 2 dtk; solusi lebih lama di layar daripada bahaya."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("kk", {"id": "KALAU KAMU MENGALAMI INI", "en": "IF THIS EVER HAPPENS"}, "tab", {"id": "PANDUAN", "en": "PROTOCOL"},
                   bg="#A7D8FF", focus="#FFB800", focus_en="#FFB020",
                   accent="#D9480F", accent_en="#FF9F43", tape="#B8360B")   # oranye darurat (pembeda seri)
THEME["colors"]["sea"] = "#7FC4FF"  # bg langit sudah #A7D8FF
THEME["outro"] = "checklist"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
THEME["skin"] = "en"   # channel ID memakai kulit Night Scan eks-Secretly Why (keputusan 2026-11-09, sementara per seri)
