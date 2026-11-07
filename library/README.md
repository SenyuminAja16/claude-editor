# Library aset bersama (dipakai semua proyek di `projects/`)

| Folder | Isi | Lisensi | Sumber |
|---|---|---|---|
| `flags/4x3`, `flags/1x1` | Bendera SVG 250 negara (+ wilayah/organisasi) | MIT (`licenses/flag-icons-MIT.txt`) | npm `flag-icons@7.6.0` |
| `flags/countries.json` | alpha2/alpha3/**numeric** (= id di world-atlas/globe), nama EN + **ID**, ibu kota, benua | MIT (`licenses/i18n-iso-countries-MIT.txt`) | npm `i18n-iso-countries@7.14.0` + `flag-icons` |
| `characters/humaaans/` | 44 bagian tubuh: head, torso, standing, sitting, scene | CC0 (Pablo Stanley, humaaans.com) | npm `humaaans@1.7.0`, dikonversi `tools/react_svg.py` |
| `characters/open-peeps/` | 172 bagian: body (effigy/standing/sitting), head, face, beard, accessory | CC0 (Pablo Stanley, openpeeps.com) | npm `@opeepsfun/open-peeps@1.0.6`, dikonversi `tools/react_svg.py` |
| `characters/catalog.html` | Katalog visual semua bagian + contoh rakitan | — | `python3 tools/characters.py catalog` |
| `vendor/lottie.min.js`, `lottie_svg.min.js` | Pemutar Lottie (`goToAndStop(frame, true)` dari `onUpdate` GSAP) | MIT (`licenses/lottie-web-MIT.txt`) | npm `lottie-web@5.13.0` |
| `icons/` | ±12.500 ikon: Fluent Emoji Flat, Tabler, Phosphor (lihat `icons/README.md`) | MIT | npm `@iconify-json/*`, `@phosphor-icons/core` |
| `hf-base/assets/` | Aset dasar setiap komposisi: font (Jakarta, Kalam, Caveat, Space Mono + 16 font OFL kulit Sains/Sejarah/Islami; lisensi `licenses/`), GSAP 3.15 + plugin, Three.js, SFX, musik, peta Natural Earth | OFL (font), GSAP standard license (gratis, termasuk plugin), MIT (three), lihat CREDITS video | npm `gsap@3.15.0`, `@fontsource/*` |
| `vendor/safezone.js` | Overlay zona aman untuk pratinjau (aktif hanya dengan `?safezones`) | buatan sendiri | — |
| `kenney/particle-pack/` | 80+ efek: asap, ledakan, percikan, kilat, api, bintang, cincin (PNG transparan & latar hitam untuk blend `screen`) | CC0 | kenney.nl |
| `kenney/emotes-pack/` | Gelembung emosi (!, ?, hati, zzz, marah, ide) dalam 8 gaya | CC0 | kenney.nl |
| `kenney/game-icons/` | Ikon UI umum (panah, centang, silang, kunci, rumah, musik, peringatan) | CC0 | kenney.nl |
| `kenney/board-game-icons/` | 256 ikon SVG (dadu, kartu, pion, mahkota, jam pasir, koin, tengkorak) | CC0 | kenney.nl |

## Merakit tokoh
```bash
python3 tools/characters.py humaaan Hijab PointingUp SkinnyJeans -o out.svg      # full body (380x480)
python3 tools/characters.py humaaan Turban LongSleeve SweatPants --sitting --flip
python3 tools/characters.py bust Explaining Hijab Smile --accessory Glasses -o out.svg   # Open Peeps setengah badan
```
Setiap bagian ada di `<g class="head|torso|bottom">` (Humaaans) atau `<g class="body|head|hair|face|beard|accessory">`
(Open Peeps) sehingga bisa dianimasikan GSAP. Ganti warna dengan `recolor(svg, {"#B28B67": "#8d5a3b"})`.
Gaya Open Peeps = garis tangan hitam; Humaaans = flat tanpa outline (lebih dekat dengan gaya kanal).

## QA setelah render
```bash
python3 tools/qa_render.py projects/<proj>/renders/<video>.mp4      # spesifikasi, loudness, frame hitam, hening + lembar safe-zone
```
