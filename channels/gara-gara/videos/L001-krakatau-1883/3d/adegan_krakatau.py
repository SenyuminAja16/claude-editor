"""Animasi 3D Krakatau 1883 (video panjang 16:9) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_krakatau.py -- --set B [--cek [--tiga]] [--shot 1a,3b] [--f 120,300] [--anim]
        [--range a,b] [--res 1920x1080] [--samples 48] [--out DIR] [--simpan] [--ev 0.0]

--cek  = gambar diam di tengah tiap shot set ini (OUT/cek/<shot>b_NNNNN.png); --tiga = awal/tengah/akhir
--anim = render frame bernomor global ke OUT/frames (semua shot set ini, atau --shot / --range)
Set: B meja cerita · C Selat Sunda & Krakatau · E kapal Loudon (lihat ../storyboard.md). Kerangka bersama: umum.py.
Tekstur: python3 -I tekstur.py (sekali; PNG di tekstur/).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
