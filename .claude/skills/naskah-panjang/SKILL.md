---
name: naskah-panjang
description: Tulis atau revisi naskah video panjang channel Gara-Gara (script.id.md) dari research.md — tempo 112–122 kata/mnt dengan jeda, adegan dikelompokkan per tempat, setiap pindah tempat/waktu diberi catatan [Pindah: …] + kalimat jembatan, lalu cek tempo (narasi.py --cek), TTS, cek_tempo, dan rencana transisi di storyboard. Pakai saat pemilik minta "tulis naskah", "revisi naskah", "naskah v2", "perbaiki tempo/transisi", atau /naskah-panjang [folder video].
---

# Naskah video panjang (Gara-Gara)

Argumen: folder video (mis. `channels/gara-gara/videos/L001-krakatau-1883`). Pesan ke pemilik dalam Bahasa Indonesia.
Pelajaran utama (Krakatau v1, pemilik 2026-11-13): narator terlalu cepat, terlalu sering pindah waktu/tempat, pindah kapal tanpa kalimat penanda,
lompatan ke masa kini terasa dipotong. Menit 7 v1 (118 kata/mnt, ±18 dtk jeda/mnt, shot ±6 dtk) = acuan "pas".

## 0. Baca
`channels/gara-gara/series/panjang.md` (struktur, akhir, tempo) → `gaya-tutur.md` (cara menulis kalimat + **"Tempo & jembatan"** + **"Teknik cerita"**) →
`gaya-visual.md` **"Transisi & tempo gambar"** → `research.md` video (klaim bernomor) → `feedback.md` video (bila revisi).
Revisi: simpan versi lama dulu (`script.vN.md`), jangan timpa tanpa salinan.

## 1. Peta cerita sebelum menulis
Tulis dulu (dan tunjukkan ke pemilik bila struktur berubah besar):
- **Pertanyaan besar** video (dibuka di pembuka, tuntas di puncak) dan **pertanyaan kecil tiap babak** (buka di awal, jawab di akhir) — `gaya-tutur.md` "Teknik cerita".
- **Pemeran:** 1 tokoh utama atau 2 yang terkait; tokoh kecil singkat.
- *(pilihan, bila cocok dengan topiknya)* **jam yang berdetak** dan titik **penonton tahu lebih banyak** — biasanya untuk peristiwa yang
  ujungnya sudah diketahui (bencana, kecelakaan). Topik lain: lewati saja, jangan dipaksakan.
- **Peta tempo:** tiap bagian `rapat` / `sedang` / `lega` (tegang menuju puncak = rapat; sesudah puncak, korban, penutup = lega).
- Daftar babak sebagai urutan **tempat/tokoh** (mis. Anyer → Loudon → Charles Bal → Batavia → Loudon …), bukan urutan jam; tiap pindah berakhir di titik menggantung.
- Kelompokkan: satu tempat sampai satu momen tuntas, baru pindah. Target ≤2,5 pindah/mnt (10 mnt ≤ ±20–25 pindah), tanpa A→B→A dalam 30 dtk.
- Kejadian serentak: tuntaskan A, lalu "Sementara itu, di B…". Kapal/tokoh sejenis: selalu sebut nama + pembeda.
- Tandai lompatan besar (mis. ke masa kini) sebagai **penutup babak**.
Tunjukkan peta ini ke pemilik bila struktur berubah besar dari versi sebelumnya.

## 2. Tulis `script.id.md`
- Format tetap (dibaca `tools/narasi.py`): `## N. Judul` per bagian + baris `Nada TTS: `[…]`` + baris `Tempo: rapat|sedang|lega`, catatan visual `[…]` di baris sendiri, `[klaim 1, 2]`,
  tabel `## Ucapan TTS` untuk nama asing.
- **Setiap pindah tempat/waktu = catatan `[Pindah: Tempat, waktu. visual…]`** (isi sampai titik pertama = nama tempat/waktu; tempat sebelum koma
  dipakai untuk mendeteksi bolak-balik, jadi pakai nama tempat yang konsisten). Jeda "pindah" 2,0 dtk otomatis.
- **Kalimat pertama sesudah `[Pindah: …]` = kalimat jembatan** yang menyebut tempat/waktu/tokoh baru (contoh di `gaya-tutur.md`).
- Sesudah momen besar: satu kalimat pendek atau `[Hening dua detik.]` sebelum fakta berikutnya.
- Momen penting = **adegan** (satu tempat, detail indra bersumber), konteks = **ringkasan** pendek. Antar-beat: "tapi"/"karena itu", bukan "lalu".
- Jumlah kata: 10 mnt ≈ 1.150–1.200 kata. Jangan menambah kata pengisi untuk memperpanjang; jangan memadatkan untuk memperpendek — buang fakta.
- Semua klaim tetap bersumber (`riset-fakta.md`); kalimat jembatan tidak boleh mengarang fakta baru (jarak/waktu dari research.md).

