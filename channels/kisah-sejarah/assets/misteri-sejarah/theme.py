"""Tema seri Misteri Sejarah / Unsolved History — khusus Kronika Tales (DNA kulit: ../_kulit.py).
Device: berkas petunjuk — pelat ukiran "Clue I/II/III", kaca pembesar, kartus "UNSOLVED".
ID (Lembar Zaman): latar plum gelap #3B2A4A + teal, lencana kaca pembesar "MISTERI". EN (Kronika Tales): biru malam + kuning lentera."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("ms", {"id": "MISTERI SEJARAH", "en": "UNSOLVED HISTORY"}, "lens", {"id": "MISTERI", "en": "UNSOLVED"},
                   bg="#3B2A4A", accent="#2E7D7A", focus="#E3A72F", en_accent="#23395B", en_focus="#C8962E")
# belum ada trek "ms": pakai trek misteri CC0 yang sudah ada (sj + tm), urutan tetap
_mystery = ("mystery", "suspense", "detective", "eerie", "lost-memories", "atmosphere")
THEME["music_pool"] = [f for f in K["pool"]("sj") + K["pool"]("tm") if any(w in f for w in _mystery)]
THEME["outro"] = "casefile"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
THEME["skin"] = "en"   # channel ID memakai kulit Engraved Storybook eks-Kronika Tales (keputusan 2026-11-09, sementara per seri)
