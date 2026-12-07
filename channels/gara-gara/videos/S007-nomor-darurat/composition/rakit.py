"""Rakit komposisi HyperFrames Short 007 "Kok Cuma Tiga Angka?" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 006).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/24).
Bahan: latar = render Blender Colab G4 (assets/video/latar.mp4) · narasi assets/audio/narasi.wav · efek suara CC0 (library/sfx).
Tanpa musik, tanpa ducking (gaya-visual.md). Teks akhir: pemilik belum memilih → opsi 1 storyboard "Darurat? 112. Gratis, tanpa pulsa."
(bisa diganti lewat data-var-text akhir_1 / akhir_2).

Bila pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang sebelum memeriksa `npx hyperframes history`.
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"] + 1.0, 2)            # 137,5 + 1,0 dtk frame terakhir ditahan (teks akhir ≥ 2,5 dtk; latar.mp4 diberi tpad)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…"').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]


fr = lambda shot, n: r(S[shot] + n / 24)        # n frame sesudah awal shot

# ---------------- frasa teks (2–5 kata). *kata = kata kunci (jingga). Ejaan tampil, bukan ejaan TTS.
# "~" = kata TTS yang digabung ke kata sebelumnya (mis. "tiga puluh" → "30").
FRASA = """Kenapa *nomor *darurat | *cuma *tiga *angka, | padahal nomor HP-mu | *belasan *angka? |
*Gara-gara satu pagi | di *London tahun *1935. | Ketika telepon minta tolong | ke operator | *tak *kunjung *dijawab. |
Minggu pagi, | *10 *November. | Sebuah *rumah *dokter | di *Wimpole *Street | *terbakar. |
Tetangga di seberang jalan | langsung *menelepon | *minta *tolong. | Tapi selama | *beberapa *menit, | tidak ada | yang *menjawab. |
Teleponnya belum juga | *dijawab, | saat *mobil *pemadam | akhirnya datang. |
Ternyata, | ada yang sudah menekan | *alarm *kebakaran | di pinggir jalan. |
*Lima *perempuan | *terjebak di lantai atas. | Mereka *tewas | sebelum sempat | diselamatkan. |
Masalahnya, | dulu *belum *ada | *nomor *darurat. | Setiap telepon masuk | ke *meja *operator | *yang *sama. |
Telepon *ngobrol, | telepon urusan *kantor, | telepon *kebakaran. | *Semuanya *antre. |
Dan operator | *tidak *bisa *tahu, | mana yang sedang | *minta *tolong. |
Karena itu, | keluhan itu sampai | ke *parlemen *Inggris. | *Menteri *Pos memeriksa | *semua *panggilan *darurat. |
Dan pada | *30 ~ *Juni *1937, | London meluncurkan | nomor *999. | Nomor darurat | *pertama *di *dunia. |
Begitu ada yang | memutar nomor itu, | *lampu *merah menyala | di meja operator. | *Klakson berbunyi. | Panggilan itu | *langsung *didahulukan. |
Terus, | kenapa harus | *tiga *angka? | Karena sistem telepon | London waktu itu | cuma bisa bekerja | dengan *tiga *angka. |
Kenapa bukan | *111? | Di telepon zaman itu, | angka *1 dikirim | sebagai *satu *bunyi *klik | di kabel. |
Masalahnya, | kabel yang *bersenggolan | tertiup *angin | juga bisa bikin | *klik *yang *sama. |
Kalau nomornya *111, | *angin *saja bisa | *menelepon nomor darurat. |
Dan kebetulan, | angka *9 juga | paling *gampang *diraba | dalam gelap. |
Sekarang *nomor *pendek | ada di mana-mana. | *Malaysia dan *Singapura | masih memakai *999. | *Eropa memilih *112. |
Dan sejak *2016, | *Indonesia juga | memakai *112, | *gratis, *tanpa *pulsa. |
Pesannya masih sama | sejak *1937. | Pakai *hanya kalau | *benar-benar *darurat. |
Jadi nomor darurat | dibuat *pendek | bukan cuma supaya | gampang diingat. | Tapi supaya | panggilanmu *didahulukan. |
Dan *tidak *pernah *lagi | *ikut *antre."""
FR = [[(t.lstrip("*"), t.startswith("*")) for t in g.split()] for g in FRASA.replace("\n", " ").split("|")]
assert sum(len(g) for g in FR) == len(KATA), (sum(len(g) for g in FR), len(KATA))

grup, i = [], 0
for g in FR:
    kata = []
    for teks, kunci in g:
        w = KATA[i]; i += 1
        if teks == "~":                         # digabung: kata tampil sebelumnya bertahan sampai kata ini selesai
            kata[-1]["selesai"] = w["selesai"]
            continue
        kata.append({"teks": teks, "mulai": w["mulai"], "selesai": w["selesai"], "kunci": kunci})
    grup.append(kata)
for n, g in enumerate(grup):
    g0 = max(0.1, g[0]["mulai"] - 0.06)
    if n: g0 = max(g0, grup[n - 1][0]["_akhir"])
    nxt = grup[n + 1][0]["mulai"] - 0.06 if n + 1 < len(grup) else AKHIR - 0.02
    g[0]["_awal"], g[0]["_akhir"] = r(g0), r(min(g[-1]["selesai"] + 0.45, nxt))

FONT = """
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-800-normal.woff2") format("woff2"); }
@font-face { font-family: "Plus Jakarta Sans"; font-weight: 800; src: url("assets/fonts/plus-jakarta-sans-latin-ext-800-normal.woff2") format("woff2"); unicode-range: U+0100-024F, U+1E00-1EFF; }
@font-face { font-family: "Fraunces"; font-weight: 900; src: url("assets/fonts/fraunces-latin-900-normal.woff2") format("woff2"); }
@font-face { font-family: "Courier Prime"; font-weight: 700; src: url("assets/fonts/courier-prime-latin-700-normal.woff2") format("woff2"); }"""

KUNING, JINGGA = "#ffd43b", "#ff8a2a"
STABILO, NAVY = "#FFE66D", "#1D3557"            # gaya teks "stabilo-jakarta" (pemilik 2026-11-12), sama dengan Short 001–006

# ---------------- compositions/teks.html ----------------
blok, js = [], []
for n, g in enumerate(grup, 1):
    gid = f"f{n:02d}"
    a, b = g[0]["_awal"], g[0]["_akhir"]
    spans = []
    for m, w in enumerate(g, 1):
        wid = f"{gid}k{m}"
        kls = "k kunci" if w["kunci"] else "k"
        spans.append(f'<span id="{wid}" class="cw"><b id="{wid}b"></b><i id="{wid}s" class="{kls}">{html.escape(w["teks"])}</i></span>')
        akhir = g[m]["mulai"] if m < len(g) else min(w["selesai"] + 0.12, b - 0.02)
        dasar = JINGGA if w["kunci"] else "#ffffff"
        js.append(f'tl.set("#{wid}b", {{ opacity: 1 }}, {r(w["mulai"])}); tl.set("#{wid}s", {{ color: "{NAVY}", webkitTextStroke: "0px {NAVY}" }}, {r(w["mulai"])});')
        js.append(f'tl.set("#{wid}b", {{ opacity: 0 }}, {r(akhir)}); tl.set("#{wid}s", {{ color: "{dasar}", webkitTextStroke: "9px {NAVY}" }}, {r(akhir)});')
    blok.append(f'    <div id="{gid}" class="grup clip" data-start="{a}" data-duration="{r(b - a)}" data-track-index="1">'
                f'<div id="{gid}t" class="isi">{" ".join(spans)}</div></div>')
    js.append(f'tl.fromTo("#{gid}t", {{ opacity: 0, y: 16, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "power3.out" }}, {a});')
    js.append(f'tl.to("#{gid}t", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {r(b - 0.09)});')

teks = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .grup {{ position: absolute; left: 0; top: 1150px; width: {W}px; height: 220px; overflow: visible; }}
    #root .isi {{ position: absolute; left: 150px; right: 150px; bottom: 0; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 72px; line-height: 1.18; color: #ffffff; -webkit-text-stroke: 0; text-shadow: none; }}
    #root .cw {{ position: relative; display: inline-block; padding: 0 4px 4px; }}
    #root .cw b {{ position: absolute; inset: 4px -8px 0; background: {STABILO}; border-radius: 4px 14px 6px 16px; opacity: 0; }}
    #root .cw i {{ position: relative; margin: 0; font-style: normal; color: #ffffff; -webkit-text-stroke: 9px {NAVY}; paint-order: stroke fill; }}
    #root .cw i.kunci {{ color: {JINGGA}; }}
  </style>
  <div id="root" data-composition-id="teks" data-width="{W}" data-height="{H}">
{chr(10).join(blok)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(js)}
    window.__timelines["teks"] = tl;
  </script>
</template>
"""

