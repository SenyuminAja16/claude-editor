"""Animasi 3D L002 Hiroshima (16:9, 30 fps) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan.py -- --set B29D [--cek [--tiga]] [--shot 1a,1c] [--f 120,300] [--anim]
        [--range a,b] [--res 1920x1080] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan] [--blur 0.5]

Set = kolom "set" storyboard (set_<SET>.py). Kerangka: umum.py (+ suasana.py); kit: b747.py (awan/langit), pustaka.py, zaman.py (properti 1930–45).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
import detail
detail.jalankan()
import os as _o
if _o.environ.get("DBG"): exec(open(_o.environ["DBG"]).read())
umum.selesai(**getattr(modul, "SELESAI", {}))
