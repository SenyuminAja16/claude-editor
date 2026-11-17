# Format: Shorts — sebab-akibat, 9:16, 45–75 detik

Format: 9:16
Durasi 45–80 dtk. Patokan ±1 menit 15 detik, lebih sedikit boleh (pemilik 2026-11-14, batas lunak). Maks ±190 kata.
Urutan beat: hook → kejadian → aturan → bekal

## Konsep (pemilik 2026-11-12)
Satu kejadian besar → satu aturan/kebiasaan yang kamu alami hari ini. Dibuka dengan hook **"Tahukah kamu, …"** atau **"Kenapa …?"**
(pola bergantian antar-Short). Contoh: "Tahukah kamu, botol 100 ml di tasmu itu lahir dari rencana bom yang gagal tahun 2006?"
Short adalah jalur sendiri, **tidak berhubungan dengan video panjang** (pemilik 2026-11-12): topik, riset, dan naskahnya berdiri sendiri.
Folder video Short dibuat dengan seri `shorts` (`new_video.py gara-gara shorts <slug>` → folder `S00N-<slug>`).

## Isi
- Hook (≤ 2 kalimat) → kejadian dalam 2–3 kalimat → aturan yang lahir dalam 1–2 kalimat → bekal satu kalimat.
- Mekanisme "apa yang salah" hanya bila muat dalam satu gambar.
- Visual: satu benda akrab besar di layar → satu gambar kejadian → satu kartu aturan.
- Topik dari "Antrean Shorts" di `bank-topik.md` (gerbang 0: R dan/atau O; F bonus).

