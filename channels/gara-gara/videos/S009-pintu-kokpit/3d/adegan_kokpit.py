"""Animasi 3D Short 009 "Terkunci di Luar" (9:16, 30 fps) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_kokpit.py -- --set B [--cek [--tiga]] [--shot 2a,7a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan] [--blur 0.5]

Set (storyboard.md "Latar"): A lorong depan kabin 2015 · B kabin masa kini · C kokpit dalam (modern & 2015) · D kokpit 1990-an ·
E ruang pelatihan · F ruang tamu 2001 · G hanggar 2002 · H maket pintu · I landasan senja · J bandara Barcelona · K Alpen ·
L meja penyelidik · M kantor badan penerbangan.
Kerangka: umum.py (+ suasana.py); kit: pesawat.py, kabin.py; properti lain: pustaka.py.
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
import detail
detail.jalankan()
umum.selesai(**getattr(modul, "SELESAI", {}))
