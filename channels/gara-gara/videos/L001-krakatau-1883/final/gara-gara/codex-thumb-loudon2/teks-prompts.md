# Prompt akhir thumbnail Krakatau

Metode: image_gen bawaan, edit gambar sumber per thumbnail. Hasil digabungkan hanya melalui masker di sekitar huruf lama dan baru; piksel ilustrasi di luar masker diambil kembali dari sumber asli. Ekspor PNG 3840 × 2160 (16:9), diperbesar dari hasil/sumber 1672 × 941 dengan Lanczos.

Teks yang diperiksa secara visual pada ketiganya:

- Baris 1: `KRAKATAU`
- Baris 2: `27 AGUSTUS 1883`

## L1 — prompt utama

```text
Use case: text-localization.
Edit target: the provided src-L1.png only. Make a surgical lettering replacement on this existing thumbnail; do not redraw the illustration.
Remove the old headline "27 AGUSTUS" / "1883" completely, including its old shadows. Replace it in the SAME TOP-LEFT headline area with exactly TWO lines:
KRAKATAU
27 AGUSTUS 1883
First line: large dominant "KRAKATAU" (K R A K A T A U), classic bold historical film-title serif. Second line: "27 AGUSTUS 1883", about 45% the first line's cap height, clearly legible on a small phone screen. Fit both lines within approximately x=45–855, y=25–270 of the original 1672x941 image, with generous clean spacing; never touch the captain's hat or face. Match the existing heavy classic serif, cream-to-gold vertical gradient (#F4E7C9 at top to #FFD43B below), thick very dark outline, subtle orange glow. KRAKATAU can glow slightly more. No other added text, logos or watermarks.
STRICT INVARIANTS: retain the entire original captain, face, eyes, mustache, hat, pose, notebook and its existing marks, ship, mast, ropes, lantern, eruption, lightning, rain, ocean, rail, lighting, palette, textures, framing and composition EXACTLY unchanged. The bottom-right stays quiet. Work ONLY in the old lettering area, reconstruct only the tiny background portions exposed by deleting old letters. No global color correction or scene regeneration. Preserve the original 16:9 framing; produce the highest available resolution, preferably 3840x2160. Verify the new headline reads EXACTLY "KRAKATAU" and "27 AGUSTUS 1883".
```

## L1 — penyempurnaan ukuran tanggal (prompt terakhir)

```text
Use case: text-localization. Edit the provided thumbnail only. Make ONLY this one typography refinement: reduce the second line "27 AGUSTUS 1883" so that its capital-letter height is about 45% of the first line "KRAKATAU" (approximately 45–47 pixels tall for the approximately 100-pixel first line). Keep the smaller date left-aligned beneath KRAKATAU with comfortable spacing, and keep the exact same classic bold serif, cream-to-gold gradient, thick dark border, subtle orange glow. The first line KRAKATAU must stay exactly as it is, including its size and position. Both lines must read EXACTLY:
KRAKATAU
27 AGUSTUS 1883
Remove the current larger second line completely before replacing it with the smaller one; reconstruct only the background exposed behind it. Preserve ALL illustration pixels and colors outside the date lettering: captain, face, hat, notebook and its original marks, lantern, bracket, mast, ship, volcano, smoke, lightning, rain and ocean. No changes to framing, scene, lighting or composition. No extra text, no watermark. Keep the 16:9 layout and highest resolution possible.
```

## L2 — prompt akhir

```text
Use case: text-localization.
Edit target: the provided src-L2.png only. Make a surgical lettering replacement on this existing thumbnail; do not redraw the illustration.
Remove the old date headline completely, including its old shadows. Replace it at the SAME headline position with exactly TWO lines:
KRAKATAU
27 AGUSTUS 1883
First line: large dominant "KRAKATAU" (K R A K A T A U), classic bold historical film-title serif. Second line: "27 AGUSTUS 1883", about 45% the first line's cap height, clearly legible on a small phone screen.
Keep the same TOP-LEFT alignment as the old headline. Fit both new lines in approximately x=45–910, y=35–320 of the original 1672x941 image. Stay clear of the captain's hat and face on the right and retain the visible eruption.
Match the existing heavy classic serif, cream-to-gold vertical gradient (#F4E7C9 at top to #FFD43B below), thick very dark outline, subtle orange glow. KRAKATAU can glow slightly more. No other added text, logos or watermarks.
STRICT INVARIANTS: retain the entire original captain's face, eyes, mustache, hat, pose, hand, book, lantern, both sailors, ship funnel, ropes, eruption, lightning, smoke, rain, ocean, deck, rail, lighting, palette, textures, framing and composition EXACTLY unchanged. Never obscure any face; the bottom-right stays quiet. Work ONLY in the headline area, reconstruct only the tiny background portions exposed by deleting old letters. No global color correction or scene regeneration. Preserve the original 16:9 framing; produce the highest available resolution, preferably 3840x2160. Verify the new headline reads EXACTLY "KRAKATAU" and "27 AGUSTUS 1883".
```

## L3 — prompt akhir

```text
Use case: text-localization.
Edit target: the provided src-L3.png only. Make a surgical lettering replacement on this existing thumbnail; do not redraw the illustration.
Remove the old date headline completely, including its old shadows. Replace it at the SAME headline position with exactly TWO lines:
KRAKATAU
27 AGUSTUS 1883
First line: large dominant "KRAKATAU" (K R A K A T A U), classic bold historical film-title serif. Second line: "27 AGUSTUS 1883", about 45% the first line's cap height, clearly legible on a small phone screen.
Keep the same TOP-CENTER alignment as the old headline. Center both new lines horizontally, fitting them in approximately x=285–1405, y=25–245 of the original 1672x941 image. The large KRAKATAU headline sits above a smaller centered date. Keep the volcano and the captain visible.
Match the existing heavy classic serif, cream-to-gold vertical gradient (#F4E7C9 at top to #FFD43B below), thick very dark outline, subtle orange glow. KRAKATAU can glow slightly more. No other added text, logos or watermarks.
STRICT INVARIANTS: retain the entire original small captain, his face and hat, pose, notebook, lantern, ship funnel, all ropes and rigging, barrels, eruption, lightning, smoke, rain, ocean, deck, rail, lighting, palette, textures, framing and composition EXACTLY unchanged. Never obscure any face; the bottom-right stays quiet. Work ONLY in the headline area, reconstruct only the tiny background portions exposed by deleting old letters. No global color correction or scene regeneration. Preserve the original 16:9 framing; produce the highest available resolution, preferably 3840x2160. Verify the new headline reads EXACTLY "KRAKATAU" and "27 AGUSTUS 1883".
```