# ---------------- compositions/label.html ----------------
PIN = ('<svg class="pin" viewBox="0 0 24 32" width="30" height="40"><path d="M12 0C5.4 0 0 5.2 0 11.7 0 20.4 12 32 12 32s12-11.6 12-20.3C24 5.2 '
       '18.6 0 12 0z" fill="#d63a2a"/><circle cx="12" cy="11.5" r="4.6" fill="#f6ead0"/></svg>')
# tag tempat/waktu (storyboard: 2a, 3a, 4a, 5a, 5b, 6a, 7c)
SESUDAH = {"2a": "2b", "3a": "3b", "4a": "4b", "5a": "5b", "5b": "5c", "6a": "6b", "7c": "7d"}
TAGDATA = [("2a", "1935", "London"), ("3a", "Minggu, 10 Nov 1935", "Wimpole Street, London"), ("4a", "1935", "Sentral telepon, London"),
           ("5a", "Des 1935", "Parlemen Inggris"), ("5b", "30 Jun 1937", "London"), ("6a", "1937", "Ruang mesin sentral"), ("7c", "2016", "Indonesia")]
TAG = [(f"tag{n + 1}", r(S[s] + 0.3), r(S[SESUDAH[s]] - S[s] - 0.45), tgl, lok) for n, (s, tgl, lok) in enumerate(TAGDATA)]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{html.escape(tgl)}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{html.escape(lok)}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):   # ayunan yang selesai sebelum tag naik
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')

