"""Animasi 3D Short 006 "Kok Diteruskan Berkali-kali?" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_wa.py -- --set A [--cek [--tiga]] [--shot 1a,6a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set: A ruang tamu malam hari ini (1a, 1b, 6a, 6b, 8a, 8b, 8c, akhir) · B pasar mingguan desa Maharashtra 2018 (3a–3d) + kosong (3e) ·
C meja diorama: globe, peta India, HP miniatur & benang, kartu gelembung, corong (2a, 2b, 3f, 4a, 4b, 5a–5e, 6c, 7a, 7b) ·
D jalan kampung Kendal sore 2018 (7c).
ATURAN: tanpa kekerasan, orang India tidak dikarikaturkan, isi hoaks tak terbaca, chat mirip WhatsApp tanpa logo (storyboard.md).
Kerangka: umum.py; properti: pustaka.py (bawaan Short 005) + alam.py; tekstur: python3 -I tekstur.py.
Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil (tools/b3d/catat_gpu.py).
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
