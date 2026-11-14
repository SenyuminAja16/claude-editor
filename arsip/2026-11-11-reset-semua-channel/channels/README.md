# Channels

Sejak 2026-11-09 studio fokus **channel Indonesia saja** (satu channel per pilar). Channel EN diarsip di
`arsip/2026-11-09-channel-en/` (akun platform tetap ada); kulit visual mereka dipakai seri ID, dipilih per seri di `theme.py` → `"skin"`.

```
channels/
  _template/video/            template folder video (dipakai tools/new_video.py)
  <pilar>/                    satu channel ID + DNA pilar
    pilar.md                  ringkasan pilar, seri aktif, aturan khusus pilar
    style-bible.md            gaya visual pilar (kulit "id" dan kulit "en" eks-channel Inggris)
    series/<seri>.md          format tiap seri (judul, struktur, daftar episode, kulit yang dipakai)
    assets/                   aset khusus pilar; assets/<seri>/theme.py = palet, kulit, "skin" seri
    <channel>/                lapisan channel
      channel.json            handle, platform, seri aktif, suara
      profile.md              penonton, tone, brand
      hooks.md                pola hook + data hook yang berhasil/gagal
      brand/{artifacts,final}/ logo, banner, watermark, intro/outro, bio
    videos/<NNN-slug>/        satu video (lihat guidelines/produksi.md)
```

| Pilar | Channel ID | Seri berkulit eks-EN (sementara) | EN (diarsip) | Tahap |
|---|---|---|---|---|
| `dunia-negara` | `turis-apes` (@turisapes; YT + FB) — rombak 2026-11-09, tanpa seri (format `fakta`) | — (kulit sendiri `assets/fakta`) | Passport Doodle | 1 |
| `tubuh-sains` | `ngeh-sains` (@ngehsains) | Kalau Kamu Mengalami Ini → Night Scan | Secretly Why | 2 |
| `kisah-sejarah` | `lembar-zaman` (@lembarzaman) | Misteri Sejarah → Engraved Storybook | Kronika Tales | 3 |
