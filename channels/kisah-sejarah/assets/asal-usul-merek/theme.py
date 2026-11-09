"""Tema seri Asal-Usul Merek Terkenal / How This Brand Began (DNA kulit: ../_kulit.py).
Device: buku besar & tahun berdiri; kwitansi dengan lubang plong "LUNAS" (bukan stempel) ↔ ledger + kartus "Est. 1972".
Merek: nama ditulis dengan font channel, produk digambar generik, TANPA logo/kemasan asli (guidelines/kepatuhan.md)."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("am", {"id": "ASAL-USUL MEREK", "en": "BRAND ORIGINS"}, "ticket", {"id": "LUNAS", "en": "EST."},
                   bg="#2F5D50", accent="#E0B43C", focus="#3E7C4F", en_accent="#2F5E46", en_focus="#B08D3C")
THEME["outro"] = "shelf"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
