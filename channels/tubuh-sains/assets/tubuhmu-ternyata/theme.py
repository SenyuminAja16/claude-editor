"""Tema seri Tubuhmu Ternyata… / Your Body Is Secretly… (DNA kulit: ../_kulit.py).
Device: portal zoom — kaca pembesar berbingkai stiker (ID) / reticle pemindai (EN). Aksen pink tubuh / cyan pindai."""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
THEME = K["theme"]("tt", {"id": "TUBUHMU TERNYATA", "en": "YOUR BODY, SECRETLY"}, "lens", {"id": "NGEH!", "en": "SCANNED"},
                   bg="#C9F2E7", focus="#FF9EB6", focus_en="#5CF2FF", scan=True)
