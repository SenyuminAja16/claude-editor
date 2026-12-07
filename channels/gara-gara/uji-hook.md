# Uji hook & sinyal share — Shorts S008–S015 (20 – 30 Nov 2026)

Tujuan: keluar dari pola "±1.300 views di hari tayang lalu berhenti" (analisis minggu 1, 2026-11-20).
Masalah yang diuji: **35–50 % penonton langsung menggeser** (hook) dan **0 share / ±0 komentar** (tak ada alasan meneruskan).

## Patokan (S001–S007, rumus lama "Kenapa…padahal…?")
| Ukuran | Nilai minggu 1 |
|---|---|
| Views 48 jam | 1.240–1.560 (hampir semua di hari tayang) |
| Bertahan menonton (engaged/views, perkiraan "Viewed vs swiped") | 51–66 % |
| % durasi ditonton | 58–61 % (S003: 83 %) |
| Share · komentar | 0 · 1 total |
| Like | 14–27 |

## Variabel per tahap
| Tahap | Short | Hook | Penutup & komentar | Lainnya |
|---|---|---|---|---|
| **Tes A** | S008–S011 | **Peristiwa dulu**: detik 0 = momen dramatis bergerak + teks besar (tahun/angka) + SFX; "gara-gara itu…" ≤6 dtk (dicek `narasi.py --cek`) | sama seperti sekarang | sama |
| **Tes B** | S012–S015 | pemenang Tes A | **pertanyaan pengalaman penonton** di kalimat terakhir + **komentar di-pin** (fakta tambahan + pertanyaan) + **ending menyambung ke frame pertama** | sama |

Yang **tidak** diubah selama uji: niche, jam tayang (17.00 WIB), gaya visual, narator, panjang naskah sesuai patokan.

