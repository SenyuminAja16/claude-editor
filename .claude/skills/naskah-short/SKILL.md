---
name: naskah-short
description: Tulis atau revisi naskah Short channel Gara-Gara (script.id.md, tabel beat sebab-akibat "Kenapa … padahal …?") dari research.md — hook ≤12 kata, jawaban "gara-gara" ≤10 dtk, satu pembalik, kalimat jejak, penutup yang langsung dimengerti, lalu cek otomatis (narasi.py --cek), TTS, dan cek_tempo. Pakai saat pemilik minta "tulis naskah Short", "revisi Short", "Short v2", atau /naskah-short [folder video].
---

# Naskah Short (Gara-Gara)

Argumen: folder video Short (mis. `channels/gara-gara/videos/S001-cairan-100-ml`). Pesan ke pemilik dalam Bahasa Indonesia.
Short = jalur sendiri, rapat, potong keras. **Patokan video panjang (tempo 112–122, profil `Tempo:`, `[Pindah: …]`, kalimat jembatan panjang,
pertanyaan besar ditahan sampai puncak) TIDAK berlaku di sini.**

## 0. Baca
`channels/gara-gara/series/shorts.md` (konsep, aturan naskah, tempo, pindah tempat, suara) → `gaya-tutur.md` (kalimat untuk telinga;
"Teknik cerita" butir 3 "tapi/karena itu") → `research.md` video (klaim bernomor) → `feedback.md` video (bila revisi).
Revisi: simpan versi lama dulu (`script.short-vN.md`), jangan timpa tanpa salinan.

## 1. Rantai sebelum menulis
Tulis satu baris per mata rantai, tiap mata rantai bersumber:
benda/kebiasaan akrab (hook) → kejadian (tahun, tempat, pihak nyata) → **pembalik** ("masalahnya…": kenapa kejadian itu melahirkan aturan) →
aturan yang lahir → jejak ("setiap kali kamu…") → penutup yang menjawab hook.
Uji: di antara dua mata rantai harus cocok kata "karena itu" / "tapi" / "makanya". Bila hanya cocok "lalu", mata rantainya lemah.

## 2. Tulis `script.id.md`
- Kepala: judul + versi, satu baris alasan revisi, `Nada TTS: `[calm, curious storytelling]`` (atau nada lain).
- Tabel beat `| # | Detik | Beat | Narasi | Teks layar / visual | Klaim |`: hook → jawaban → kejadian → pembalik → aturan → jejak → penutup.
  Hanya kolom Narasi yang dibacakan (`tools/narasi.py`). Tabel `## Ucapan TTS` untuk istilah asing/singkatan.
- **Tes A DIHENTIKAN pemilik 2026-11-24** (views tak naik; S007 hook lama 6,8 rb vs S008–S010 1,3–1,9 rb). **S011–S013 = Tes C (`uji-hook.md`): S011 "Pernah mikir nggak… tapi… malah", S012 "Bayangin kamu…", S013 "Kamu kira…"** + tambahan Tes B: pertanyaan pengalaman penonton di kalimat terakhir, komentar di-pin (fakta tambahan + pertanyaan), akhir menyambung ke frame pertama. Catatan lama — S008–S010 = **Tes A "peristiwa dulu"**: beat 1 = momen kejadian
  sebagai pernyataan ≤12 kata (tahun/tempat + apa yang terjadi, mis. "2010. Hampir tiap minggu, tabung melon meledak di dapur."), visual detik 0
  sudah bergerak (momen paling dramatis, teks besar tahun/angka, SFX di dtk 0, tanpa shot pembuka tenang), lalu "Gara-gara itu, [benda di
  tempat penonton] sekarang …" **≤6 dtk**. Pertanyaan "kenapa" boleh menyusul di beat 2, tidak wajib. S012–S015 = Tes B (pola pemenang +
  penutup pertanyaan pengalaman penonton + komentar di-pin + ending menyambung ke frame pertama). Selesai uji → pola pemenang ditulis di sini.
- **Hook pola lama (patokan S001–S007)** ≤12 kata, menyebut **di mana** bendanya ditemui penonton ("Kenapa di pantai ada rambu…", pemilik 2026-11-17), "Kenapa [aturan/kebiasaan], padahal [anggapan penonton]?". **"gara-gara …" ≤10 dtk** (biasanya beat 2). Bagian "padahal" menyebut benda penonton secara utuh, bukan kata samar ("nomor lain belasan" ✗ → "nomor HP-mu belasan angka" ✓, pemilik 2026-11-19).
- ≤3 angka di luar tahun (boleh lebih bila angka itu yang membuat penjelasan jelas). **Durasi mengikuti penjelasan** (pemilik 2026-11-17, Short 005: "soal durasi jangan terlalu dipermasalahin, utamakan kualitas naskah dan penjelasan"): jangan memangkas mata rantai, bukti, atau angka demi durasi, dan jangan melaporkan durasi sebagai masalah; patokan longgar di `suara.json` → `short.patokan` (narasi ≤110 dtk, ≤260 kata). Yang dijaga: tempo stabil ±135–145 kata/mnt dan penjelasan enak didengar. Tanpa sapaan, tanpa CTA, tanpa "part 2".
  supaya jelas; yang dijaga tempo stabil ±145 kata/mnt seperti Short 001). Jangan memadatkan penjelasan demi durasi. Tanpa sapaan, tanpa CTA, tanpa "part 2".