# kartu besar 999 di 5b (storyboard: "kartu besar 999 muncul di atas") saat narasi menyebut nomornya
K999 = r(wk("sembilan-sembilan-sembilan", dari=S["5b"]) - 0.04)
K999_D = r(S["5c"] - 0.04 - K999)

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 190px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 112px; line-height: 1.04; color: #ffffff; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ color: {JINGGA}; font-weight: 800; }}
    #root .tag {{ position: absolute; left: 124px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .k999 {{ position: absolute; left: 290px; top: 500px; width: 500px; height: 290px; overflow: visible; }}
    #root .k999 .kartu {{ position: absolute; inset: 0; background: #c8261e; border: 10px solid #f4e7c9; border-radius: 26px;
      box-shadow: 0 14px 0 rgba(60, 10, 5, 0.35), 0 24px 40px rgba(0, 0, 0, 0.35); text-align: center; font-family: "Fraunces"; font-weight: 900;
      font-size: 220px; line-height: 270px; color: #fff6e0; letter-spacing: 6px; }}
    #root .akhir {{ position: absolute; left: 0; top: 590px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 96px;
      line-height: 1.1; -webkit-text-stroke: 13px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 26px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki">Kok cuma<br><b data-var-text="hook_kunci">tiga angka?</b></div></div>
{chr(10).join(lbl)}
    <div id="k999" class="k999 clip" data-start="{K999}" data-duration="{K999_D}" data-track-index="3"><div id="k999i" class="kartu" data-var-text="kartu_999">999</div></div>
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Darurat? 112.</div><div id="akhir2" class="dua" data-var-text="akhir_2">Gratis,<br>tanpa pulsa.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.05, rotation: 1, duration: 2.6, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 2.0, ease: "sine.inOut" }}, 2.6);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#k999i", {{ opacity: 0, scale: 0.4, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.4, ease: "back.out(2.2)" }}, {K999});
    tl.to("#k999i", {{ rotation: 2, scale: 1.04, duration: 0.9, ease: "sine.inOut" }}, {r(K999 + 0.4)});
    tl.to("#k999i", {{ opacity: 0, scale: 0.9, duration: 0.15, ease: "power2.in" }}, {r(K999 + K999_D - 0.17)});
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx + hf-base) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# waktu aksi = frame/kata yang dipakai K() di ../3d/set_*.py
FAN, MALAM, TV, STUDIO = "electric-fan-fs170870.mp3", "room-tone-apartment-night-fs635732.mp3", "crt-tv-hum-fs824864.mp3", "room-tone-office-fs135097.mp3"
POP, TAP, THUNK, TIK = "pop_bubble.mp3", "tablet-tap-fs496456.mp3", "thunk.mp3", "thumbtack-fs119798.mp3"
HUM, RING, PLUG, DIAL = "vending-hum-fs261136.mp3", "phone-ring-old-fs275163.mp3", "plug-in-fs170379.mp3", "rotary-dial-fs486954.mp3"
KLAX, GLOBE, JAM, KLIK = "klaxon-short-fs514980.mp3", "metal-creak-fs552026.mp3", "clock-tick-fs154906.mp3", "metronome-click-fs243748.mp3"
# 1b: papan angka (set_A ketuk: sentuh = a+2+3, a+14+3, a+26+3, a+38+3)
KETUK_1B = [fr("1b", n) for n in (5, 17, 29, 41)]
# 3d: kaca pecah a+18, tuas ditarik a+40…50 (set_B)
KACA_3D, TUAS_3D = fr("3d", 18), fr("3d", 47)
# 4b: colok-cabut bertubi (sibuk acak) · 2c, 4a: colokan sesekali
COLOK_4B = [r(S["4b"] + 0.35 + 0.62 * k) for k in range(8)]
# 5c: tiga putaran 9 (set_F: slot (56−1−6)//3 = 16, jari datang 4 frame)
PUTAR_5C = [fr("5c", 4 + k * 16 + 4) for k in range(3)]
# 5d lampu merah · 5e klakson sepanjang shot · 5f colok a5f+22 · 6d lampu a6, colok a6+46
LAMPU_5D = r(wk("lampu", dari=S["5d"]))
COLOK_5F, COLOK_6D = fr("5f", 22), fr("6d", 46)
# 6b: putar 1 (set_H: f_mulai = K("satu bunyi klik") − 30 frame, datang 4) → denyut f0d = selesai − 6 (selesai = f_mulai + 26)
f_klik = wk("satu", dari=S["6b"] + 4.5)
PUTAR_6B, KLIK_6B = r(f_klik - 30 / 24 + 4 / 24), r(f_klik - 30 / 24 + 20 / 24)
# 6c: tiga senggolan (set_I: f_sama = K("klik yang sama"), tumbuk −14, +4, +22)
f_sama = wk("klik", dari=S["6c"])
SENGGOL_6C = [r(f_sama + d / 24) for d in (-14, 4, 22)]
# 6e: putar 9 dalam gelap (set_H: f9 = max(a6+60, K("dalam gelap") − 4), datang 2)
PUTAR_6E = r(max(S["6e"] + 60 / 24, wk("dalam", dari=S["6e"]) - 4 / 24) + 2 / 24)
# 7a label Malaysia, Singapura · 7b enam label 112 (f0 − 6 + 4i)
TUK_7A = [r(wk("Malaysia", dari=S["7a"])), r(wk("Singapura", dari=S["7a"]))]
TUK_7B = [r(wk("satu-satu-dua", dari=S["7b"]) + (-6 + 4 * i) / 24) for i in range(6)]

