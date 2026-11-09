# Feedback & temuan — Bawa Rendang ke Australia Bisa Didenda Jutaan

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|

## 2026-11-09 — preview
- Draft `renders/002-id-preview-draft.mp4` (86 dtk). CTA bersuara (default baru). Sisa PERINGATAN: tata letak counter/doc/map/world sama dengan 001 (varian lain counter = grid orang, tidak cocok untuk angka rupiah/dolar); janji di dtk 8.
- Klaim DAFF (9–10) dikutip lewat pencarian karena situs timeout untuk bot — cek manual sebelum unggah.

## 2026-11-09 — review pemilik
| Tanggal | Asal | Permintaan | Tindakan |
|---|---|---|---|
| 2026-11-09 | pemilik | "saya rasa subtitle nya aga terlambat" | Penyebab: adegan dengan `say` (angka/singkatan dieja) membagi rata waktu caption per huruf → kata sebelum angka telat. `tools/hf/tts.py` kini memetakan token yang sama ke waktu kata ucapan sendiri; hanya token beda (angka) memakai rentang kata penggantinya; waktu mentah disimpan di `words_raw.json`. 001 & 002 disintesis ulang untuk adegan `say`; 001 final dirender ulang. |
| 2026-11-09 | pemilik | "naskahnya masih terlalu kaku ya dan kurang runtut" → lalu dicabut: "tidak perlu diperbaiki… sudah oke ternyata" | Aturan "Gaya bertutur" yang sempat ditambahkan dibatalkan; naskah 001–002 tetap. | — (dicabut) |
