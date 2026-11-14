# Format: Shorts — sebab-akibat, 9:16, 45–60 detik

Format: 9:16
Durasi 45–60 dtk. Batas keras 60 dtk. Maks 150 kata.
Urutan beat: hook → kejadian → aturan → bekal

## Konsep (pemilik 2026-11-12)
Satu kejadian besar → satu aturan/kebiasaan yang kamu alami hari ini. Dibuka dengan hook **"Tahukah kamu, …"** atau **"Kenapa …?"**
(pola bergantian antar-Short). Contoh: "Tahukah kamu, botol 100 ml di tasmu itu lahir dari rencana bom yang gagal tahun 2006?"
Short adalah jalur sendiri, **tidak berhubungan dengan video panjang** (pemilik 2026-11-12): topik, riset, dan naskahnya berdiri sendiri.
Folder video Short dibuat dengan seri `shorts` (`new_video.py gara-gara shorts <slug>`).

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
  tahun, 110–150 kata, beat "Lalu/Kemudian", sapaan/CTA, dan tempo Short. Alur menulis: skill `/naskah-short`.
- **Gaya kalimat (2026-11-13):** tulis untuk telinga menurut `gaya-tutur.md`; hook tetap satu kalimat "Kenapa…padahal…?".
- **Suara:** Finn, Eleven v4, satu baris `Nada TTS:` di kepala naskah; bangkitkan dengan `python3 -I tools/narasi.py <folder-video>` (`--cek` dulu). Jeda antar-beat 0,4 dtk (`suara.json` → `short`).
- **110–150 kata, 40–55 dtk.** 60 dtk batas atas, bukan target.
- **Tempo Short ≠ video panjang (2026-11-14).** Short memang rapat (Short 001 v4 = 145 kata/mnt, 164 saat bicara). Patokan video panjang
  (112–122 kata/mnt, jeda ≥12 dtk/mnt, profil `Tempo:`, ≤2,5 pindah/mnt, shot pembuka 3–4 dtk, transisi larut/gelap) **tidak berlaku**.
  Patokan Short di `suara.json` → `short.patokan` (125–165 kata/mnt, narasi 40–55 dtk, jeda di tengah ≤1,2 dtk; titik awal, evaluasi
  setelah 6–10 Short). `narasi.py --cek` dan `cek_tempo.py` otomatis memakai patokan ini untuk Short. Jangan melonggarkan jeda sebelum
  pemilik mendengar bahwa Short terasa terburu-buru.
- **Pindah tempat/waktu di Short:** setiap ganti tempat atau waktu harus terbaca dalam satu detik, lewat narasi yang menyebut tempatnya
  ("…di London", "Bandara Dublin…") **atau** label tag tanggal · lokasi di shot pertamanya. Tanpa kalimat jembatan panjang; potong keras tetap.
  Jangan kembali ke tempat yang sama dalam <5 dtk (A→B→A) kecuali sisipan peta/globe atau perbandingan yang disengaja (Short 001: globe 2 dtk di antara dua shot bandara = boleh).
- **Suara Short:** tanpa musik, tanpa ducking (efek terasa penuh). J-cut di setiap potongan ganti tempat: suasana tempat baru masuk 0,3 dtk
  sebelum gambarnya (`tools/j_cut.py`, contoh `videos/001-cairan-100-ml/composition/rakit.py`). Sesudah render `python3 tools/kenyaringan.py`
  (−14 LUFS), lalu `qa_render.py`.
- **Uji sebelum render:** klaim hook tidak ditarik kembali; topik lolos gerbang F/R.
- **Ukur (72 jam):** stayed to watch ≥70 %, APV ≥70 %. Setelah 6–10 Short, uji A/B "Kenapa…padahal" vs "Tahukah kamu".
