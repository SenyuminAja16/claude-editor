# Gaya tutur narasi (2026-11-13)

Berlaku untuk video panjang dan Short. **Struktur** tetap mengikuti aturan riset di `series/panjang.md` dan `series/shorts.md`
(pembuka bertanggal, tokoh poros, re-hook, jawaban ≤10 dtk, dst.). File ini mengatur **cara menulis kalimatnya**.

Dasar: uji Finn di `gaya-visual.md`. Naskah gaya laporan terdengar "AI slop" walau suaranya sama dengan Feedz.
Naskah gaya tutur + Eleven v4 paling dekat ke Feedz (jeda ±25/menit, akhir kalimat turun 2–3 semiton).

## Prinsip: tulis untuk telinga
Bacakan keras-keras. Kalau terdengar seperti berita, laporan, atau Wikipedia, tulis ulang.

1. **Panjang kalimat berselang-seling.** Kebanyakan 4–12 kata, sesekali potongan 1–3 kata ("Lumpur.", "Sekali. Lalu lagi."), jarang lebih dari 15 kata.
   Jangan tiga kalimat berbentuk sama berturut-turut.
2. **Satu kalimat, satu gagasan.** Fakta kedua masuk kalimat berikutnya.
   Keterangan waktu ("sebelum…", "saat…") harus menempel ke kejadian yang diterangkannya; jangan disisipi kejadian lain di antaranya (pemilik 2026-11-19, Short 007: "pemadam datang karena alarm…, sebelum operatornya menjawab" ambigu → "Teleponnya belum juga dijawab, saat mobil pemadam akhirnya datang.").
3. **Kata sambung lisan di awal kalimat**: Dan, Tapi, Padahal, Jadi, Sampai, Bedanya. Kira-kira sepertiga kalimat (Feedz 27 %).
   "Lalu" boleh, tapi jangan jadi penghubung antar-beat (aturan riset: transisi beat pakai sebab).
   Hindari "Selanjutnya", "Kemudian", "Adapun".
4. **Lewat mata orang yang ada di sana.** Siapa melihat, mendengar, mencatat, melakukan apa. Hanya yang bersumber: tidak mengarang perasaan, pikiran, atau ucapan tokoh nyata.
5. **Situasi → kejanggalan → kejadian.** Bagian terpenting di ujung kalimat ("Yang mereka dengar… adalah sebuah gunung").
6. **Angka**: paling banyak satu per kalimat, ditulis seperti diucapkan ("dua puluh tujuh kilometer").
   Ukuran asing diubah ke ukuran yang terbayang: setengah kaki → hampir sejengkal, 30 mil → hampir lima puluh kilometer. Atau beri pembanding.
7. **Bahasa ngobrol, bukan bahasa koran.** Hindari "mengakibatkan", "sebanyak", "merupakan", "tersebut", "yakni", "tercatat sebanyak".
   Pakai "kena", "balik", "sampai", "jadi". Kutipan dari dokumen tetap kata per kata.
8. **Tanda baca = arahan suara.**
   - Titik = jeda. Koma = napas pendek.
   - Titik-tiga (…) hanya sebelum belokan, paling banyak satu per paragraf.
   - Baris kosong (paragraf baru) = jeda lebih panjang atau ganti suasana.
   - Hindari titik dua, tanda kurung, dan garis miring di narasi. Kutipan dibuka dengan "Katanya," atau "Isinya,".
9. **Pertanyaan ke penonton** boleh sesekali ("Kenapa bisa sekeras itu?"), langsung dijawab.

## Tempo & jembatan — video panjang (pemilik 2026-11-13, Krakatau v1)
**Angka di bagian ini = titik awal dari satu video**, disimpan di `suara.json` → `patokan_panjang` (bukan di kode). Evaluasi ulang setelah 3 video panjang
bersama data retensi, dan ukur ulang `wpm_efektif` bila narator/model/speed berganti. Prinsipnya (jeda yang bekerja, kelompok per tempat, jembatan) tetap.
Keluhan v1: narator terlalu cepat sehingga cerita kurang dalam, terlalu sering pindah waktu/tempat ("loh dah ganti waktu lagi"),
pindah kapal tanpa kalimat penanda (bingung "ini kapal yang sama?"), dan lompatan New York → masa kini terasa dipotong.
Yang dinilai pas: menit 7 v1, yaitu 118 kata/mnt keseluruhan, ±18 dtk jeda per menit, dan shot ±6 dtk. Menit 1–4 v1 (136–145 kata/mnt, 7–9 dtk jeda) terlalu cepat.
Riset: narasi dokumenter 120–145 kata/mnt dengan jeda yang bekerja; pindah tempat/waktu ditandai shot pembuka + kalimat penanda + transisi lembut.
1. **Tempo:** 112–122 kata/mnt keseluruhan, tiap menit ≥12 dtk jeda dan ≤135 kata/mnt. Kecepatan suara tetap (speed 1.1); tempo diatur lewat
   jeda di `suara.json` (kalimat 0,6 · paragraf 1,0 · adegan 1,3 · pindah 2,0 · bagian 2,0 dtk). 10 mnt ≈ 1.150–1.200 kata. Jangan menambal tempo dengan kata pengisi.
