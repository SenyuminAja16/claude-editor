"""Animasi 3D Short 005 "Kok Ada Rambu Ini?" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_rambu.py -- --set A [--cek [--tiga]] [--shot 1a,6a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set: A pantai wisata Indonesia hari ini (1a, 1b, 6a, 6b, 7a, 7b, 7c, akhir) · B pesisir Aceh pagi 26 Des 2004 (2a) + pantai kosong (3d) ·
C meja diorama peta Samudra Hindia (3a, 3b, 3c, 4b dua samudra, 5a) · D ruang pemantau Hawaii 2004 (4a, 4c, 4d) ·
E ruang pemantau Jakarta (5b, 5c).
ATURAN: tanpa gelombang menghantam apa pun, tanpa korban, tanpa logo lembaga (storyboard.md). Kerangka: umum.py; properti: pustaka.py
(bawaan Short 004) + alam.py (pantai); tekstur: python3 -I tekstur.py.
Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil (tools/b3d/catat_gpu.py).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