## 3. Cek sebelum TTS (tanpa kuota)
```bash
python3 -I tools/narasi.py <folder-video> --cek
```
Harus: perkiraan 112–122 kata/mnt, ≥2 macam tempo, tidak ada bagian >132 kata/mnt, ≤2,5 pindah/mnt, tidak ada "bolak-balik",
tidak ada "Lalu/Kemudian" pembuka adegan, tidak ada "tanpa kalimat jembatan yang jelas"
(peringatan jembatan = heuristik; bila kalimatnya memang menjembatani, sebutkan alasannya). Revisi → tunjukkan baris yang berubah ke pemilik
(perbandingan lama/baru) sebelum TTS, karena TTS memakai kuota ElevenLabs.

## 4. TTS (hanya bila pemilik setuju)
```bash
python3 -I tools/narasi.py <folder-video>
```
Laporan `cek_tempo.py --narasi` keluar otomatis: setiap menit ≤135 kata/mnt dan ≥12 dtk jeda. Dengarkan contoh 3 titik (awal, pindah, penutup).

## 5. Storyboard + transisi
Di `storyboard_data.py` video (simpan lewat `tools/rencana_shot.py`, isi `TRANSISI` dan `EKOR_BEKU`): shot pertama tiap adegan `pindah` = **shot pembuka lebar** (±3–4 dtk, kamera pelan) + label tanggal-lokasi,
dan tulis kolom `transisi` ke `shots-rencana.json` untuk shot itu: `{"jenis": "larut", "dtk": 0.8}` (tempat lain, hari sama),
`{"jenis": "gelap", "dtk": 1.2}` (lompatan waktu/akhir babak; masa kini ±1,5), `putih` hanya kilatan. Jangan potong antara dua sudut dekat
benda yang sama. `TEMPAT = {shot: set}` untuk shot set lain yang masih di tempat cerita yang sama (pemandangan pantai dari geladak kapal):
potong langsung boleh, tidak dihitung pindah. Revisi: pakai ulang ID shot lama (skrip 3D tetap cocok); shot yang tak dipakai masuk
`DIBUANG = {shot: set}` (rentang hantu di `3d/umum.py`, fungsi shot-nya tidak perlu dihapus). Lalu:
```bash
python3 -I tools/cek_tempo.py <folder-video>
```
Harus tanpa peringatan "ganti set tanpa transisi", "bolak-balik", "adegan pindah … tanpa shot bertransisi", "rata-rata shot < 4,5".

## 6. Sesudah render 3D
`python3 tools/sambung_latar.py <folder-video> --seg <folder seg> --keluar <folder-video>/composition/assets/video/latar.mp4`
(transisi diterapkan, durasi tetap). Di `composition/rakit.py` pakai `from j_cut import j_cut` (`tools/j_cut.py`; contoh di rakit Krakatau) agar suasana tempat baru masuk sebelum gambarnya.
Suara: **tanpa ducking** (pemilik 2026-11-14: efek harus terasa penuh). Titik keras karena efek dibiarkan (cek campuran `tools/campur_suara.py` opsional, hanya bila narasi
terdengar tertutup). Sesudah render: `python3 tools/kenyaringan.py` (−14 LUFS).
QA seperti biasa (`gaya-visual.md` "QA visual"). Catat hasil di `feedback.md` video.

## 7. Perbarui skill ini
Angka tempo/perpindahan = titik awal dari Krakatau v1, disimpan di `channels/gara-gara/suara.json` → `patokan_panjang` (bukan di kode).
Bila pemilik memberi masukan tempo/transisi baru, atau setelah 3 video panjang (bersama data retensi), ubah angka di sana dan perbarui
`gaya-tutur.md` / `gaya-visual.md` / skill ini. Contoh di dokumen (Loudon, Lindemann) hanya ilustrasi, bukan pola wajib.

- **Visual (2026-11-21, Short & panjang):** prinsip gaya dari acuan pemilik, disesuaikan dengan tema & era tiap video (bukan meniru, bukan aturan baku): kedalaman berlapis, cahaya bersumber, suasana, kamera aktif, sesekali membingkai lewat celah/pintu, figuran di tempat umum; tokoh `halus=True`, 30 fps — `gaya-visual.md` → "Upgrade visual 2026-11-21".