2. **Kelompokkan per tempat.** Ceritakan satu tempat sampai satu momen tuntas sebelum pindah. Batas ±2,5 pindah tempat/waktu per menit,
   dan jangan bolak-balik A→B→A dalam 30 dtk. Kejadian serentak di dua tempat: selesaikan dulu A sampai momen penting, lalu "Sementara itu, di B…".
3. **Setiap pindah tempat/waktu ditulis sebagai catatan `[Pindah: Tempat, waktu. …visual…]`** di naskah, dan **kalimat pertama sesudahnya
   adalah kalimat jembatan** yang menyebut tempat/waktu/tokoh baru:
   - ganti tempat, waktu sama: "Sementara itu, empat puluh kilometer dari situ, kapal lain sedang…" / "Di Batavia, sore itu…"
   - kembali ke tokoh lama: "Kembali ke Loudon." / "Di geladak Loudon, Lindemann masih…"
   - ganti kapal/tokoh sejenis: sebut namanya + pembeda ("Kapal yang lain, Charles Bal, berlayar lebih dekat ke gunung.")
   - lompat waktu: "Tiga jam kemudian…" / "Pagi berikutnya…"
   - lompatan besar ke masa kini = **penutup babak**: kalimat penutup yang memberi napas ("Dan untuk pertama kalinya, dunia mendengar satu suara yang sama."),
     catatan `[Hening dua detik.]`, lalu jembatan yang menyebut rentang waktunya ("Butuh empat puluh tahun sebelum gunung itu muncul lagi.").
4. **Napas sesudah momen besar:** sesudah puncak/angka/kalimat berat, beri satu kalimat pendek atau catatan hening sebelum fakta berikutnya.
5. **Tempo berganti per bagian** (riset: ketegangan dibangun lalu dilepas; menit 5 v1 "seru", menit 7 "pas"): baris `Tempo: rapat | sedang | lega`
   di bawah `Nada TTS:` mengalikan jeda bagian itu (`suara.json` → `tempo_profil` 0,85 / 1 / 1,3). Rapat = bagian tegang menuju puncak (±122–128 kata/mnt),
   lega = sesudah puncak, angka korban, penutup (±95–110). Tanpa tanda = sedang. Video panjang biasanya punya ≥2 macam tempo (`--cek` mengingatkan).
6. Cek: `python3 -I tools/narasi.py <folder-video> --cek` menghitung perkiraan tempo (keseluruhan dan per bagian), jumlah pindah, bolak-balik,
   pindah tanpa jembatan, dan adegan yang dibuka "Lalu/Kemudian".

## Teknik cerita (riset 2026-11-13, sesudah ulasan Krakatau v1)
Sumber: Adam Hochschild "Scenes, Suspense and Character" (Nieman Reports); Erik Larson tentang menahan informasi & bayangan akan datang;
Jay Acunzo "Open Loops"; Trey Parker & Matt Stone "but/therefore" (kuliah NYU); panduan ritme penyuntingan (ketegangan → pelepasan).
Semua tetap tunduk pada `riset-fakta.md`: tidak ada adegan, ucapan, atau perasaan karangan. Yang dramatis harus datang dari detail bersumber.
Butir 1–3, 6–8 berlaku untuk semua cerita. Butir 4–5 adalah **pilihan**: cocok untuk peristiwa yang akhirnya sudah diketahui penonton
(bencana, kecelakaan, perang); untuk penemuan, kebijakan, atau proses panjang, pakai hanya bila ada detail bersumber yang pas — jangan dipaksakan.
1. **Adegan vs ringkasan.** Bergantian seperti kamera: *pan* (ringkasan pendek: konteks, jembatan, waktu berlalu) lalu *close-up* (adegan: satu tempat,
   satu momen, detail indra yang bersumber — bunyi, cahaya, apa yang dicatat di buku kapal). Momen penting selalu jadi adegan, jangan diringkas.
2. **Pertanyaan besar + pertanyaan per babak (open loop).** Satu pertanyaan besar dibuka di pembuka dan baru tuntas di puncak. Tiap babak membuka
   pertanyaan kecil di awal dan menjawabnya di akhir, lalu membuka yang berikut sebelum penonton sempat pergi. Jawaban harus setara janjinya
   (logika & intensitas). Jangan menjanjikan yang tidak dibayar (merusak kepercayaan).
3. **Tapi / karena itu, bukan "lalu".** Antar-beat dihubungkan sebab atau belokan. Uji: bila di antara dua beat kata yang cocok hanya "lalu", beat itu lemah.
   `--cek` memperingatkan adegan yang dibuka "Lalu/Kemudian".
4. *(pilihan)* **Penonton tahu lebih banyak (dramatic irony).** Penonton tahu gunung akan meledak; tokoh tidak. Manfaatkan: detail biasa (jadwal kapal, pesta, catatan
   cuaca) jadi menegangkan bila waktunya diketahui ("Saat itu pukul 5 sore. Tujuh belas jam lagi."). Hanya dengan jam/tanggal yang bersumber.