## Timeline (digeser 1 hari 2026-11-20: S008 diganti dari elpiji ke pintu darurat, riset dari nol)
| Tanggal | Hari | Kegiatan | Siapa |
|---|---|---|---|
| 20 Nov | Jum | S007 tayang 17.00 (sampel patokan terakhir). Aturan hook `/naskah-short` + `narasi.py --cek` diperbarui ✓. Riset S008 | Claude |
| 21 Nov | Sab | **S008 pintu darurat** tayang **15.00** (Tes A #1; dimajukan pemilik 2026-11-20 "gas jam 3 sore", diunggah `IQN8mTDssGo`) · catat S007 | Claude |
| 22 Nov | Min | **S009 kokpit** tayang **15.00** (Tes A #2; dimajukan pemilik 2026-11-21 "upload besok jam 3", diunggah `zD_sUk63nss`) · catat S008 (H+1) | Claude |
| 23 Nov | Sen | **S010 Galunggung** tayang (Tes A #3; dimajukan pemilik 2026-11-22 "gass majukan s10 tayang besok") · catat S009 (H+1) | Claude |
| 24 Nov | Sel | **S011 stadion** tayang (Tes A #4) · catat S010 · **keputusan sementara**: hook mana yang dipakai S012 (dari S008–S010; S010 baru ±24 jam) | Claude rangkum → pemilik putuskan |
| 25 Nov | Rab | **S012 Titanic** tayang (Tes B #1) · catat S011 | |
| 26 Nov | Kam | **S013 LPS** tayang (Tes B #2) · **evaluasi final Tes A** (S008–S011 ≥48 jam) | Claude laporan |
| 27 Nov | Jum | **S014 kualitas udara** tayang (Tes B #3) · video panjang Jumat | |
| 28 Nov | Sab | **S015 gempa** tayang (Tes B #4) | |
| 30 Nov | Sen | **Evaluasi final Tes B** (S012–S015 ≥48 jam) → pola pemenang jadi aturan tetap di `/naskah-short` | Claude laporan → pemilik putuskan |

Urutan topik mengikuti `bank-topik.md` (dinomori ulang 2026-11-20; maks. 1 topik Indonesia tiap 3 video). GG30 elpiji ditunda: "kenapa harus SNI"
terasa wajar ("biar aman") dan penonton tak memperhatikan label SNI (riset tersimpan di `riset-ditunda/GG30-elpiji/`).

## Pencatatan harian (H+1 setelah tayang, ±19.00 WIB)
- **Pemilik**: salin dari YouTube Studio → Short → Analytics → Engagement: **"Viewed vs swiped away" (%)**, views 24 jam.
- **Claude**: tarik views, engaged, % ditonton, retensi, share, komentar, like, sumber trafik (`uv run tools/ambil_metrik.py <folder> --catat 48h`).

| Short | Tahap | Tayang | Viewed vs swiped | Views 24 j | Views 48 j | % ditonton | Share | Komentar | Like | Naik di hari ke-2? |
|---|---|---|---|---|---|---|---|---|---|---|
| S007 | patokan | 20 Nov | ±66 % (engaged/views) | | 6.811 (24 Nov) | 89,5 % | 0 | 1 | 119 | ya (terus naik) |
| S008 | A | 21 Nov 15.00 | ±53 % (engaged/views) | | 1.275 (24 Nov) | 40,3 % | 0 | 1 | 17 | tidak |
| S009 | A | 22 Nov 15.00 | (Analytics belum ada) | | 1.906 live (24 Nov) | | | 1 | 29 | |
| S010 | A | 23 Nov | (Analytics belum ada) | 1.330 live | | | | 1 | 24 | |
| S011 | A | 24 Nov | | | | | | | | |
| S012 | B | 25 Nov | | | | | | | | |
| S013 | B | 26 Nov | | | | | | | | |
| S014 | B | 27 Nov | | | | | | | | |
| S015 | B | 28 Nov | | | | | | | | |

## Keputusan 2026-11-24 — Tes A dihentikan (pemilik)
Pemilik: "test a disudahi saja karena tidak ada yang naik viewsnya". Data 24 Nov: S008–S010 (hook peristiwa) 1.275–1.906 views,
S008 bertahan ±53 % dan hanya 40 % durasi ditonton; patokan S007 (hook lama "Kenapa…padahal…?") justru 6.811 views, ±66 %, 89,5 % durasi.
Tes A tidak menang. **Mulai S011 kembali ke hook "Kenapa…padahal…?"**, dan tambahan Tes B (pertanyaan pengalaman di akhir,
komentar di-pin, akhir menyambung ke awal) dipasang di atas hook lama. Topik S007 ikut berpengaruh, jadi satu video belum bukti.

## Tes C — variasi hook + Tes B sekaligus (disetujui pemilik 2026-11-24)
Acuan: TikTok GeoNexus (plat nomor 1,1 jt; "Bayangin kamu…" Bakauheni 5,3 jt; "Jangan kira…" Jabar 4,5 jt). Tiap Short = satu pola hook,
dan **semua** memakai tambahan Tes B (pertanyaan pengalaman penonton di kalimat terakhir, komentar di-pin, akhir menyambung ke frame pertama).
Visual: label/teks muncul tepat saat katanya diucapkan.

| Short | Topik | Pola hook | Contoh kasar |
|---|---|---|---|
| S011 | stadion (Hillsborough 1989) | "Pernah mikir nggak… tapi… malah" | "Pernah mikir nggak, kenapa nonton bola di Inggris semua duduk, padahal dulu berdiri berdesakan?" |
| S012 | sekoci (Titanic 1912) | "Bayangin kamu…" | "Bayangin kamu di kapal yang tenggelam, dan sekocinya tidak cukup untukmu." |
| S013 | LPS (krismon 1998) | "Kamu kira…" | "Kamu kira uangmu di bank aman karena banknya besar? Bukan." |

Pembanding: S007 "Kenapa…padahal" (6,8 rb, ±66 %) · S008 peristiwa dulu (1,3 rb, ±53 %). "Jawabannya ada di…/gara-gara" tetap ≤10 dtk.
Cadangan bila tak ada yang menang: klaim angka mengejutkan · identitas penonton ("Kalau kamu orang…") · serial bersambung.
Evaluasi: S013 berumur 48 jam → pola pemenang jadi aturan tetap di `/naskah-short`.

## Cara membaca hasil
- **Tes A menang** bila rata-rata "Viewed vs swiped" S008–S011 ≥ 70 % (patokan ±60 %) — walau views belum naik.
- **Lolos gelombang berikutnya** bila satu Short ≥ 3.000 views atau masih bertambah ratusan views di hari ke-2 → bedah Short itu.
- **Tes B menang** bila share > 0 dan komentar ≥ 5 per Short secara rata-rata, dengan viewed % tidak turun.
- **Tak ada perubahan** setelah 4 video → ganti pola hook (pernyataan mengejutkan tanpa tahun) untuk putaran berikutnya.
- Satu video bukan bukti: topik berbeda-beda ikut memengaruhi hasil; lihat rata-rata 4 video.