- **Suasana:** sesudah momen berat (korban, ledakan) boleh `[hening satu detik]` di kolom visual beat itu; nada TTS sesuai suasana topik.
- Setiap ganti tempat/waktu terbaca dalam satu detik: tempat disebut di narasi **atau** label tag tanggal · lokasi di shot pertamanya.
- **Penutup** menjawab hook langsung, bahasa sehari-hari, tanpa kiasan yang harus ditebak (pelajaran Short 001 v5).
  Istilah teknis selalu diberi pembanding akrab ("pemindai 3D, mirip CT scan di rumah sakit").
- Semua klaim bersumber (`riset-fakta.md`). Gambaran kebiasaan ("menuang sampo ke botol kecil") boleh, asal bukan klaim fakta.
- Di bawah tabel: "Daftar periksa B" (butir `shorts.md`) dengan status tiap butir.

## 3. Cek sebelum TTS (tanpa kuota)
```bash
python3 -I tools/narasi.py <folder-video> --cek
```
Harus tanpa ⚠: hook (≤12 kata, pola lama atau "peristiwa dulu" — dikenali otomatis bila beat 1 tidak diawali "Kenapa"/"Tahukah kamu"), "gara-gara" ≤10 dtk (peristiwa dulu: ≤6), ≤3 angka (lunak), jumlah kata sesuai patokan, beat "Lalu/Kemudian", sapaan/CTA, tempo Short
(`suara.json` → `short.patokan`). Butir yang tidak bisa dicek mesin, periksa sendiri: penutup langsung dimengerti, pembanding istilah,
satu pembalik, klaim hook tidak ditarik kembali. Revisi → tunjukkan baris lama/baru ke pemilik sebelum TTS (kuota ElevenLabs).

## 4. TTS (hanya bila pemilik setuju)
```bash
python3 -I tools/narasi.py <folder-video>
```
`cek_tempo.py` mode Short keluar otomatis (kata/mnt per 10 dtk, jeda tengah ≤1,2 dtk). Dengarkan hook, jawaban, dan penutup.
Jangan melonggarkan jeda sebelum pemilik bilang terburu-buru.

## 5. Sesudahnya
Storyboard (dengan tabel latar → detik/% → shot; patokan "Variasi latar & sudut" di `shorts.md`: ≥1 latar per ±15 dtk, satu latar ≤25% durasi), 3D (Colab), rakit dengan J-cut (`J_CUT` di rakit Short 001), `kenyaringan.py`, QA — `gaya-visual.md` dan `shorts.md` "Suara Short".
Catat masukan pemilik di `feedback.md` video.

## 6. Perbarui skill ini
Bila pemilik memberi masukan naskah Short baru, naikkan ke `shorts.md` (aturan) dan ke skill ini; angka patokan di `suara.json` → `short.patokan`.
Evaluasi 7 Short pertama (2026-11-20, memori analisis minggu 1): views mentok ±1.300 di hari tayang, 35–50 % langsung menggeser, 0 share →
uji A/B berjalan di `channels/gara-gara/uji-hook.md` (checkpoint 25, 27 Nov, 1 Des). Isi tabel pencatatan di file itu setiap H+1.

- **Kolom visual & storyboard = kejadian yang dibacakan (pemilik 2026-11-22):** tiap beat/shot memperlihatkan aksi atau benda yang disebut kalimatnya secara langsung (mesin mati → mesin padam; pembajakan → kokpit saat itu, **bukan** orang menonton berita); korban tewas boleh jasad tertutup kain/jerami (tanpa darah/luka/wajah); warna `grade(hidup=0.25–0.3)` — `gaya-visual.md` → "Adegan = isi naskah & warna lebih hidup".
- **Visual (2026-11-21, Short & panjang):** prinsip gaya dari acuan pemilik, disesuaikan dengan tema & era tiap video (bukan meniru, bukan aturan baku): kedalaman berlapis, cahaya bersumber, suasana, kamera aktif, sesekali membingkai lewat celah/pintu, figuran di tempat umum; tokoh `halus=True`, 30 fps — `gaya-visual.md` → "Upgrade visual 2026-11-21".
