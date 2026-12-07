# Storyboard L002 — Hiroshima: Jalan Panjang Menuju Bom Atom (naskah v6)

Sumber data: `storyboard_data.py` → `shots-rencana.json` + `storyboard-shot.md` (tabel lengkap 225 shot; kolom **narasi diisi otomatis dari
timing TTS**, jadi setiap gambar bisa dicek terhadap kalimat yang sedang dibacakan). Durasi 1.243 dtk (20:43), 30 fps.

## Aturan yang dipegang
- **Adegan = isi naskah.** Shot menunjukkan kejadian yang sedang diceritakan, tidak pakai pengganti seperti orang menonton TV atau menatap koran.
  Perumpamaan di naskah (motor & bensin, tukang pos mencari alamat, gula 1 kg, Monas) dibuat sebagai gambar perumpamaan itu sendiri.
- **Latar kaya:** tiap set punya 3 lapis (LD depan buram, tengah, belakang), properti zaman 1930–45, dan cahaya bersumber
  (lampu meja, senter, api, matahari). Malam tanpa langit neon. Tidak ada bintik debu putih.
  Tempat harus langsung terbaca, jadi setiap pindah diberi label tanggal & lokasi.
- **Sensitif:** awak bom ditampilkan sebagai siluet tanpa wajah, tanpa gaya heroik. Bentuk bom hanya umum, tanpa detail teknis.
  Korban tidak diperlihatkan, atau tertutup kain (RS malam). Tidak ada luka bakar.
  Ledakan ditampilkan dari jauh atau sebagai cahaya yang masuk lewat jendela. Kaisar hanya siluet.
- **Transisi:** larut 0,6–0,8 untuk tempat lain di hari yang sama; gelap 1,0–1,5 untuk lompatan waktu atau akhir babak.
  Putih 0,1 hanya untuk kilatan (Trinity, koridor RS, kantor Nagasaki). Suasana tempat baru masuk lebih dulu (J-cut). Tanpa musik, tanpa ducking.

## Hasil cek (`cek_tempo.py`)
- 225 shot, rata-rata 5,5 dtk. Setiap menit memenuhi batas tempo bagiannya (rapat ≥3,5 · sedang ≥4,5 · lega ≥5,5).
- 51 ganti tempat, 2,5/mnt (batas 2,5), semuanya bertransisi. Tidak ada bolak-balik A→B→A dalam 30 dtk.
- **33 set, 104 varian sudut/waktu.** Set terbesar Hiroshima 13,7 % dari durasi, dalam 13 varian: udara, jalan pagi, pelajar, ledakan, siang terbakar,
  hujan hitam, sungai lentera, hari ini, dan lainnya. Paling banyak 7 shot berturut-turut di varian yang sama, semuanya dengan sudut kamera berbeda.
- Sisa peringatan hanya soal **jeda audio** di menit 1, 3, 5 (10–12 dtk/mnt, batas 12) dan menit 20 (12,7, batas 15).
  Ini bisa dilonggarkan dari audio mentah tanpa kuota bila terasa terburu-buru.

