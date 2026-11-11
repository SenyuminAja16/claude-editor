# Feedback & temuan — Om Apes Ngebut Dikit di Finlandia, Dendanya Segaji

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|
| 2026-11-09 | pemilik | "detik 3 ikon denda 2,4 M tertutup" | kertas tilang hook digambar di depan Om Apes, digeser ke kiri | hanya video ini (tata letak) |
| 2026-11-09 | pemilik | "ditambahkan penjelasan gaya nyetir orang indonesia … yang dibikin joks" | premis lelucon dijabarkan dengan contoh konkret (lampu kuning = gas, sein kiri belok kanan, klakson = salam) | `turis-apes/profile.md` + skill `/naskah` |
| 2026-11-09 | pemilik | "lelucon jangan diarahkan ke om apes tapi langsung orang/kondisi di indonesia … blak-blakan" | sasaran lelucon = kebiasaan & kondisi sehari-hari di Indonesia, blak-blakan; Om Apes jadi wakil yang mengalaminya | `turis-apes/profile.md` + skill `/naskah` + `docs/PRD.md` |
| 2026-11-09 | pemilik | "tiba-tiba om apes langsung balikin kunci sewaan tanpa konteks" | lelucon wajib punya setup (situasi Om Apes dikenalkan dulu); naskah ditulis ulang | `turis-apes/profile.md` + skill `/naskah` |
| 2026-11-09 | pemilik | "jangan gunakan kata ganti disini … sebutkan di indonesia atau nama daerahnya" | "di Indonesia"/nama daerah, bukan "di sini"; cek_naskah memberi PERINGATAN | `guidelines/naskah-dan-hook.md` + `tools/cek_naskah.py` + skill `/naskah` |
| 2026-11-09 | pemilik | "tidak perlu sampai rumus … orang juga pusing kalo harus mikir" (juga lelucon hitung gaji) | tanpa rumus/hitungan di naskah; maks. 1–2 angka mencolok yang dibulatkan; lelucon tidak boleh butuh mikir | `turis-apes/profile.md` + skill `/naskah`, `/riset-topik` |
| 2026-11-09 | pemilik | "joksnya dibikin ngakak … masih terlalu kaku … bisa agak dark" | lelucon lebih tajam & agak gelap (nasib sial/kere Om Apes sendiri), batas kepatuhan tetap | `turis-apes/profile.md` + `docs/PRD.md` |
| 2026-11-09 | pemilik | "detik 52 putaran jarum aneh" | adegan speedometer s07 dibuang bersama bagian rumus | hanya video ini (adegan dibuang) |

## 2026-11-09 — naskah
- Perkiraan 91 dtk (> 78): 3 lelucon + rumus butuh ruang; diizinkan `series/fakta.md` (maks 120). Video jadi ±100 dtk → Facebook diunggah langsung (bukan penjadwal/API).
- Lelucon: kunci mobil sewaan (s01, dtk ±5), razia minta slip gaji (s09), beda tiga nol + nangis (s12–s13). Adegan lelucon `klaim: transisi/pertanyaan` (bukan fakta).
- Angka rupiah (Rp2,4 miliar / Rp2,4 juta) memakai kurs ECB 6 Nov 2026 → hitung ulang sebelum render final.

## 2026-11-09 — preview (mesin Turis Apes v1)
- Draft `renders/001-id-preview-draft.mp4` (114,6 dtk, Putra). Check 0 error. 5 foto Commons CC BY-SA 4.0 (kredit di bingkai + deskripsi).
- Temuan mesin: grup SVG Om Apes kurang satu `</g>` → elemen sesudah Om ikut bergeser (s10) — diperbaiki di `tools/hf/turis.py`.
- Kredit foto 26 px + `data-layout-ignore` (cetak kecil lisensi); label foto kuning-navy (merah-putih gagal kontras di atas foto).
- `world` varian 1 (rute + jarak) → `line_unread` pada narasi 4,6 dtk → dipakai varian 0 (sisa PERINGATAN variasi: sama dengan 003).
- Sisa PERINGATAN: variasi 0 ikon; jarak 2 episode dari 005 (versi EN tak tayang); durasi > 90 dtk → Facebook unggah langsung.
- Om Apes tidak lip-sync (profile: Om Apes tidak bicara) — mulut = ekspresi per keadaan. Menunggu keputusan pemilik.

## 2026-11-09 — preview v2
- `renders/001-id-preview-draft-v2.mp4` (107,5 dtk). Naskah ditulis ulang sesuai revisi; adegan rumus/jarum/UMR dibuang; check 0 error.

## 2026-11-09 — disetujui
- Pemilik: "untuk video ini sudah oke" (v3). Final 112,9 dtk, −14,4 LUFS, QA PASS. upload.md dilengkapi manual: sumber UU LLAJ + kurs, CTA di caption + komentar sematan, caption FB lebih menjelaskan.

## 2026-11-09 — upload YouTube
- `tools/upload_yt.py`: uDRRBEvPT74 dijadwalkan publik 10 Nov 2026 18:00 WIB (pemilik pilih jam). Studio: "Scheduled", tidak terkunci private walau project API belum diaudit. Subtitle masuk. Thumbnail ditolak 403 (nomor HP channel belum diverifikasi) → pasang manual setelah verifikasi. Komentar sematan manual setelah tayang.

## 2026-11-09 — upload Facebook
- `tools/upload_fb.py` (jalur video Page, 112,9 dtk): id 1119264037617499, terjadwal 10 Nov 18:00 WIB, permalink `/reel/…` → tetap Reel. Catatan "> 90 dtk → unggah langsung" di atas tidak berlaku lagi (dikoreksi di `series/fakta.md` + `naskah-dan-hook.md`).
- `page_id` di channel.json = ID profil Page, bukan ID Graph → skrip mencocokkan via username, `graph_page_id` dicatat.
