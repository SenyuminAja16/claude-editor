"""Rakit komposisi HyperFrames Short 006 "Kok Diteruskan Berkali-kali?" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 005).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/24).
Bahan: latar = render Blender Colab G4 (assets/video/latar.mp4) · narasi assets/audio/narasi.wav · efek suara CC0 (library/sfx).
Tanpa musik, tanpa ducking (gaya-visual.md). Teks akhir dipilih pemilik 2026-11-18: "Diteruskan berkali-kali? Cek dulu sebelum sebar."
(dua baris, huruf lebih kecil dari S005 karena panjang).

Bila pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang sebelum memeriksa `npx hyperframes history`.
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"] + 1.0, 2)            # 110,8 + 1,0 dtk frame terakhir ditahan (teks akhir ≥ 2,5 dtk; latar.mp4 diberi tpad)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…"').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]


fr = lambda shot, n: r(S[shot] + n / 24)        # n frame sesudah awal shot

# ---------------- frasa teks (2–5 kata). *kata = kata kunci (jingga). Ejaan tampil, bukan ejaan TTS. ----------------
FRASA = """Kenapa pesan di grup | *WA-mu *ditandai | *"Diteruskan *berkali-kali", | padahal cuma *pesan *biasa? |
*Gara-gara tahun *2018 | di *India. | Ketika satu *pesan *palsu | soal *penculik *anak | menyebar lewat WhatsApp. |
Isinya kira-kira begini. | *Awas, ada *penculik *anak | di daerah ini. | Pesan itu pindah | dari *grup *ke *grup. |
Dan warga mulai *curiga | pada setiap *orang *asing | yang lewat. | Satu Juli 2018, | di sebuah desa | di Maharashtra, |
lima laki-laki pendatang | dipukuli massa sampai tewas. | Mereka *bukan *penculik. | Dalam beberapa bulan, |
*puluhan *orang di India | jadi korban pesan yang sama. | Masalahnya, waktu itu | satu pesan bisa diteruskan |
ke *dua *puluh *chat *sekaligus. | Dan yang menerima *tidak *tahu. | Pesan itu tulisan | *temannya *sendiri, |
atau kiriman orang | yang *entah *siapa. | Karena itu, Juli 2018, | WhatsApp *membatasinya. | Di India, satu pesan |
cuma bisa diteruskan | ke *lima *chat sekaligus. | Awal 2019, | batas itu berlaku | untuk *semua *orang, |
termasuk di *Indonesia. | Tahun itu juga, muncul | tanda *panah *dobel | untuk pesan yang sudah | lewat *banyak *tangan. |
Dan waktu hoaks COVID | menyebar tahun 2020, | pesan bertanda itu | cuma bisa diteruskan | ke *satu *chat sekaligus. |
Tapi kamu masih bisa | meneruskannya lagi, | *satu *per *satu. | Makanya batas ini | *jarang *terasa. |
Batasnya *bukan *tembok. | Tapi *rem. | Setiap kali kamu melihat | *panah *dobel itu, | pesan itu sudah berpindah |
lewat *banyak *tangan | sebelum sampai ke kamu. | Dan hoaks penculik anak | yang sama pernah | *sampai *ke *sini. |
Akhir 2018, di *Kendal, | seorang pria dikeroyok warga | karena *dikira *penculik. | Jadi tanda itu | *bukan *berarti |
pesannya *penting. | Artinya, pesan itu | sudah lewat *banyak *tangan, | dan tidak ada yang tahu | siapa yang *pertama |
*menulisnya. | *Cek *dulu, | sebelum kamu ikut *meneruskan."""
FR = [[(t.lstrip("*"), t.startswith("*")) for t in g.split()] for g in FRASA.replace("\n", " ").split("|")]
assert sum(len(g) for g in FR) == len(KATA), (sum(len(g) for g in FR), len(KATA))

grup, i = [], 0
for g in FR:
    kata = []
    for teks, kunci in g:
        w = KATA[i]; i += 1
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
STABILO, NAVY = "#FFE66D", "#1D3557"            # gaya teks "stabilo-jakarta" (pemilik 2026-11-12), sama dengan Short 001–005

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
# tag tempat/waktu (storyboard: 2a, 3a, 3d, 5a, 5c, 5d, 5e, 7c)
SESUDAH = {"2a": "2b", "3a": "3b", "3d": "3e", "5a": "5b", "5c": "5d", "5d": "5e", "5e": "6a", "7c": "8a"}
TAGDATA = [("2a", "2018", "India"), ("3a", "2018", "Desa di India"), ("3d", "1 Jul 2018", "Maharashtra"), ("5a", "Jul 2018", "India"),
           ("5c", "Jan 2019", "Seluruh dunia"), ("5d", "2019", "Label baru"), ("5e", "Apr 2020", "Pandemi COVID-19"),
           ("7c", "Nov 2018", "Kendal, Jawa Tengah")]
TAG = [(f"tag{n + 1}", r(S[s] + 0.3), r(S[SESUDAH[s]] - S[s] - 0.45), tgl, lok) for n, (s, tgl, lok) in enumerate(TAGDATA)]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{tgl}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{html.escape(lok)}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):   # ayunan yang selesai sebelum tag naik
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')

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
    #root .akhir {{ position: absolute; left: 0; top: 400px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 88px;
      line-height: 1.1; -webkit-text-stroke: 13px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 26px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki">Kok<br><b data-var-text="hook_kunci">diteruskan<br>berkali-kali?</b></div></div>
{chr(10).join(lbl)}
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Diteruskan<br>berkali-kali?</div><div id="akhir2" class="dua" data-var-text="akhir_2">Cek dulu<br>sebelum sebar.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.05, rotation: 1, duration: 2.6, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 2.4, ease: "sine.inOut" }}, 2.6);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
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
POP, TAP, TIK = "pop_bubble.mp3", "tablet-tap-fs496456.mp3", "thumbtack-fs119798.mp3"
# 2b: HP di peta menyala makin rapat (set_C: f = f0 + (f1-f0)·√(k/45), f0 = K("2b","satu"), f1 = akhir 2b − 6)
f0_2b, f1_2b = wk("satu", dari=S["2b"]), S["3a"] - 6 / 24
PING_2B = [r(f0_2b + (f1_2b - f0_2b) * math.sqrt(k / 11) + 0.12) for k in range(12)]
# 3b: layar warga menyala satu per satu (set_B: a + 4 + i·11)
PING_3B = [fr("3b", 4 + i * 11) for i in range(4)]
# 5a: 15 benang tergulung (set_C: K("5a","Juli") + 6 + i·3, gulung 6 frame)
GULUNG_5A = [r(wk("Juli", dari=S["5a"]) + (6 + i * 3 + 4) / 24) for i in range(15)]
# 5e: 4 benang tergulung (fs − 4 + [0,3,6,9])
GULUNG_5E = [r(wk("satu", dari=S["5e"]) + (-4 + d + 4) / 24) for d in (0, 3, 6, 9)]
# 6a: ketuk arisan, kirim, kantor, kirim (set_A ketuk: sentuh = f + 3)
KETUK_6A = [fr("6a", n + 3) for n in (12, 30, 52, 72)]
# 6c: gelembung keluar corong mendarat di meja (f = a + 16 + 13i, mendarat f + 6)
TUK_6C = [fr("6c", 16 + 13 * i + 6) for i in range(5) if 16 + 13 * i < (S["7a"] - S["6c"]) * 24 + 6 and fr("6c", 16 + 13 * i + 6) < S["7a"]]
# 7a: denyut dari HP terjauh ke terdekat (berpindah → kamu)
fb, fk = wk("berpindah"), [k for k in KATA if k["mulai"] >= S["7a"] and k["kata"].strip(".,").lower() == "kamu"][-1]["selesai"]
PING_7A = [r(fb + (fk - fb) * j / 7) for j in range(8)]
# 8b: tekan lama gelembung (set_A: ketuk(a + 14, tahan=14) → sentuh a + 17)
TEKAN_8B = fr("8b", 17)

SFX = [
    # 1a–1b ruang tamu malam: kipas angin, ruang malam, TV pelan, notifikasi generik
    ("s_kipas1", FAN, 0.0, S["2a"], 3.0, 0.22, 0, 0.03),
    ("s_malam1", MALAM, 0.0, S["2a"], 5.0, 0.3, 0, 0.03),
    ("s_tv1", TV, 0.0, S["2a"], 4.0, 0.05, 0, 0.03),
    ("s_notif", POP, 0.32, 0.3, 0.0, 0.5, 0, 0.05),
    # 2a–2b meja diorama: studio sunyi, globe berderit, ping makin rapat
    ("s_studio1", STUDIO, S["2a"], r(S["3a"] - S["2a"]), 3.0, 0.3, 0.05, 0.05),
    ("s_globe1", "metal-creak-fs552026.mp3", r(S["2a"] + 0.2), 2.4, 1.0, 0.12, 0.2, 0.6),
] + [(f"s_ping2b_{i + 1}", POP, t, 0.3, 0.0, r(0.16 + 0.015 * i), 0, 0.05) for i, t in enumerate(PING_2B)] + [
    # 3a–3c pasar ramai: tawar-menawar, ayam, motor lewat; 3b ping HP warga; 3c pasar meredam
    ("s_pasar1", "crowd-square-fs640625.mp3", S["3a"], r(S["3c"] - S["3a"]), 4.0, 0.3, 0.05, 0.05),
    ("s_ayam", "chicken-cluck-fs155145.mp3", r(S["3a"] + 0.9), 1.8, 1.8, 0.16, 0.05, 0.3),
    ("s_motor", "motorcycle-pass-fs251965.mp3", r(S["3a"] + 1.6), 3.2, 2.0, 0.14, 0.3, 0.8),
    ("s_notif_pedagang", POP, r(S["3a"] + 0.2), 0.3, 0.0, 0.35, 0, 0.05),
] + [(f"s_ping3b_{i + 1}", POP, t, 0.3, 0.0, 0.3, 0, 0.05) for i, t in enumerate(PING_3B)] + [
    ("s_pasar2", "crowd-square-fs640625.mp3", S["3c"], r(S["3d"] - S["3c"]), 11.0, 0.12, 0.05, 0.6),
    # 3d: suara pasar hilang, langkah di tanah, angin berdebu · 3e: angin pelan, terpal berkibar
    ("s_angin3d", "wind-gusty-fs454369.mp3", S["3d"], r(S["3e"] - S["3d"]), 2.0, 0.2, 0.05, 0.05),
    ("s_langkah", "steps_gravel02.mp3", r(S["3d"] + 0.3), r(S["3e"] - S["3d"] - 0.5), 2.0, 0.26, 0.3, 0.6),
    ("s_angin3e", "wind-gusty-fs454369.mp3", S["3e"], r(S["3f"] - S["3e"]), 12.0, 0.14, 0.05, 0.05),
    ("s_terpal", "fabric-flap-fs57278.mp3", S["3e"], r(S["3f"] - S["3e"]), 3.0, 0.16, 0.05, 0.05),
    # 3f–5e meja diorama: studio sunyi (hening 1 dtk di akhir 3f = tanpa efek momen)
    ("s_studio2", STUDIO, S["3f"], r(S["6a"] - S["3f"]), 8.0, 0.28, 0.05, 0.05),
    # 4a: benang melesat (tsss) + ping bertumpuk
    ("s_tsss1", "steam-hiss-fs269667.mp3", r(wk("diteruskan", dari=S["4a"]) - 0.05), 0.55, 0.1, 0.1, 0.05, 0.25),
    ("s_tsss2", "whoosh4.mp3", r(wk("chat", dari=S["4a"]) - 0.25), 0.8, 2.6, 0.22, 0.05, 0.3),
] + [(f"s_ping4a_{i + 1}", POP, r(wk("diteruskan", dari=S["4a"]) + 0.33 + i * 0.05), 0.3, 0.0, 0.18, 0, 0.05) for i in range(4)] + \
    [(f"s_ping4b_{i + 1}", POP, r(wk("chat", dari=S["4a"]) + 0.3 + i * 0.06), 0.3, 0.0, 0.16, 0, 0.05) for i in range(6)] + [
    # 4b: dengung lampu, sunyi
    ("s_dengung", "vending-hum-fs261136.mp3", S["4b"], r(S["5a"] - S["4b"]), 2.0, 0.07, 0.3, 0.3),
] + [(f"s_klik5a_{i + 1}", TIK, t, 0.3, 0.25, 0.26, 0, 0.08) for i, t in enumerate(GULUNG_5A)] + [
    # 5b: label "5" berkedut (ketukan pelan) · 5c: globe berderit, ping kecil · 5d: kartu dibalik
    ("s_ketuk5b", "thunk.mp3", r(wk("lima", dari=S["5b"]) - 0.08), 0.45, 0.0, 0.3, 0, 0.1),
    ("s_globe2", "metal-creak-fs552026.mp3", r(S["5c"] + 0.2), 3.0, 4.0, 0.12, 0.2, 0.8),
] + [(f"s_ping5c_{i + 1}", POP, r(wk("batas", dari=S["5c"]) + i * 0.32), 0.3, 0.0, 0.14, 0, 0.05) for i in range(6)] + [
    ("s_ping5c_id", POP, r(wk("Indonesia", dari=S["5c"]) + 0.1), 0.3, 0.0, 0.3, 0, 0.05),
    ("s_kartu", "page-turn-fs136778.mp3", r(wk("panah", dari=S["5d"]) - 0.2), 0.9, 0.5, 0.42, 0, 0.2),
    # 5e: detak jam meja, klik benang tergulung
    ("s_jam5e", "clock-tick-fs154906.mp3", S["5e"], r(S["6a"] - S["5e"]), 1.0, 0.22, 0.1, 0.1),
] + [(f"s_klik5e_{i + 1}", TIK, t, 0.3, 0.25, 0.3, 0, 0.08) for i, t in enumerate(GULUNG_5E)] + [
    # 6a–6b ruang tamu: ketukan jempol, swoosh kirim (generik), kipas angin
    ("s_kipas2", FAN, S["6a"], r(S["6c"] - S["6a"]), 15.0, 0.22, 0.05, 0.05),
    ("s_malam2", MALAM, S["6a"], r(S["6c"] - S["6a"]), 30.0, 0.28, 0.05, 0.05),
] + [(f"s_ketuk6a_{i + 1}", TAP, r(t - 0.03), 0.3, 0.0, 0.4, 0, 0.05) for i, t in enumerate(KETUK_6A)] + \
    [(f"s_kirim{i + 1}", "whoosh3.mp3", r(KETUK_6A[k] + 0.05), 0.55, 1.2, 0.12, 0.05, 0.3) for i, k in enumerate((1, 3))] + [
    # 6c corong: studio, kertas berdesir masuk corong, tuk… tuk…
    ("s_studio3", STUDIO, S["6c"], r(S["7c"] - S["6c"]), 40.0, 0.28, 0.05, 0.05),
    ("s_desir", "paper-rustle-fs171325.mp3", r(S["6c"] + 0.05), 1.1, 2.0, 0.3, 0.05, 0.4),
] + [(f"s_tuk{i + 1}", "thunk.mp3", r(t - 0.03), 0.45, 0.0, 0.26, 0, 0.1) for i, t in enumerate(TUK_6C)] + \
    [(f"s_ping7a_{i + 1}", POP, t, 0.3, 0.0, r(0.06 + 0.03 * i), 0, 0.05) for i, t in enumerate(PING_7A)] + [
    ("s_globe3", "metal-creak-fs552026.mp3", r(S["7b"] + 0.15), 2.4, 6.0, 0.12, 0.2, 0.6),
    # 7c Kendal sore: ayam jauh, motor lewat, riuh jauh teredam, anjing jauh
    ("s_kampung", "night-street-crowd-fs76377.mp3", S["7c"], r(S["8a"] - S["7c"]), 20.0, 0.12, 0.05, 0.05),
    ("s_kokok", "rooster-village-fs627335.mp3", r(S["7c"] + 0.4), 3.0, 16.3, 0.14, 0.05, 0.6),
    ("s_motor2", "motorcycle-pass-fs251965.mp3", r(S["7c"] + 1.8), 3.0, 2.5, 0.12, 0.3, 0.8),
    ("s_anjing", "dog-bark-far-fs440865.mp3", r(S["7c"] + 3.3), 1.6, 2.0, 0.08, 0.05, 0.4),
    # 8a–akhir ruang tamu: kipas angin, TV pelan, detak jam (8b), tekan lama layar; memudar di akhir
    ("s_kipas3", FAN, S["8a"], r(DUR - S["8a"]), 30.0, 0.22, 0.05, 1.6),
    ("s_malam3", MALAM, S["8a"], r(DUR - S["8a"]), 60.0, 0.28, 0.05, 1.6),
    ("s_tv3", TV, S["8a"], r(DUR - S["8a"]), 20.0, 0.05, 0.05, 1.6),
    ("s_jam8b", "clock-tick-fs154906.mp3", S["8b"], r(S["8c"] - S["8b"]), 3.0, 0.24, 0.2, 0.3),
    ("s_tekan", TAP, r(TEKAN_8B - 0.03), 0.3, 0.0, 0.35, 0, 0.05),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_studio1", "s_pasar1", "s_angin3d", "s_angin3e", "s_studio2", "s_kipas2", "s_malam2", "s_studio3", "s_kampung", "s_kipas3",
             "s_malam3", "s_tv3"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{min(TM["durasi"], DUR)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []                                      # lajur Studio: efek yang tumpang tindih tidak berbagi lajur
for k, (sid, fl, a, d, ms, vol, fi, fo) in enumerate(SFX):
    pj = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(HERE, "assets", "sfx", fl)],
                              capture_output=True, text=True).stdout)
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
    <title>Kok Diteruskan Berkali-kali? — Jarum Sejarah S006</title>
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
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
