"""Animasi 3D Short 011 "Kok Duduk Semua?" (9:16, 30 fps) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan.py -- --set A [--cek [--tiga]] [--shot 1a,8b] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan] [--blur 0.5]

Set (storyboard.md "Latar"): A stadion Inggris modern · B Hillsborough luar 1989 · C tribun Leppings Lane 1989 · D meja dapur 1989 ·
E pengadilan 2016 · F diorama tribun · G ruang kerja hakim 1990 · H parlemen 1990 / bongkar teras 1994 · J stadion lama Indonesia ·
K GBK · L JIS · M Kanjuruhan · N peta Inggris.
Kerangka: umum.py (+ suasana.py); kit: stadion.py (mangkuk, tribun, kursi & penonton instans), pustaka.py.
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
import detail
detail.jalankan()
umum.selesai(**getattr(modul, "SELESAI", {}))
