"""Animasi 3D Short 004 "Kok Disegel?" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_segel.py -- --set A [--cek [--tiga]] [--shot 1a,6a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set: A dapur Indonesia malam (1a, 1b, 6a) · B apotek Indonesia siang (7a, 7b, akhir) · C toko obat Chicago 1982 (2a, 2b, 4b malam) ·
D dapur Kellerman (3a) + D′ rumah Janus (3b, 3c) · E meja diorama (4a, 4c, 5b, 5c) · F kantor pemerintah Washington 1982 (5a).
ATURAN: tanpa cara meracuni, tanpa korban, tanpa merek (storyboard.md). Kerangka: umum.py; properti: pustaka.py; tekstur: python3 -I tekstur.py.
Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil (tools/b3d/catat_gpu.py).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
