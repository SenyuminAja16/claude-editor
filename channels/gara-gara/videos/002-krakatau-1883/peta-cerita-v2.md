# Peta cerita v2 — Krakatau 1883 (2026-11-14, menunggu persetujuan pemilik)

Dasar: naskah v4 (`script.id.md`, dipakai render v1) + ulasan pemilik v1 (`feedback.md`): tempo terlalu cepat, terlalu sering pindah,
Charles Bal vs Loudon membingungkan (1:43), balik ke Loudon tanpa penanda (2:13), New York → masa kini mendadak, jam saku silau.
Isi fakta tetap dari `research.md`; tidak ada klaim baru.

## Pertanyaan
- **Pertanyaan besar:** "Satu kapal uap mengalami semuanya dari dekat — apakah ia selamat, dan apa yang dicatat kaptennya?"
  Dibuka di pembuka (taruhan v1 sudah ada), dijawab di babak 7 ("Loudon selamat… dari catatan itulah kita tahu").
- **Pertanyaan kecil per babak** (buka di awal → jawab di akhir → buka berikutnya):
  1. Apa yang didengar orang Rodrigues? → Krakatau. Buka: kapal itu.
  2. Kenapa tidak ada yang lari? → tiga bulan "terbiasa", jadwal tetap jadwal. Buka: dentuman belum berhenti.
  3. Kenapa tak ada perahu dari darat? → tak bisa didarati. Buka: "baru permulaan".
  4. Seberapa keras? → terdengar 4.800 km, tercatat di seluruh dunia. Buka: "bukan yang paling mematikan".
  5. Apa yang lebih mematikan? → laut dan awan panas. Loudon menghadapi gelombang (setengah jawaban pertanyaan besar).
  6. (korban, tanpa pertanyaan) 7. Apakah Loudon selamat? → ya, dan catatannya sampai ke kita. 8. Pertanyaan ke penonton.

## Pemeran
Poros: **Kapten Lindemann (kapal pos Loudon)**. Tokoh kecil: Kapten Watson (Charles Bal, **sekali saja** di babak 2), agen Lloyd's (Batavia),
Kapten Morris (Chyebassa), Nyonya Beyerinck (Ketimbang). Penanda tetap: Loudon = "kapal pos/kapal uap Loudon"; Charles Bal = "kapal layar dagang".
Jam berdetak: jam saku 10.02 (pembuka, 10.02, penutup) + jam di catatan kapal Lindemann. Penonton tahu lebih banyak: pukul 10.02 disebut di pembuka.

## Babak (urutan tempat) · tempo · transisi masuk
| # | Babak | Tempat berurutan (`[Pindah]`) | Tempo | Berubah dari v1 |
|---|---|---|---|---|
| 1 | Pembuka 0:00–0:45 | jam saku → Rodrigues → peta | sedang | jam saku versi baru (tidak silau, tanpa lompatan sudut 1a→1b) |
| 2 | Tiga bulan batuk 0:45–2:20 | Selat Sunda, Mei → Anyer, Minggu siang (Loudon) → Selat, sore (Charles Bal) → Batavia, sore | sedang | jembatan "Sementara itu, lebih dekat ke gunung, ada kapal lain. Bukan kapal uap…"; Batavia diakhiri "dentuman itu belum berhenti" (tidak lompat ke pagi lalu mundur ke malam) |
| 3 | Malam di Teluk Lampung 2:20–3:20 | Teluk Lampung, Minggu malam (Loudon) | rapat | dibuka "Kembali ke Loudon." |
| 4 | Empat ledakan 3:20–5:40 | Teluk Lampung, Senin pagi (Loudon 05.30–07.30) → Krakatau 10.02 → peta dunia (Perth, Rodrigues, Norham Castle, Batavia, gelombang udara) → dapur (botol soda) → Krakatau 10.41 | rapat | Charles Bal 11.15 **dibuang** (pemeran sedikit, tidak ada kapal ketiga lagi); semua "suara di dunia" di satu set peta, tidak lompat-lompat |
| 5 | Laut datang 5:40–7:50 | peta gelombang → Teluk Lampung 10.00 (Loudon: gelap, gelombang, lumpur, petir) → Telukbetung, darat (Berouw) → Ketimbang → Anyer, seminggu kemudian (Morris) | rapat | Ketimbang **sebelum** Anyer: hari yang sama dulu, lompatan "seminggu kemudian" jadi penutup babak; "Lalu hujan turun" → "Sesudah itu, hujan turun" |
| 6 | Yang hilang 7:50–8:10 | pantai Banten & Lampung, malam | lega | — |
| 7 | Sesudahnya 8:10–9:20 | Selat Sunda gelap → pagi batu apung → langit merah (New York) → **Loudon, catatan kapal** | lega | Loudon **dipindah ke akhir babak**: babak ditutup jawaban pertanyaan besar, bukan New York; lalu `[Hening dua detik.]` |
| 8 | Penutup 9:20–10:10 | jembatan "Butuh puluhan tahun sebelum…" → Selat hari ini → 2018 → 2026 (bandara) → jam saku | lega | lompatan ke masa kini lewat penutup babak + hening + jembatan rentang waktu (bukan potongan langsung) |

±23–25 pindah dalam ±10 mnt (≤2,5/mnt), tanpa A→B→A < 30 dtk. Transisi: larut 0,8 dtk (tempat lain, hari sama), gelap 1,2 dtk
(Minggu → Senin, 10.02, seminggu kemudian, masa kini ±1,5 dtk), putih hanya kilat 10.02.

## Perkiraan
±1.180 kata (v1 1.162: −30 Charles Bal 11.15, +±50 kalimat jembatan) · ±10 mnt · ±118 kata/mnt (rapat ±125 di babak 3–5, lega ±100 di 6–8).

## Sesudah disetujui
1. Tulis `script.id.md` v5 (v4 disimpan sebagai `script.v4.md`), `--cek` → tunjukkan perbandingan baris yang berubah.
2. TTS ulang (±8 rb karakter kuota, sisa ±92 rb) → `cek_tempo`.
3. Jam saku: beberapa varian still di Colab → pemilik pilih.
4. Storyboard + transisi → render 3D di Colab (±25–30 CU) → sambung, rakit (J-cut), kenyaringan, QA.
