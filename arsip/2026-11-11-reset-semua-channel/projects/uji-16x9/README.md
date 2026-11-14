# Lab: uji mesin 16:9 (2026-11-11)

Bukan input produksi. Komposisi 19 dtk untuk menguji mesin video panjang: adegan Om Apes (jalan Harare), peta Zimbabwe + pin,
papan ikon 3 penyebab, ruangan penutup. Suara Pratama (Turbo 2.5 + id).
Hasil: `npx hyperframes check` tanpa galat tata letak; `uji.mp4` lolos `tools/qa_render.py` (1920×1080, tempo 9,3 perubahan/menit, diam terlama 5,1 dtk).
Bangun ulang: `cd composition && python3 src_gen.py src && python3 ../../../tools/hf/build.py . id`.
