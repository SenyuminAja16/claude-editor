"""Animasi 3D Short 003 "Pernah Baca Ini?" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_kejang.py -- --set A [--cek [--tiga]] [--shot 1a,6a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set: A kamar Indonesia malam (1a, 6a, 7a, 7b, akhir) · B loket bioskop (1b) · C ruang keluarga apartemen Jepang 1997/1998
(1c, 3a, 3b, 5c) + C′ luar apartemen (2a, 3c) · D ruang rapat Tokyo 1998 (5a, 5b) · E meja diorama (4a–4c, 6b, 6c).
ATURAN: tanpa kedip/strobo (storyboard.md). Kerangka bersama: umum.py; properti: pustaka.py; tekstur: python3 -I tekstur.py.
Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil (tools/b3d/catat_gpu.py).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
