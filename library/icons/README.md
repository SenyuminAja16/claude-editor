# Ikon (semua MIT, boleh komersial)

| File | Set | Jumlah | Gaya | Pemegang hak · sumber |
|---|---|---|---|---|
| `fluent.json` | `fluent` | 3.174 | objek berwarna, flat (default kulit ID) | Microsoft · github.com/microsoft/fluentui-emoji (npm `@iconify-json/fluent-emoji-flat@1.2.6`) |
| `tabler.json` | `tabler` | 6.305 | garis 2 px (default kulit EN doodle) | Paweł Kuna · github.com/tabler/tabler-icons (npm `@iconify-json/tabler@1.2.43`) |
| `phosphor-duotone.json` | `ph` | 1.512 | satu warna + bayangan 20% | Phosphor Icons · `LICENSE-phosphor.txt` (npm `@phosphor-icons/core@2.1.1`) |
| `phosphor-fill.json` | `phf` | 1.512 | satu warna padat | idem |

Cari: `python3 tools/hf/icons.py cari trash --html /tmp/ikon.html` (nama bahasa Inggris).
Pakai: parameter `"icon"` di tipe adegan, atau `{{ICON "fluent:wastebasket", 540, 800, 200}}` di `src/*.html`.
Atribusi di `CREDITS.md` video: "Ikon: Fluent Emoji (Microsoft, MIT), Tabler Icons (MIT), Phosphor Icons (MIT)".
Aturan variasi antar-episode: `guidelines/visual.md` → "Variasi antar-episode".
