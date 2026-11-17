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
- **Hook** ≤12 kata, menyebut **di mana** bendanya ditemui penonton ("Kenapa di pantai ada rambu…", pemilik 2026-11-17), "Kenapa [aturan/kebiasaan], padahal [anggapan penonton]?". **"gara-gara …" ≤10 dtk** (biasanya beat 2).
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
Harus tanpa ⚠: hook (≤12 kata, pola), "gara-gara" ≤10 dtk, ≤3 angka (lunak), jumlah kata sesuai patokan, beat "Lalu/Kemudian", sapaan/CTA, tempo Short
(`suara.json` → `short.patokan`). Butir yang tidak bisa dicek mesin, periksa sendiri: penutup langsung dimengerti, pembanding istilah,
satu pembalik, klaim hook tidak ditarik kembali. Revisi → tunjukkan baris lama/baru ke pemilik sebelum TTS (kuota ElevenLabs).

## 4. TTS (hanya bila pemilik setuju)
```bash
python3 -I tools/narasi.py <folder-video>
```
`cek_tempo.py` mode Short keluar otomatis (kata/mnt per 10 dtk, jeda tengah ≤1,2 dtk). Dengarkan hook, jawaban, dan penutup.
Jangan melonggarkan jeda sebelum pemilik bilang terburu-buru.

## 5. Sesudahnya
Storyboard, 3D (Colab), rakit dengan J-cut (`J_CUT` di rakit Short 001), `kenyaringan.py`, QA — `gaya-visual.md` dan `shorts.md` "Suara Short".
Catat masukan pemilik di `feedback.md` video.

## 6. Perbarui skill ini
Bila pemilik memberi masukan naskah Short baru, naikkan ke `shorts.md` (aturan) dan ke skill ini; angka patokan di `suara.json` → `short.patokan`.
Setelah 6–10 Short (bersama data retensi), evaluasi ulang patokan dan uji A/B "Kenapa…padahal" vs "Tahukah kamu".