5. *(pilihan)* **Jam yang berdetak.** Satu-dua hitung mundur yang terus kembali (jam saku, jadwal kapal, jarak ombak). Hochschild: "tiga atau empat jam berdetak di latar".
6. **Akhiri adegan di titik bayangan.** Pindah tempat tepat sesudah kalimat yang menggantung ("…dan lautnya mulai surut.") lalu "Sementara itu, di…",
   bukan sesudah adegan selesai rapi. Pindah = penonton menunggu kembali.
7. **Pemeran sedikit.** Satu tokoh utama atau dua yang terkait (mis. dua kapten di dua kapal). Tokoh kecil boleh hidup sebentar lalu pergi.
   Setiap tokoh kembali dengan nama + pembeda ("Lindemann, di anjungan Loudon").
8. **Ketegangan lalu pelepasan.** Bangun dengan kalimat & shot yang makin pendek (`Tempo: rapat`), lepaskan dengan napas panjang, shot lebar, hening
   (`Tempo: lega`). Jangan rapat terus (melelahkan) atau lega terus (datar).
   Sesudah TTS, `narasi.py` otomatis menjalankan `tools/cek_tempo.py` (kata/mnt dan jeda per menit dari audio sebenarnya).

## Gaya ngobrol (pemilik 2026-11-23, riset `riset-gaya/2026-11-23-video-viral-storytelling.md`)
Dipakai untuk video panjang (Short boleh ikut). Narator **bercerita ke teman**, bukan membacakan buku sejarah:
- Sapa penonton sesekali: "kalian", "bayangin", "kebayang nggak" — ±1 per 30–45 detik, jangan tiap kalimat.
- Ucapkan pertanyaan yang pasti muncul di kepala penonton, lalu jawab: "Kenapa Jepang nekat? Nah, ternyata…".
- Tiap babak ditutup loop terbuka ("dan di sinilah semuanya mulai berubah…").
- Jangkar akrab untuk orang awam: film/budaya pop yang benar-benar terkait (*Oppenheimer*), benda & ukuran sehari-hari, Indonesia.
- Latar belakang diringkas cepat dan berirama; tanggal/angka hanya bila penting untuk cerita. Detail indra hanya di adegan puncak.
- Tetap: semua fakta bersumber, tanpa ucapan/pikiran karangan, tanpa humor pada korban, tanpa ajakan like/subscribe panjang.

## Untuk TTS (Finn, Eleven v4)
- Model `eleven_v4`, stability 0,5 (Natural), similarity 0,75, speed 1,1 (±160 kata/mnt saat bicara). Tempo keseluruhan diatur lewat jeda (lihat "Tempo & jembatan").
- Bangkitkan dengan `python3 -I tools/narasi.py <folder-video>` (`--cek` dulu untuk melihat pembagian adegan tanpa memakai kuota).
  Tiap bagian dibangkitkan utuh supaya intonasi menyambung, lalu dipotong di batas adegan dan diberi hening.
- **Jeda** (permintaan pemilik 2026-11-13): v4 tidak memanjangkan jeda di baris kosong, jadi jeda diatur alat itu dari `suara.json` → `jeda_dtk`:
  kalimat (minimal, di dalam adegan) 0,6 · paragraf 1,0 · adegan (ada catatan visual baru) 1,3 · pindah (`[Pindah: …]`) 2,0 · bagian 2,0 dtk
  (v1 Krakatau: 0,8/1,0/1,6 tanpa jeda kalimat = 128 kata/mnt, terlalu cepat). Catatan "[Hening tiga detik.]" atau "[… dua detik, tanpa suara.]" = hening sepanjang itu.
  Jeda hanya disisipkan di celah hening alami (tidak mengiris kata), cap waktu kata ikut bergeser.
  Hasilnya `audio/narasi/narasi.wav` + `timing.json` (waktu tiap adegan dan kata), dipakai untuk memotong kamera dan teks layar.
- **Short** (tabel beat dengan kolom Narasi): alat yang sama membaca kolom Narasi saja, satu baris tabel = satu adegan. Jeda lebih rapat dari `suara.json` → `short`:
  0,4 dtk antar-beat (Short tidak boleh kendor). Satu baris `Nada TTS:` di kepala naskah (mis. `[calm, curious storytelling]`). Target 110–150 kata, 40–55 dtk.
- **Nada per bagian** ditulis di baris `Nada TTS:` di bawah judul bagian, berupa satu tag v4 bahasa Inggris, misalnya `[calm, measured storytelling]`, `[building tension]`, `[quiet, somber]`. Tag tidak dipakai per kalimat.
  Catatan visual tetap di [kurung] tersendiri dan tidak dikirim ke TTS.
- **Nama asing** ditulis seperti diucapkan di teks TTS (tabel "## Ucapan TTS" di tiap naskah + `ucapan` di `suara.json` untuk nama yang sering muncul; dibaca `tools/narasi.py`). Dengarkan dan perbaiki setelah uji.
- Cek setelah TTS: laporan `cek_tempo.py` tanpa peringatan, akhir kalimat tidak jatuh sama dalamnya berturut-turut, tidak ada tag yang ikut terucap.
