"""Animasi 3D Short 010 "Tanpa Mesin di Atas Jawa" (9:16, 30 fps) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan.py -- --set A [--cek [--tiga]] [--shot 1a,8b] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan] [--blur 0.5]

Set (storyboard.md "Latar"): A langit luar 747 1982 · B terminal Soekarno-Hatta 2026 · C Anak Krakatau · D kabin 747 1982 ·
E kokpit 747 1982 · F gunung api (Galunggung malam / pos 1987 / siang 2026) · G dalam mesin jet · H landasan Jakarta 1982 ·
I 747 Singapore 1982 · J hanggar 1982 · K sidang Montreal 1987 · P diorama peta · M pos PVMBG · N Darwin · O ruang kendali Kemenhub.
Kerangka: umum.py (+ suasana.py); kit: b747.py (luar 747 + mesin berpendar), pesawat.py/kabin.py (kabin & kokpit), pustaka.py.
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
import detail
detail.jalankan()
umum.selesai(**getattr(modul, "SELESAI", {}))
