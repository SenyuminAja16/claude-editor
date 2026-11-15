"""Animasi 3D Short 002 "Cuma Mau Belanja" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_satpam.py -- --set A [--cek [--tiga]] [--shot 1a,2b] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0]

Set: A pintu mal & parkir (hari ini) · B Jalan Legian Kuta (malam 2002) · C hotel 2003 + C′ sesudahnya (5a–5b) ·
D hotel 2009 (lobi, dok karyawan, restoran). Shot 2a (kilat putih) dibuat saat merakit. Kerangka bersama: umum.py.
Tekstur: python3 -I tekstur.py (sekali; PNG di tekstur/). Render di GPU lokal, satu proses; mutu s64 1080×1920 (pemilik).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
