"""Animasi 3D Short 007 "Kok Cuma Tiga Angka?" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_darurat.py -- --set A [--cek [--tiga]] [--shot 1a,8a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set (storyboard.md "Latar"): A ruang tamu Indonesia malam (1a, 1b, 8a, 8b) · B Wimpole Street subuh 1935 (2b, 3a, 3c, 3d, 3e) ·
C ruang tamu tetangga 1935 (3b) · D sentral telepon 1935/1937/malam (2c, 4a–4c, 5d–5f, 6d) · E ruang sidang parlemen (5a) ·
F jalan London 1937 + kios telepon (5b, 5c) · G ruang mesin sentral (6a) · H meja telepon piringan terang/gelap (6b, 6e) ·
I jalan London malam berangin (6c) · J meja diorama globe (2a, 7a, 7b) · K call center 112 Indonesia (7c) · L jalan kota sore (7d).
ATURAN: tanpa korban di layar, operator tidak digambarkan malas, benda 1930-an generik (storyboard.md "Aturan khusus").
Kerangka: umum.py; properti: pustaka.py (bawaan S006) + zaman.py (benda 1930-an); tekstur: python3 -I tekstur.py.
Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil.
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