## Latar → detik (%)
| Set | Isi | Detik (%) |
|---|---|---|
| HIRO | Hiroshima: udara utuh, jalan pagi + sirene, pelajar merobohkan rumah, ledakan dari bukit, siang terbakar, hujan hitam, sungai lentera, Kubah hari ini, langit penutup (+ gang berkabut perumpamaan) | 170 (13,7 %) |
| B29D | Dalam B-29: ruang bom (senter), meja navigator, kokpit, radio, hidung bidik, ekor Caron | 108 (8,7 %) |
| RS | RS Palang Merah: luar pagi, koridor, koridor sesudah kilatan, lab, malam penuh orang (tertutup kain), belakang RS subuh | 81 (6,5 %) |
| ISTANA | Kantor Kementerian Tokyo, bunker rapat, ruang rekaman, lorong kudeta, tembok istana fajar | 69 (5,5 %) |
| NAGA | Galangan & dermaga Jepang 1930-an, kantor galangan Nagasaki (kilatan), teluk, beranda Yamaguchi tua | 65 (5,3 %) |
| KOMITE | Ruang rapat sasaran Washington, ruang sandi, meja perintah | 56 (4,5 %) |
| INDY | USS Indianapolis: siang, geladak muatan, lepas Tinian, torpedo malam, awak terapung + hiu, laut kosong | 51 (4,1 %) |
| TINIAN | Landasan malam, briefing, Enola Gay disorot lampu, lepas landas | 50 (4,0 %) |
| B29L | B-29 dari luar: laut malam, lautan awan, bidikan jembatan T, pintu bom, awan jamur dari jauh, awan Kokura | 48 (3,8 %) |
| POTS · TRIN · OVAL | Potsdam (konferensi, lorong, deklarasi) · gurun Trinity (menara, bunker, kilat, awan) · ruang presiden 1939/41/45 | 45 · 45 · 40 |
| PETA · LAB39 · LA · RADIO45 | Meja peta perang · ruang ilmuwan 1939 (Einstein) · Los Alamos, pabrik, beranda Oppenheimer · Jepang 15 Agustus di depan radio | 36 · 34 · 32 · 31 |
| 17 set kecil (≤26 dtk) | Pearl Harbor, Manchuria (1931 & tank Soviet 1945, sudut sama), Okinawa, Kongres, Tokyo terbakar, romusha, rumah AS 1945, pantai Jawa & Kalijati, Midway, USS Missouri, Kokura, Pegangsaan Timur, pelabuhan AS, motor & pom bensin, Jembatan Marco Polo, ruang pers Tokyo, klinik Mukaihara | 0,4–2,1 % masing-masing |

## Tokoh
| Tokoh | Tampilan | Muncul |
|---|---|---|
| Dr. Terufumi Sasaki | dokter muda berjas putih, kacamata; malam itu kacamata pinjaman kebesaran | 14k–16g, 18i–18l, 24f (tua) |
| Tsutomu Yamaguchi | insinyur, perban di wajah & lengan; tua di 24g | 20g–20k, 24g–24h |
| Awak Enola Gay (Tibbets, Ferebee, Caron, Lewis, navigator) | **siluet tanpa wajah**, seragam terbang | 1a–1h, 13e–17i |
| Roosevelt · Truman · Stimson | kartun generik: jas; Roosevelt kacamata, Truman kacamata bulat, Stimson tua | 3e, 4g–4j, 7h · 8h–8i, 10l · 8i, 9e–9f |
| Einstein · Oppenheimer | rambut putih kusut, sweter · kurus, topi bulat (siluet saat Trinity) | 7f · 8f, 10h |
| PM Suzuki · Kaisar Hirohito | tua berkumis putih · **siluet jauh** | 12d, 21c · 21d |
| Figuran | tentara 1931–45 (Jepang, AS, Soviet sebagai tank), pelaut, pelajar Hiroshima, warga, romusha (dari jauh, tanpa wajah dekat), keluarga AS, warga Jakarta 1945 | — |

## Beban produksi (perlu diputuskan)
Tayang Jumat 27 Nov, sisa 4 hari kerja. 33 set adalah set terbanyak sejauh ini (Krakatau 12). Usul supaya tetap terkejar:
1. **Kit interior bersama:** OVAL, KOMITE, POTS, LAB39, KONGRES, ISTANA, dan PERS memakai satu kit dinding/meja/lampu 1940-an.
   Bedanya hanya di properti dan cahaya, jadi 7 set terasa seperti 2–3 pekerjaan.
2. **Kit B-29** dipakai untuk B29D, B29L, TINIAN, dan pesawat Kokura. **Kit kota Jepang** dipakai untuk HIRO, TOKYO, KOKURA, RADIO45, dan desa Okinawa.
   **Kit laut** dipakai untuk INDY, PEARL, MIDWAY, MISSOURI, dan OKI.
3. Render dikerjakan per babak (4 babak) di Colab. Babak 1 (menit 0–5) bisa direview duluan sambil babak berikutnya dirender.
