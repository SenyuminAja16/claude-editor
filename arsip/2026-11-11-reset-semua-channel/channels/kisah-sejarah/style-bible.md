# Style bible — Kisah & Sejarah (Lembar Zaman)

Status: **v1 (2026-11-07)** dari `reports/Style bible pilar Sains dan Sejarah.md`. [T] = temuan bersumber · [U] = usulan.
Kode tema: `assets/_kulit.py` + `assets/<seri>/theme.py`. Lab uji semua seri × 2 bahasa sudah lolos `check`.

## Keputusan 2026-11-09: satu channel, kulit per seri
Channel EN Kronika Tales diarsip. Kedua kulit di bawah **tetap ada** dan kini dipakai Lembar Zaman, dipilih per seri di `assets/<seri>/theme.py` → `"skin"` (`"id"` = kulit Lembar Zaman, `"en"` = kulit Engraved Storybook eks-Kronika Tales; default = `"id"`).
Sementara (seri akan dirombak pemilik): **Misteri Sejarah → Engraved Storybook**; seri lain → kulit Lembar Zaman. Alasan "ID dan EN tidak boleh kembar" (deteksi duplikat) tidak berlaku lagi; yang berlaku sekarang: tiap seri konsisten dengan satu kulit, brand channel (handle, avatar, CTA) sama di semua seri.

## 0. Prinsip: dipisah lewat teknik cetak + luminans
| | **Lembar Zaman (ID) — "Poster Sablon & Lembar Arsip"** | **Kronika Tales (EN) — "Engraved Storybook"** |
|---|---|---|
| Latar | **bidang warna pekat penuh** per seri (indigo #2C3E6B · hijau tua #2F5D50 · merah bata #B23A2B) + halftone + bingkai misregistrasi | perkamen #F1E9D8 + vinyet + pita arsiran etsa + bingkai garis ganda |
| Kertas | potongan koran/gading #EFE6CF, tepi sobek, bayangan offset | pelat #FBF6EA bergaris tinta |
| Tinta | cokelat-hitam #2B211B; aksen kunyit #E3A72F | tinta etsa #1C1A17, arsiran #5A5246; satu aksen per seri |
| Font | **Alfa Slab One** (judul), **Staatliches** (tahun/label), **Archivo** ExtraBold caption | **IM Fell English** (judul), **Courier Prime** (catatan), **Libre Baskerville** caption |
| Caption | krem #FFF6DC stroke tinta 8 px; kata aktif di atas **sobekan kertas** kunyit | tinta gelap + halo perkamen; kata aktif digaris bawahi aksen seri |
| Ikon | Phosphor fill (siluet sablon) | Phosphor duotone |
| Gerak | "stop-motion kertas": back.out(1.6), sobekan/lembar dibalik | `calm`: power2/sine.inOut, iris-in film bisu, tinta merembes, gerak kamera 0,6–0,9 dtk |
| Tuan rumah | selembar kertas yang melipat jadi adegan | mata pena / tetes tinta |
| Sting audio | gemerisik kertas + motif bonang/saron pendek | goresan pena + lonceng rendah |

Tidak memakai: krem penuh (Selayang Bumi), flat-on-cream, doodle, **stempel** (tahun = tarikan sablon / tanggal dalam kartus), Plus Jakarta Sans,
font tulisan tangan, Bangers/Impact. Special Elite, Roboto Slab, Permanent Marker = Apache (bukan OFL) → tidak dipakai. [T]

## 1. Rasa & referensi
[T] Channel sejarah EN besar menang lewat **satu sistem gambar tetap + narator** (OverSimplified ±9,6 jt, Infographics Show 15,5 jt, Simple History 5,12 jt — tapi unggahan baru Simple History hanya ±7,5 rb view/32 jam: format generik menurun → hook & device seri lebih menentukan).
[T] Belum ada channel sejarah animasi besar terverifikasi di Indonesia; asal-usul merek EN dikuasai format foto/dokumenter → celah untuk versi *digambar*.

## 2. Palet → tabel di atas + `assets/_kulit.py`. Aksen per seri di `series/<seri>.md`.
## 3. Tipografi → tabel di atas. Maks. 2 keluarga + 1 mono per kulit. Uji keterbacaan IM Fell 60 px setelah kompresi (cadangan: Playfair Display).
## 4. Tokoh
Faceless. Tokoh nyata = karakter generik (Open Peeps diwarnai ulang) + **kartu nama + tahun + 1–2 properti identitas**; tidak menjiplak foto, tidak karikatur.
## 5. Latar & properti berulang
ID: koran, tiket, prangko, uang kertas (digambar ulang generik), ornamen parang/kawung & siluet gunungan **hemat** (bingkai/transisi, bukan kostum).
EN: peta berarsir, mawar kompas, kartus, label "Fig. 1", catatan kaki.
## 6. Gerak & tempo
Ketukan 1,5–3 dtk di hook, 2,5–4 dtk di momen emosional. Kartu "Bab 1 / Chapter I" tiap 20–30 dtk. Tahun di 2 dtk pertama.
## 7. Momen 3D — tidak dipakai di v1 (gaya cetak).
## 8. Layout — sama dengan mesin (kicker y 210, judul y 320, caption y 1090).
## 9. Elemen pengenal seri → `series/<seri>.md`. Lencana ID: `calendar` (Kisah Nyata), `lens` (Misteri Sejarah), `tab` (Sejarah), `ticket` (Merek, nonaktif); EN: `cartouche` (Misteri: kartus "UNSOLVED"). Penutup `shelf`.
## 10. Thumbnail — satu benda/tokoh siluet + tahun besar + 2–4 kata; **tanpa logo merek**, tanpa senjata realistis.
## 11. Yang dilarang
Darah/luka/jenazah (bahkan distilisasi), logo & kemasan asli, foto arsip berhak cipta, kostum adat sebagai lelucon, framing konspirasi.
Tekstur tipis saja: grain ≤ 3–5%, halftone 12–18% (kompresi). [T praktisi]

## 12. Kisah Islami (mode tenang, khusus Lembar Zaman) → `series/kisah-islami.md`

## Riwayat perubahan
- 2026-11-09 — kulit per seri, bukan per channel (pemilik: "saya akan befokus kepada channel indonesia saja … style yang ada di channel inggris bisa di masukan semua ke channel indo"; per seri "sementara").
- 2026-11-07 — penyesuaian sisa setelah AM → MS (cek pemilik: "apakah sudah disesuaikan semuanya?").
- 2026-11-07 — Kronika Tales: Asal-Usul Merek diganti seri Misteri Sejarah (pemilik: "… bagus jika memang membahas misteri" → "gass b").
- 2026-11-07 — diisi dari deep research (permintaan pemilik: "terapkan ke tema yang lain dengan karakteristik yang sama").
- 2026-11-07 — jadi DNA bersama; gaya visual dipindah per seri (permintaan pemilik).
- 2026-11-07 — dibuat (kerangka).
