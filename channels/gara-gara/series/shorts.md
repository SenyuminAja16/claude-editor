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
- **Tes A dihentikan pemilik 2026-11-24** (hook peristiwa S008–S010 tidak menaikkan views; S007 hook lama 6,8 rb views): mulai S011 kembali ke "Kenapa…padahal…?" + tambahan Tes B. Catatan lama: **Uji hook 21–30 Nov 2026 (`../uji-hook.md`):** S008–S010 memakai hook **"peristiwa dulu"** (beat 1 = momen kejadian sebagai pernyataan
  ≤12 kata, visual dramatis bergerak di detik 0, "Gara-gara itu…" ≤6 dtk); S012–S015 menambah pemicu komentar/share. Pola di bawah = patokan lama.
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
- **Variasi latar & sudut (pemilik 2026-11-18, S006: "latar belakangnya sedikit dan kurang bervariasi… makin panjang videonya… agar tidak monoton"):**
  S006 (111 dtk) hanya 4 set, dan meja diorama gelap memakan 60 dtk (54%). Patokan mulai Short 007:
  - **Latar berbeda ≥1 per ±15 dtk** (Short 110 dtk → ≥7 latar yang terlihat beda: ruang/waktu/cahaya/warna dominan berbeda). Satu set boleh
    punya beberapa sudut ruangan yang tampak beda (dapur ≠ ruang tamu), tapi meja/diorama yang sama dengan latar gelap dihitung satu latar.
  - **Satu latar ≤25% durasi** dan ≤3 shot berturut-turut. Diorama/meja penjelas dipakai seperlunya; konsep abstrak (angka, aturan, penyebaran)
    sebisanya diperagakan di tempat nyata yang beragam (HP orang di angkot, warung, sekolah, dapur, kantor) daripada terus di meja yang sama.
  - **Dalam satu latar, tiap shot ganti sudut dengan jelas:** ukuran (lebar/sedang/dekat), ketinggian (atas/sejajar/rendah), arah (depan/samping/
    belakang/POV) — minimal dua dari tiga berubah dari shot sebelumnya. Kamera bergerak di dalam shot panjang (>4 dtk).
  - Storyboard memuat tabel **latar → detik total (%) → shot** dan daftar sudut per shot; diperiksa sebelum diserahkan ke pemilik.
- **Suara Short:** tanpa musik, tanpa ducking (efek terasa penuh). J-cut di setiap potongan ganti tempat: suasana tempat baru masuk 0,3 dtk
  sebelum gambarnya (`tools/j_cut.py`, contoh `videos/S001-cairan-100-ml/composition/rakit.py`). Sesudah render `python3 tools/kenyaringan.py`
  (−14 LUFS), lalu `qa_render.py`.
