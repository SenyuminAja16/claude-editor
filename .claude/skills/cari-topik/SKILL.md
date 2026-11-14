---
name: cari-topik
description: Isi bank topik channel Gara-Gara (kejadian besar → aturan/kebiasaan sekarang) — brainstorm kandidat dari benda/kebiasaan akrab, cek permintaan YouTube (cek_topik --batch), gerbang & skor rubrik, susun antrean. Pakai saat pemilik minta "cari topik", "tambah kandidat", "antrean tipis", atau /cari-topik [jumlah].
---

# Cari topik → `channels/gara-gara/bank-topik.md`

Argumen: `[jumlah kandidat lolos yang diinginkan, default 6]`. Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca
`channels/gara-gara/pilar.md` → `rubrik.md` (gerbang G1–G4, skor K P C G I V, Ditahan, keragaman) → `bank-topik.md` (antrean, Dibuang, Ditahan — jangan ulang yang sudah dibuang).

## 1. Brainstorm (±2× jumlah yang dibutuhkan)
- **Mulai dari benda/kebiasaan penonton**, bukan dari daftar bencana: pintu, bandara, obat, kemasan, kendaraan, stadion, sekolah, rumah sakit, uang, kalender, olahraga, internet. Untuk tiap benda tanya: "aturan/kebiasaan mana yang lahir dari satu kejadian?"
- Tulis tiap kandidat 3 kalimat sesuai `rubrik.md` → Bentuk kandidat (pertanyaan sekarang · kejadian · bekal) + kategori (kebakaran / transportasi / obat & makanan / bencana alam / perang & keamanan / olahraga & kerumunan / teknologi & industri / Indonesia).
- **Gerbang 0 dulu** (`rubrik.md`): tandai F (peristiwa familiar) / R (dampak relate) / O ("ohh gitu"); tanpa satu pun → buang. Prioritaskan F+R.
- Buang di awal: gagal G1 (tak ada jangkar akrab), gagal G4 (Ditahan), hubungan sebab-akibat yang cuma kebetulan urutan waktu, **tanpa kejadian besar penyebab** (aturan yang lahir bertahap).
- Cek cepat G2: cari 1 sumber kredibel yang menyatakan hubungan sebab-akibatnya (WebSearch standard). Belum ketemu → ⚠️, dibuktikan di `/riset-topik`.

## 2. Cek data
```bash
python3 tools/cek_duplikat.py --topik "<pertanyaan sekarang + kejadian>"      # per kandidat
python3 tools/cek_topik.py --batch <scratchpad>/kandidat.txt --json <scratchpad>/hasil.json --judul 3 -n 12
#   kandidat.txt: KODE | kueri ID | kueri EN   (kueri ID = cara awam bertanya; kueri EN = nama kejadian + aturan)
python3 tools/riset_topik.py --tabel <scratchpad>/hasil.json                   # baris markdown dengan C terisi
```
- **Koreksi C dengan membaca judul teratas**: video acak/anak/iklan tidak dihitung. Catat sudut yang dipakai video teratas → nilai G.
- Judul teratas sering memberi kandidat baru atau bukti untuk kandidat lain → catat.

## 3. Skor & tulis
- Isi K, P, G, I, V per `rubrik.md`; skor = 2K + 2P + C + G + I + V. ≥ 15 antrean · 12–14 perkuat sudut · < 12 buang (tulis alasan di "Dibuang").
- Tambahkan ke tabel "Kandidat & skor" di `bank-topik.md`; susun "Antrean" dengan selang-seling kategori (maks. 1 topik Indonesia tiap 3 video).
- Kode baru lanjut nomor terakhir (GG14, GG15 …). Tandai klaim yang belum diverifikasi ⚠️.

## 4. Laporan ke pemilik
Jumlah kandidat dicek, yang lolos (kode, skor, pertanyaan sekarang), yang dibuang beserta alasan singkat, dan usulan episode berikutnya untuk `/riset-topik`.
