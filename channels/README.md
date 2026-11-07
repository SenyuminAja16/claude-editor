# Channels

```
channels/
  _template/video/            template folder video (dipakai tools/new_video.py)
  <pilar>/                    pasangan ID+EN yang berbagi master visual
    pilar.md                  ringkasan pilar, seri aktif, aturan khusus pilar
    style-bible.md            gaya visual bersama
    series/<seri>.md          format tiap seri (judul ID/EN, struktur, daftar episode)
    assets/                   aset khusus pilar (karakter tetap, palet, tekstur globe, musik seri)
    <channel>/                lapisan channel
      channel.json            handle, platform, seri aktif, suara
      profile.md              penonton, tone, brand
      hooks.md                pola hook + data hook yang berhasil/gagal
      brand/{artifacts,final}/ logo, banner, watermark, intro/outro, bio
    videos/<NNN-slug>/        satu video (lihat guidelines/produksi.md)
```

| Pilar | ID | EN | Tahap |
|---|---|---|---|
| `dunia-negara` | `selayang-bumi` (@selayangbumi) | `passport-doodle` (@passportdoodle) | 1 |
| `tubuh-sains` | `ngeh-sains` (@ngehsains) | `secretly-why` (@secretlywhy) | 2 |
| `kisah-sejarah` | `lembar-zaman` (@lembarzaman) | `kronika-tales` (@kronikatales) | 3 |