SFX = [
    # 1a–1b ruang tamu malam: kipas, ruang malam, TV pelan, klik tombol samping HP, ketukan papan angka
    ("s_kipas1", FAN, 0.0, S["2a"], 3.0, 0.22, 0, 0.03),
    ("s_malam1", MALAM, 0.0, S["2a"], 5.0, 0.3, 0, 0.03),
    ("s_tv1", TV, 0.0, S["2a"], 4.0, 0.05, 0, 0.03),
    ("s_tombol", TAP, 0.2, 0.3, 0.0, 0.4, 0, 0.05),
] + [(f"s_ketuk1b_{i + 1}", TAP, r(t - 0.03), 0.3, 0.0, 0.4, 0, 0.05) for i, t in enumerate(KETUK_1B)] + [
    # 2a meja diorama: studio sunyi, globe berderit
    ("s_studio1", STUDIO, S["2a"], r(S["2b"] - S["2a"]), 3.0, 0.3, 0.05, 0.05),
    ("s_globe1", GLOBE, r(S["2a"] + 0.15), 2.2, 1.0, 0.12, 0.2, 0.6),
    # 2b Wimpole Street subuh: burung pagi jauh, angin kabut, derit papan nama
    ("s_burung1", "birds-morning-fs117660.mp3", S["2b"], r(S["2c"] - S["2b"]), 0.5, 0.12, 0.05, 0.05),
    ("s_kabut1", "wind-night-fs450372.mp3", S["2b"], r(S["2c"] - S["2b"]), 4.0, 0.12, 0.05, 0.05),
    ("s_derit", GLOBE, r(S["2b"] + 0.4), 1.4, 5.0, 0.05, 0.2, 0.5),
    # 2c sentral: dengung, bel kecil bertumpuk, colokan
    ("s_sentral1", HUM, S["2c"], r(S["3a"] - S["2c"]), 2.0, 0.08, 0.05, 0.05),
    ("s_bel2c_1", RING, r(S["2c"] + 0.1), 3.2, 0.0, 0.07, 0.05, 0.4),
    ("s_bel2c_2", RING, r(S["2c"] + 0.9), 2.4, 4.0, 0.05, 0.1, 0.4),
    ("s_colok2c", PLUG, fr("2c", 40), 0.6, 0.15, 0.3, 0, 0.1),
    # 3a rumah dokter terbakar: api berderak teredam, kabut, burung jauh
    ("s_burung2", "birds-morning-fs117660.mp3", S["3a"], r(S["3b"] - S["3a"]), 3.0, 0.08, 0.05, 0.05),
    ("s_kabut2", "wind-night-fs450372.mp3", S["3a"], r(S["3b"] - S["3a"]), 9.0, 0.12, 0.05, 0.05),
    ("s_api3a", "fire-crackling-fs181563.mp3", S["3a"], r(S["3b"] - S["3a"]), 2.0, 0.16, 0.05, 0.05),
    ("s_retak", TIK, r(S["3a"] + 3.1), 0.3, 0.25, 0.12, 0, 0.08),
    # 3b ruang tetangga: jam dinding, langkah tergesa, nada di gagang, api jauh
    ("s_jam3b", JAM, S["3b"], r(S["3c"] - S["3b"]), 1.0, 0.24, 0.05, 0.05),
    ("s_langkah3b", "footsteps-wood-fs557199.mp3", S["3b"], 1.6, 2.0, 0.25, 0.05, 0.3),
    ("s_nada", "dial-tone-fs158427.mp3", r(wk("menelepon") + 0.3), r(S["3c"] - wk("menelepon") - 0.3), 0.0, 0.05, 0.1, 0.1),
    ("s_api3b", "fire-small-fs448361.mp3", S["3b"], r(S["3c"] - S["3b"]), 5.0, 0.06, 0.05, 0.05),
    # 3c mobil pemadam masuk: lonceng tangan, mesin tua, api
    ("s_lonceng", "hand-bell-fs323239.mp3", r(S["3c"] + 0.2), r(S["3d"] - S["3c"] - 0.2), 0.1, 0.26, 0.1, 0.4),
    ("s_mesin", "vintage-car-idle-fs505816.mp3", S["3c"], r(S["3d"] - S["3c"]), 2.0, 0.22, 0.3, 0.3),
    ("s_api3c", "fire-crackling-fs181563.mp3", S["3c"], r(S["3d"] - S["3c"]), 12.0, 0.1, 0.05, 0.05),
    # 3d sorot balik: kaca kecil pecah, tuas klak, bel alarm jauh
    ("s_kabut3d", "wind-night-fs450372.mp3", S["3d"], r(S["3e"] - S["3d"]), 15.0, 0.1, 0.05, 0.05),
    ("s_kaca", "glass-shatter-window-fs452666.mp3", r(KACA_3D - 0.03), 0.9, 0.0, 0.22, 0, 0.3),
    ("s_tuas", THUNK, r(TUAS_3D - 0.02), 0.45, 0.0, 0.35, 0, 0.1),
    ("s_alarm", "fire-alarm-bell-fs678345.mp3", r(TUAS_3D + 0.15), r(S["3e"] - TUAS_3D - 0.15), 0.5, 0.08, 0.2, 0.5),
    # 3e pagi kelabu: air menetes, api padam mendesis → hening ±1 dtk di ujung shot
    ("s_tetes", "water-drips-fs155457.mp3", S["3e"], r(S["4a"] - S["3e"] - 1.0), 2.0, 0.26, 0.05, 0.8),
    ("s_desis", "steam-hiss-fs269667.mp3", r(S["3e"] + 0.2), 0.9, 0.0, 0.05, 0.1, 0.6),
    ("s_kabut3e", "wind-night-fs450372.mp3", S["3e"], r(S["4a"] - S["3e"] - 1.0), 20.0, 0.08, 0.05, 0.8),
    # 4a–4c aula sentral: dengung, puluhan bel kecil, colokan
    ("s_sentral2", HUM, S["4a"], r(S["5a"] - S["4a"]), 6.0, 0.08, 0.05, 0.05),
    ("s_ruang4", STUDIO, S["4a"], r(S["5a"] - S["4a"]), 20.0, 0.2, 0.05, 0.05),
] + [(f"s_bel4_{k + 1}", RING, r(S["4a"] + 0.3 + 1.7 * k), 2.2, (k * 1.3) % 6, r(0.05 + 0.01 * (k % 3)), 0.1, 0.4) for k in range(9)] + \
    [(f"s_colok4a_{k + 1}", PLUG, r(S["4a"] + 0.8 + 1.4 * k), 0.6, 0.15, 0.14, 0, 0.1) for k in range(4)] + \
    [(f"s_colok4b_{k + 1}", PLUG, t, 0.6, 0.15, 0.3, 0, 0.1) for k, t in enumerate(COLOK_4B)] + [
    # 5a ruang sidang: gumam, kertas, menteri menulis
    ("s_sidang", "crowd-square-fs640625.mp3", S["5a"], r(S["5b"] - S["5a"]), 20.0, 0.08, 0.05, 0.05),
    ("s_ruang5a", STUDIO, S["5a"], r(S["5b"] - S["5a"]), 30.0, 0.22, 0.05, 0.05),
    ("s_kertas5a", "paper-rustle-fs171325.mp3", r(S["5a"] + 0.4), 1.4, 3.0, 0.2, 0.05, 0.4),
    ("s_tulis5a", "pencil-writing-fs461702.mp3", r(S["5a"] + 2.2), 3.5, 2.0, 0.14, 0.2, 0.5),
    # 5b jalan London 1937: kereta kuda & mobil tua lewat, bel sepeda, burung; 999 muncul (tuk)
    ("s_jalan5b", "horse-cart-fs538438.mp3", S["5b"], r(S["5c"] - S["5b"]), 4.0, 0.12, 0.05, 0.05),
    ("s_mobil5b", "vintage-car-idle-fs505816.mp3", r(S["5b"] + 1.5), 4.0, 6.0, 0.08, 0.6, 1.0),
    ("s_burung5b", "birds-morning-fs117660.mp3", S["5b"], r(S["5c"] - S["5b"]), 5.0, 0.1, 0.05, 0.05),
    ("s_sepeda", "bicycle-bell-fs536554.mp3", r(S["5b"] + 1.2), 1.5, 0.0, 0.18, 0, 0.3),
    ("s_k999", THUNK, r(K999 + 0.08), 0.45, 0.0, 0.35, 0, 0.1),
    # 5c di dalam kios: piringan diputar 9… 9… 9
    ("s_kios", "horse-cart-fs538438.mp3", S["5c"], r(S["5d"] - S["5c"]), 12.0, 0.05, 0.05, 0.05),
] + [(f"s_putar5c_{k + 1}", DIAL, t, 0.75, 0.4, 0.45, 0, 0.1) for k, t in enumerate(PUTAR_5C)] + [
    # 5d–5f sentral 1937: dengung siang, tiing lampu merah, KLAKSON keras, colokan tegas
    ("s_sentral3", HUM, S["5d"], r(S["6a"] - S["5d"]), 12.0, 0.08, 0.05, 0.05),
    ("s_ruang5d", STUDIO, S["5d"], r(S["6a"] - S["5d"]), 40.0, 0.2, 0.05, 0.05),
    ("s_tiing", "elevator-ding-fs119448.mp3", r(LAMPU_5D - 0.03), 1.2, 0.0, 0.18, 0, 0.5),
    ("s_klakson5e", KLAX, r(S["5e"] + 0.02), r(S["5f"] - S["5e"] + 0.05), 0.08, 0.5, 0, 0.06),
    ("s_colok5f", PLUG, r(COLOK_5F - 0.05), 0.6, 0.15, 0.5, 0, 0.1),
    # 6a ruang mesin: ratusan klik-klak pemilih, dengung
    ("s_pemilih", "selector-500-fs352275.mp3", S["6a"], r(S["6b"] - S["6a"]), 3.0, 0.4, 0.05, 0.05),
    ("s_mesin6a", HUM, S["6a"], r(S["6b"] - S["6a"]), 20.0, 0.08, 0.05, 0.05),
    # 6b meja telepon: jam meja, putar 1, satu klik jelas
    ("s_jam6b", JAM, S["6b"], r(S["6c"] - S["6b"]), 2.0, 0.2, 0.05, 0.05),
    ("s_putar6b", DIAL, PUTAR_6B, 0.9, 0.4, 0.4, 0, 0.15),
    ("s_klik6b", KLIK, KLIK_6B, 0.1, 0.0, 0.7, 0, 0.02),
    ("s_klik6b_t", TIK, KLIK_6B, 0.3, 0.25, 0.3, 0, 0.08),
    # 6c malam berangin: angin kencang, kabel berdengung, klik ×3 + percik
    ("s_angin6c", "wind-gusty-fs454369.mp3", S["6c"], r(S["6d"] - S["6c"]), 6.0, 0.3, 0.05, 0.05),
    ("s_lolong", "wind-howl-fs331527.mp3", S["6c"], r(S["6d"] - S["6c"]), 4.0, 0.1, 0.05, 0.05),
    ("s_dengung6c", "tuning-fork-fs370201.mp3", S["6c"], r(S["6d"] - S["6c"]), 0.5, 0.03, 0.3, 0.3),
] + [(f"s_klik6c_{k + 1}", KLIK, t, 0.1, 0.0, 0.7, 0, 0.02) for k, t in enumerate(SENGGOL_6C)] + \
    [(f"s_percik6c_{k + 1}", "light-switch-fs390327.mp3", t, 0.3, 0.0, 0.3, 0, 0.08) for k, t in enumerate(SENGGOL_6C)] + [
    # 6d sentral malam sepi: ruang malam, klakson pendek, colokan, desis saluran kosong
    ("s_malam6d", MALAM, S["6d"], r(S["6e"] - S["6d"]), 40.0, 0.24, 0.05, 0.05),
    ("s_jam6d", JAM, S["6d"], r(S["6e"] - S["6d"]), 4.0, 0.14, 0.05, 0.05),
    ("s_klakson6d", KLAX, r(S["6d"] + 0.05), 0.7, 0.08, 0.35, 0, 0.08),
    ("s_colok6d", PLUG, r(COLOK_6D - 0.05), 0.6, 0.15, 0.4, 0, 0.1),
    ("s_desis6d", "crt-tv-buzz-fs637870.mp3", r(COLOK_6D + 0.2), r(S["6e"] - COLOK_6D - 0.2), 5.0, 0.05, 0.3, 0.3),
    # 6e meja dalam gelap: sunyi, putar 9 pelan
    ("s_sunyi6e", MALAM, S["6e"], r(S["7a"] - S["6e"]), 70.0, 0.18, 0.05, 0.05),
    ("s_putar6e", DIAL, PUTAR_6E, 1.0, 0.4, 0.4, 0, 0.2),
    # 7a–7b globe: studio, globe berderit, tuk label
    ("s_studio2", STUDIO, S["7a"], r(S["7c"] - S["7a"]), 8.0, 0.3, 0.05, 0.05),
    ("s_globe2", GLOBE, r(S["7a"] + 1.2), 2.6, 1.0, 0.12, 0.2, 0.6),
    ("s_globe3", GLOBE, r(S["7b"] + 0.1), 1.6, 4.0, 0.1, 0.2, 0.5),
] + [(f"s_tuk7a_{k + 1}", THUNK, r(t + 0.1), 0.45, 0.0, 0.26, 0, 0.1) for k, t in enumerate(TUK_7A)] + \
    [(f"s_tuk7b_{k + 1}", THUNK, r(t + 0.1), 0.45, 0.0, 0.2, 0, 0.1) for k, t in enumerate(TUK_7B)] + [
    # 7c call center 112: AC/ruang kantor, ketikan, bip kepala-set saat panggilan masuk
    ("s_kantor", "room-tone-office2-fs203305.mp3", S["7c"], r(S["7d"] - S["7c"]), 10.0, 0.3, 0.05, 0.05),
    ("s_ketik", "keyboard-typing-fs361639.mp3", S["7c"], r(S["7d"] - S["7c"]), 3.0, 0.14, 0.1, 0.1),
    ("s_bip", "radio-beep-fs369867.mp3", fr("7c", 16), 0.2, 0.0, 0.25, 0, 0.02),
    # 7d jalan kota sore: lalu lintas, motor lewat, klakson angkot jauh
    ("s_jalan7d", "busy-street-fs538952.mp3", S["7d"], r(S["8a"] - S["7d"]), 20.0, 0.18, 0.05, 0.05),
    ("s_motor7d", "motorcycle-pass-fs251965.mp3", r(S["7d"] + 0.6), 3.2, 2.0, 0.14, 0.3, 0.8),
    ("s_angkot", "car-horn-distant-fs553149.mp3", r(S["7d"] + 3.4), 1.2, 0.0, 0.1, 0.05, 0.3),
    # 8a–akhir ruang tamu: kipas angin, TV pelan, ruang malam; memudar di akhir
    ("s_kipas2", FAN, S["8a"], r(DUR - S["8a"]), 30.0, 0.22, 0.05, 1.6),
    ("s_malam2", MALAM, S["8a"], r(DUR - S["8a"]), 60.0, 0.28, 0.05, 1.6),
    ("s_tv2", TV, S["8a"], r(DUR - S["8a"]), 20.0, 0.05, 0.05, 1.6),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_studio1", "s_burung1", "s_kabut1", "s_sentral1", "s_burung2", "s_kabut2", "s_api3a", "s_jam3b", "s_api3b", "s_mesin", "s_api3c",
             "s_kabut3d", "s_tetes", "s_kabut3e", "s_sentral2", "s_ruang4", "s_sidang", "s_ruang5a", "s_jalan5b", "s_burung5b", "s_kios",
             "s_sentral3", "s_ruang5d", "s_pemilih", "s_mesin6a", "s_jam6b", "s_angin6c", "s_lolong", "s_malam6d", "s_jam6d", "s_sunyi6e",
             "s_studio2", "s_kantor", "s_ketik", "s_jalan7d", "s_kipas2", "s_malam2", "s_tv2"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

# salin berkas efek ke assets/sfx (library/sfx, lalu hf-base)
LIB = [os.path.join(HERE, "..", "..", "..", "..", "..", "library", p) for p in ("sfx", "hf-base/assets/sfx")]
os.makedirs(os.path.join(HERE, "assets", "sfx"), exist_ok=True)
for fl in sorted({s[1] for s in SFX}):
    tuju = os.path.join(HERE, "assets", "sfx", fl)
    if not os.path.exists(tuju):
        asal = next((os.path.join(d, fl) for d in LIB if os.path.exists(os.path.join(d, fl))), None)
        if not asal: raise SystemExit(f"efek tidak ada di library: {fl}")
        shutil.copy2(asal, tuju)
os.makedirs(os.path.join(HERE, "assets", "audio"), exist_ok=True)
if not os.path.exists(os.path.join(HERE, "assets", "audio", "narasi.wav")):
    shutil.copy2(os.path.join(HERE, "..", "audio", "narasi", "narasi.wav"), os.path.join(HERE, "assets", "audio", "narasi.wav"))

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{min(TM["durasi"], DUR)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []                                      # lajur Studio: efek yang tumpang tindih tidak berbagi lajur
for k, (sid, fl, a, d, ms, vol, fi, fo) in enumerate(SFX):
    pj = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(HERE, "assets", "sfx", fl)],
                              capture_output=True, text=True).stdout)
    if ms >= pj - 0.05: ms = 0.0                # potong-awal melewati panjang berkas → mulai dari awal
    d = min(d, pj - ms - 0.01)
    ln = next((i for i, e in enumerate(lajur) if e <= a), None)
    if ln is None: lajur.append(0); ln = len(lajur) - 1
    lajur[ln] = a + d
    audio.append(f'    <audio id="{sid}" class="clip" data-start="{r(a)}" data-duration="{r(d)}" data-media-start="{ms}" data-track-index="{11 + ln}" '
                 f'data-volume="{vol}" data-fade-in="{fi}" data-fade-out="{fo}" src="assets/sfx/{fl}"></audio>')

index = f"""<!doctype html>
<html lang="id">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Kok Cuma Tiga Angka? — Jarum Sejarah S007</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      html, body {{ margin: 0; background: #000; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #latar {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; z-index: 1; }}
      #label {{ z-index: 3; }}
      #teks {{ z-index: 4; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="24" data-width="{W}" data-height="{H}">
      <video id="latar" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0" src="assets/video/latar.mp4" muted playsinline></video>
      <div id="label" data-composition-id="label" data-composition-src="compositions/label.html" data-start="0" data-duration="{DUR}"
        data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
      <div id="teks" data-composition-id="teks" data-composition-src="compositions/teks.html" data-start="0" data-duration="{DUR}"
        data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
open(os.path.join(HERE, "index.html"), "w").write(index)
open(os.path.join(HERE, "compositions", "teks.html"), "w").write(teks)
open(os.path.join(HERE, "compositions", "label.html"), "w").write(label)
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR, "| kartu 999:", K999)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
