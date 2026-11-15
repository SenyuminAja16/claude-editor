"""J-cut untuk suara suasana di perpindahan tempat/waktu (gaya-visual.md "Transisi & tempo gambar").

Dipakai oleh composition/rakit.py tiap video:
    sys.path.insert(0, <repo>/tools); from j_cut import j_cut
    lebih_awal, fade_keluar = j_cut(shot.get("transisi"))
Suasana tempat baru mulai `lebih_awal` detik SEBELUM gambarnya (fade-in = 0,5 + lebih_awal) dan suasana lama memudar
`fade_keluar` detik di akhir shot sebelumnya. Shot tanpa transisi (potong biasa) = (0, 0,5).
Jenis transisi sama dengan tools/sambung_latar.py: larut, gelap, putih.

Short (potong keras ganti tempat, tanpa larut/gelap): j_cut(None, potong_keras=POTONG_KERAS) → suasana tempat baru
masuk 0,3 dtk sebelum potongan, jadi potongannya terasa disengaja (contoh: videos/S001-cairan-100-ml/composition/rakit.py).
"""

POTONG_KERAS = 0.3


def j_cut(transisi, potong_keras=0.0):
    if not transisi:
        return potong_keras, 0.5
    d = float(transisi.get("dtk", 0.6))
    return {
        "larut": (0.8, max(0.5, d)),              # suara baru terdengar sebelum gambar mulai melarut
        "gelap": (d / 2 + 0.3, max(0.5, d / 2)),  # suara baru naik di tengah layar gelap
        "putih": (0.0, 0.3),                      # kilatan: potong keras, tanpa jembatan
    }.get(transisi.get("jenis"), (0.0, 0.5))