- **Storyboard menunjukkan kejadian yang dibacakan (pemilik 2026-11-22, sesudah S009):** shot 9/11 berupa keluarga menonton TV dinilai kurang terbayang. Setiap shot memperlihatkan aksi/benda yang disebut kalimatnya (mesin mati → mesin padam; pembajakan → kokpit/kabin saat itu); korban tewas boleh jasad tertutup kain/jerami (tanpa darah/luka/wajah). Warna lebih hidup: `grade(hidup=0.25–0.3)`. **Berlaku sampai video jadi:** set 3D membangun aksinya, dan uji gambar diam + `lembar_qa` mencocokkan tiap shot dengan kalimat narasinya. Rincian: `../gaya-visual.md` → "Adegan = isi naskah & warna lebih hidup".
- **Tanpa pil judul di atas layar (pemilik 2026-11-21, S009: "hapus semua pil"):** teks di layar cukup subtitle bawah + label tanggal · lokasi gantung + kartu penjelas/kutipan bila perlu. Jangan tambah frasa judul per bagian di atas layar — terbaca seperti subtitle kedua dan dobel dengan label tanggal.
- **Zona aman HP panjang (pemilik 2026-11-17, "agak zoom" di iPhone 14 Pro):** layar 19,5:9/20:9 lebih panjang dari 9:16, jadi YouTube memperbesar Short sampai penuh dan memotong kiri-kanan ±50–100 px (dari lebar 1080). Wajah, tangan, benda inti, label tanggal, dan semua tulisan harus berada **≥100 px dari sisi kiri/kanan**. Kamera potret di `tools/b3d/kit.py` otomatis 10% lebih lebar (`POTRET_LEBAR = 1.10`; S001–S005 dikunci 1.0 di umum.py/set-nya agar render ulang tetap cocok — **hapus baris kunci itu saat menyalin umum.py ke video baru**). **Lebar tapi tidak kosong (pemilik 2026-11-17: "jangan sampai terlihat kosongan"):** ruang ekstra di tepi harus terisi isi set yang wajar (rak, dinding, orang lewat, pohon, properti) — bangun set lebih luas dari bingkai, jangan biarkan ujung set, lantai/dinding habis, latar polos, atau ruang kosong tanpa isi terlihat; kalau tak bisa diisi, rapatkan kamera shot itu. Komposisi: tag tanggal/lapis `left` ≥110 px (S005 masih 64 px → kartu ±86 px, sedikit terpotong). Cek: garis putus jingga di `lembar_qa` (butir 7), `qa_render`, dan `qa_teks` ("terpotong di HP panjang").
- **Thumbnail Short (pemilik 2026-11-15: "untuk short thumbnailnya buat seperti 001 saja sudah oke"):** satu ilustrasi Codex tanpa teks, pola Short 001, tanpa perlu memilih varian. Isinya close-up tokoh pengunjung yang heran, tangan bersarung petugas memegang benda inti, latar tempat yang buram, dan bagian atas kosong untuk teks. Bingkai dipotong supaya kepala tidak tertutup teks. Teks ditempel dengan `python3 tools/thumb_gg.py --latar ART.png --atas --besar "CUMA …?" --kecil "kok …?" --ukuran 1080x1920` (kapital kuning + pertanyaan putih). Contoh: `videos/S001-cairan-100-ml/final/gara-gara/thumbnail.jpg`, `videos/S002-satpam-mal/final/gara-gara/thumbnail.jpg` (prompt di `codex-thumb/prompt.md`). Thumbnail dipasang **sesudah** YouTube selesai memproses video (`upload_yt.py` menunggu otomatis); kalau dipasang terlalu cepat, versi tegak 9:16 untuk feed Shorts tidak dibuat dan feed memakai frame video (S002–S005, diperbaiki 2026-11-17). `upload_yt.py thumbnail <video>` melaporkan versi tegak ADA/BELUM ADA. Teks thumbnail tegak ≥110 px dari sisi kiri/kanan (`thumb_gg.py` otomatis sejak 2026-11-17; teks panjang turun baris). Thumbnail S001–S005 dibiarkan apa adanya (pemilik: perbaikan untuk Short berikutnya saja).
- **Mekanisme teknis lewat satu hal yang bisa dibayangkan (pemilik 2026-11-19, Short 007):** "kabel bersentuhan bisa memutar angka satu sendiri" dua kali gagal dipahami ("ha maksudnya"); yang berhasil: jelaskan dulu cara kerjanya dengan satu benda/bunyi ("angka satu = satu bunyi klik di kabel"), lalu tunjukkan kejanggalannya ("kabel tersenggol angin juga bikin klik yang sama"), lalu akibatnya dalam bahasa sehari-hari ("angin saja bisa menelepon nomor darurat").
- **Korban disebut bersama keadaannya (pemilik 2026-11-19, Short 007: "tewas kenapa?"):** angka korban jangan berdiri sendiri; sebut keadaan yang bersumber ("terjebak di lantai atas… tewas sebelum sempat diselamatkan"), tanpa merinci cara tewas yang mengerikan.
- **Tes B/C (pemilik 2026-11-24, S011):** kalimat terakhir boleh ajakan "Tulis di kolom komentar." sesudah pertanyaan pengalaman penonton (`narasi.py --cek` mengizinkan CTA hanya di kalimat terakhir). Hook boleh dijangkarkan ke pengalaman penonton Indonesia lalu dibandingkan dengan tempat kejadian ("suporter kita berdiri, tapi suporter Inggris malah duduk semua").
- **Hook peristiwa menyebut nasib orangnya (pemilik 2026-11-20, Short 008):** "ratusan orang tak bisa membuka pintunya" dinilai kurang jelas → "ratusan orang terjebak karena pintunya tak bisa dibuka". Kalimat pertama mengatakan apa yang dialami orang (terjebak, terhimpit, tenggelam), lalu sebabnya.
- **Momen kejadian jangan muncul tiba-tiba (pemilik 2026-11-20, Short 008):** "Di tengah pertunjukan, api muncul." dinilai terlalu mendadak → bangun 2–4 kalimat: suasana saat itu (apa yang sedang berlangsung) → kejanggalan kecil yang bersumber (percikan lampu ke tirai) → usaha menghentikannya → kejadiannya membesar. Berlaku juga sesudah hook "peristiwa dulu": hook boleh langsung ke api, tapi beat kejadian menceritakan ulang dari tenang.
- **Pembanding di hook harus konkret (pemilik 2026-11-19, Short 007):** "…padahal nomor lain belasan?" dinilai membingungkan ("nomor lain" yang mana?) → "…padahal nomor HP-mu belasan angka?". Bagian "padahal" menyebut benda milik penonton secara utuh, jangan kata ganti/kata samar ("yang lain", "itu").
- **Hook menyebut tempat bendanya (pemilik 2026-11-17, Short 005):** "Kenapa ada rambu jalur evakuasi tsunami…" dinilai belum jelas ("masa di kota") → "Kenapa di pantai ada rambu…". Benda di hook harus langsung terbayang di mana penonton menemuinya.
- **Durasi bukan masalah (pemilik 2026-11-17, Short 005):** "soal durasi jangan terlalu dipermasalahin, utamakan kualitas naskah dan penjelasan". Naskah boleh lebih panjang dari ±1:15 bila penjelasannya jadi lebih jelas dan enak didengar; patokan di `suara.json` dilonggarkan (narasi ≤110 dtk, ≤260 kata). Tempo tetap stabil.
- **Uji sebelum render:** klaim hook tidak ditarik kembali; topik lolos gerbang F/R.
- **Ukur (72 jam):** stayed to watch ≥70 %, APV ≥70 %. Setelah 6–10 Short, uji A/B "Kenapa…padahal" vs "Tahukah kamu".