## Aturan naskah dari riset (2026-11-13)
Sumber: `reports/Naskah sejarah dan Shorts sebab akibat.md` → daftar periksa B (18 butir). Ringkasnya:
- **Hook utama:** "Kenapa [aturan/kebiasaan] padahal [anggapan penonton]?", ≤12 kata. "Tahukah kamu" boleh bila klaim anehnya selesai di kalimat yang sama.
- **Jawaban inti ("gara-gara …") ≤10 dtk.** Tidak ada Short Indonesia ≥500 rb views yang menahan jawaban sampai akhir.
- **Kejadian:** tahun, tempat, pihak nyata. Satu rantai sebab-akibat, satu pembalik ("Tapi masalah sebenarnya…").
- **≤3 angka** di luar tahun. Teks layar sejak frame pertama, kata kunci saja.
- **30 % akhir:** kalimat jejak "Setiap kali kamu…", lalu satu insight yang menggemakan hook. Tanpa sapaan, tanpa "part 2", tanpa CTA sebelum jawaban.
- **Penutup harus langsung dimengerti (pemilik 2026-11-13, Short 001 v5):** penutup "mesinnya belum bisa melihat" dinilai membingungkan.
  Penutup menjawab hook secara langsung dengan bahasa sehari-hari ("Jadi airmu tidak pernah berbahaya. Mesinnya saja yang tidak bisa
  membedakan."), tanpa kiasan yang harus ditebak. Rantai sebab ditulis lengkap, tanpa lompatan. Istilah teknis selalu diberi pembanding
  akrab ("pemindai 3D, mirip CT scan di rumah sakit").
- **Antar-beat pakai sebab/belokan:** masalahnya / karena itu / makanya / buktinya / jadi, bukan "lalu/kemudian" (`gaya-tutur.md` "Teknik cerita" butir 3).
- **Cek otomatis:** `python3 -I tools/narasi.py <folder-video> --cek` memeriksa hook (≤12 kata, pola), "gara-gara" ≤10 dtk, ≤3 angka di luar
  tahun, 110–190 kata, beat "Lalu/Kemudian", sapaan/CTA, dan tempo Short. Alur menulis: skill `/naskah-short`.
- **Gaya kalimat (2026-11-13):** tulis untuk telinga menurut `gaya-tutur.md`; hook tetap satu kalimat "Kenapa…padahal…?".
- **Suara:** Finn, Eleven v4, satu baris `Nada TTS:` di kepala naskah; bangkitkan dengan `python3 -I tools/narasi.py <folder-video>` (`--cek` dulu). Jeda antar-beat 0,4 dtk (`suara.json` → `short`).
- **Durasi (pemilik 2026-11-14, Short 002):** boleh lebih dari 1 menit supaya penjelasannya jelas, **sekitar 1 menit 15 detik, lebih sedikit boleh asal bagus** (batas lunak: narasi ≤78 dtk, video ≤80 dtk, 110–190 kata; pemilik: "jangan terlalu ketat soal durasi").
  Yang dijaga: **tempo tetap stabil seperti Short 001** (±145 kata/mnt) dan **disesuaikan dengan suasana**: sesudah momen berat (angka korban, ledakan)
  boleh hening singkat lewat catatan `[hening satu detik]` di kolom visual beat itu (dibaca `narasi.py`). Jangan memadatkan kalimat demi mengejar 55 dtk.
- **Tempo Short ≠ video panjang (2026-11-14).** Short memang rapat (Short 001 v4 = 145 kata/mnt, 164 saat bicara). Patokan video panjang
  (112–122 kata/mnt, jeda ≥12 dtk/mnt, profil `Tempo:`, ≤2,5 pindah/mnt, shot pembuka 3–4 dtk, transisi larut/gelap) **tidak berlaku**.
  Patokan Short di `suara.json` → `short.patokan` (125–165 kata/mnt, narasi 40–78 dtk, video ≤80 dtk (lunak), 110–190 kata, jeda di tengah ≤1,2 dtk kecuali hening sengaja; titik awal, evaluasi
  setelah 6–10 Short). `narasi.py --cek` dan `cek_tempo.py` otomatis memakai patokan ini untuk Short. Jangan melonggarkan jeda sebelum
  pemilik mendengar bahwa Short terasa terburu-buru.
- **Pindah tempat/waktu di Short:** setiap ganti tempat atau waktu harus terbaca dalam satu detik, lewat narasi yang menyebut tempatnya
  ("…di London", "Bandara Dublin…") **atau** label tag tanggal · lokasi di shot pertamanya. Tanpa kalimat jembatan panjang; potong keras tetap.
  Jangan kembali ke tempat yang sama dalam <5 dtk (A→B→A) kecuali sisipan peta/globe atau perbandingan yang disengaja (Short 001: globe 2 dtk di antara dua shot bandara = boleh).
- **Suara Short:** tanpa musik, tanpa ducking (efek terasa penuh). J-cut di setiap potongan ganti tempat: suasana tempat baru masuk 0,3 dtk
  sebelum gambarnya (`tools/j_cut.py`, contoh `videos/S001-cairan-100-ml/composition/rakit.py`). Sesudah render `python3 tools/kenyaringan.py`
  (−14 LUFS), lalu `qa_render.py`.
- **Thumbnail Short (pemilik 2026-11-15: "untuk short thumbnailnya buat seperti 001 saja sudah oke"):** satu ilustrasi Codex tanpa teks, pola Short 001, tanpa perlu memilih varian. Isinya close-up tokoh pengunjung yang heran, tangan bersarung petugas memegang benda inti, latar tempat yang buram, dan bagian atas kosong untuk teks. Bingkai dipotong supaya kepala tidak tertutup teks. Teks ditempel dengan `python3 tools/thumb_gg.py --latar ART.png --atas --besar "CUMA …?" --kecil "kok …?" --ukuran 1080x1920` (kapital kuning + pertanyaan putih). Contoh: `videos/S001-cairan-100-ml/final/gara-gara/thumbnail.jpg`, `videos/S002-satpam-mal/final/gara-gara/thumbnail.jpg` (prompt di `codex-thumb/prompt.md`). Di feed Shorts, YouTube tetap memakai frame video sebagai sampul; thumbnail ini tampil di halaman channel, pencarian, dan saran.
- **Hook menyebut tempat bendanya (pemilik 2026-11-17, Short 005):** "Kenapa ada rambu jalur evakuasi tsunami…" dinilai belum jelas ("masa di kota") → "Kenapa di pantai ada rambu…". Benda di hook harus langsung terbayang di mana penonton menemuinya.
- **Durasi bukan masalah (pemilik 2026-11-17, Short 005):** "soal durasi jangan terlalu dipermasalahin, utamakan kualitas naskah dan penjelasan". Naskah boleh lebih panjang dari ±1:15 bila penjelasannya jadi lebih jelas dan enak didengar; patokan di `suara.json` dilonggarkan (narasi ≤110 dtk, ≤260 kata). Tempo tetap stabil.
- **Uji sebelum render:** klaim hook tidak ditarik kembali; topik lolos gerbang F/R.
- **Ukur (72 jam):** stayed to watch ≥70 %, APV ≥70 %. Setelah 6–10 Short, uji A/B "Kenapa…padahal" vs "Tahukah kamu".
