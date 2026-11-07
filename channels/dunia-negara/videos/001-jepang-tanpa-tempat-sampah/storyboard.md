# Storyboard — Cuma di Jepang: Jalanan Bersih Tanpa Tempat Sampah

Satu storyboard untuk ID + EN. Durasi mengikuti narasi yang lebih panjang (dihitung ulang setelah TTS + whisper).
Gaya: seri **Cuma di Negara Ini** (jurnal perjalanan hangat, kertas #F6EFE3, Caveat untuk anotasi, gerak memantul).
DNA (detik pertama): Plus Jakarta Sans, caption putih ber-stroke navy, pill kicker oranye, si Pelancong, stempel.
**Draf v1, 2026-11-07.** Durasi masih perkiraan.

| # | Durasi | Visual | Gerak/kamera | Teks layar (ID / EN) | SFX | Catatan |
|---|---|---|---|---|---|---|
| 1 | 0,0–3,5 | Jalan Tokyo doodle yang bersih (lampu, vending machine di kejauhan). Si Pelancong memegang botol kosong, menoleh kiri-kanan. Pill kicker "CUMA DI NEGARA INI" / "ONLY IN THIS COUNTRY". | Kamera dorong pelan 3%. Si Pelancong masuk frame dengan pantulan. | Bersih, tapi tanpa tempat sampah? / SPOTLESS. BUT NO BINS? | langkah kaki, "plop" teks | Hook bertumpuk: ucapan + teks + gerak |
| 2 | 3,5–7,5 | **Globe 3D** (tanpa garis batas) berputar → zoom ke Jepang. Callout kecil "Keluhan #1 turis asing" + catatan sumber "Badan Pariwisata Jepang, 2023". Stempel lingkaran ganda mendarat: "SELAYANG JEPANG · No. 001" / "PASSPORT STAMP · JAPAN · #001". | Globe ~3 dtk, `power3.out`; stempel turun + miring 6°. | Keluhan #1 turis asing / #1 TOURIST COMPLAINT | whoosh, **"thunk"** stempel | Hanya Jepang yang diwarnai #2A9D8F |
| 3 | 7,5–11,5 | Halaman kalender "1995" di jurnal, lalu peron kereta bawah tanah yang sepi (siluet, tanpa orang tumbang, tanpa gas). | Halaman kalender terbalik (page-flip). | 1995 | dengung peron pelan | **Simbolis saja**, sesuai `research.md` §Sensitivitas |
| 4 | 11,5–14,5 | Siluet tempat sampah di peron memudar satu per satu. | Fade bertahap 0,3 dtk per ikon. | — | "pop" lembut | |
| 5 | 14,5–20,5 | Timeline doodle di kertas: ikon tempat sampah muncul/hilang: 1995 ✗ · 1997 ✓ · 2004–05 ✗ · tempat sampah transparan ✓ · 2022 ✗ "Tokyo Metro". | Tiap titik muncul dengan pantulan; tanda ✗ dicoret merah. | 2022: semua dicabut / 2022: ALL GONE | spidol coret | Angka 239 titik **tidak** dipakai (sumber sekunder) |
| 6 | 20,5–23,0 | Papan stasiun "ゴミは持ち帰り" + terjemahan. Si Pelancong memasukkan botol ke ransel. | Zoom ke papan, lalu potong ke si Pelancong. | Sampahmu, bawa pulang / TAKE IT HOME | resleting ransel | |
| 7 | 23,0–25,0 | Si Pelancong menggaruk kepala; tanda tanya doodle di atasnya. | Shake kecil + muncul "?". | Kok tetap bersih? / STILL CLEAN. WHY? | "boing" | Re-hook |
| 8 | 25,0–30,5 | Ruang kelas SD: murid (Open Peeps) menyapu dan mengepel; tabel piket bergilir di papan. | Panning kiri → kanan. | Piket sejak SD / KIDS CLEAN SCHOOL | sapu, tawa kecil | Tanpa stereotip karikatural |
| 9 | 30,5–35,0 | Vending machine + kotak daur ulang berlabel "Botol & kaleng saja" / "Bottles & cans only". Kantong sampah memantul keluar dengan ✗. | Kantong dilempar, memantul (`back.out`). | Bukan tempat sampah! / NOT A TRASH CAN | "clunk" + "buzz" | |
| 10 | 35,0–39,5 | Tribun stadion doodle: suporter berkaos biru memunguti sampah ke kantong. Label kecil "Piala Dunia 2022". | Kamera naik perlahan. | Piala Dunia 2022 / WORLD CUP 2022 | sorak penonton samar | Tanpa logo FIFA/tim (merek dagang) |
| 11 | 39,5–46,0 | Persimpangan Shibuya doodle; tempat sampah baru bermunculan; tiket denda "¥2.000" melayang. Si Pelancong kaget. | Tempat sampah muncul bergantian (stagger 0,15 dtk). | Denda ¥2.000 / ¥2,000 FINE | "ding" ×3, "ka-ching" | ⚠️ cek perda Shibuya |
| 12 | 46,0–51,0 | Si Pelancong mengeluarkan kantong kecil. Potong ke halaman paspor yang memuat koleksi stempel, stempel #001 terisi. CTA, lalu frame terakhir ditahan 1,5 dtk. | Page-flip ke paspor; stempel "thunk". | Negara mana berikutnya? / NEXT STAMP? | **"thunk"** + sting channel | Penutup = perangkat berulang (≤ 10–15% durasi) |

## Aset yang dibutuhkan
- **Dari `library/`:** si Pelancong (Open Peeps: topi bucket mustard + ransel, perlu dirakit), murid & suporter (Open Peeps),
  bendera Jepang (flags), ikon/partikel Kenney.
- **Dari `projects/test-globe`:** globe Three.js + tekstur. Antarctica masih rusak, tapi tidak terlihat saat zoom ke Jepang.
- **Baru (`../../assets/cuma-di-negara-ini/`):** tekstur kertas jurnal, komponen stempel lingkaran ganda, jalan Tokyo,
  peron, timeline, ruang kelas, vending + kotak daur ulang, tribun, persimpangan Shibuya, halaman paspor.
- **Audio:** "thunk" stempel (rekam sendiri atau CC0), SFX Kenney/Openverse CC0, musik latar CC0 yang hangat.

## Brand layer per channel (yang membedakan dua render)
| Elemen | Selayang Bumi | Passport Doodle |
|---|---|---|
| Teks stempel | SELAYANG JEPANG · No. 001 | PASSPORT STAMP · JAPAN · #001 |
| Caption & teks layar | ID | EN |
| Sting penutup | motif ID | motif EN |
| Warna aksen | oranye DNA (usulan) | aksen kontras (belum ditetapkan) |
