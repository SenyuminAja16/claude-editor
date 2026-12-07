"""Animasi 3D Short 008 "Cukup Didorong" (9:16) — semua shot storyboard, satu set per proses Blender.

blender -b --gpu-backend vulkan -P adegan_pintu.py -- --set A [--cek [--tiga]] [--shot 2,7a] [--f 120,300] [--anim]
        [--range a,b] [--res 1080x1920] [--samples 64] [--out DIR] [--simpan] [--ev 0.0] [--tabrakan]

Set (storyboard.md "Latar"): A koridor servis & tangga darurat mal (2, 6d, 6f, 7a, 7b) · B auditorium Teater Iroquois 1903 (1a api, 3b, 3c) ·
C lorong & pintu keluar teater (1b, 4a, 4c, 4d, 4e) · D jalan Chicago bersalju (3a, 5a 1904) · E meja diorama (4b, 5f) ·
F peron stasiun 1903 (5c) · G toko perkakas + ruang belakang (5b, 5e) · H ruang depan rumah 1903 (5d) · J pintu SMA 1908 (5g) ·
K pintu masuk mal Jakarta (6a) · L studio bioskop (6c) · M lobi gedung kantor (6b, 6e) · N galeri atas & sisi panggung (3d, 3e).
ATURAN: tanpa korban di layar, anak hanya dari belakang & jauh (storyboard.md "Aturan khusus").
Kerangka: umum.py; properti: pustaka.py (bawaan S007) + zaman.py + pintu.py (pintu & palang) + teater.py (benda 1903).
Tekstur: python3 -I tekstur.py. Produksi di Colab G4 (render-colab.md); GPU lokal hanya untuk cek kecil.
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umum

modul = importlib.import_module("set_" + umum.SET)
modul.bangun()
umum.selesai(**getattr(modul, "SELESAI", {}))
