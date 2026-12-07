"""Rakit komposisi HyperFrames Short 010 "Tanpa Mesin di Atas Jawa" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 009).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/30).
Bahan: latar = render Blender Colab G4 30 fps (assets/video/latar.mp4, tools/sambung_latar.py) · narasi assets/audio/narasi.wav ·
efek suara CC0 (library/sfx). Tanpa musik, tanpa ducking (gaya-visual.md). Tes A "peristiwa dulu" (uji-hook.md): judul JUNI · 1982
+ mesin padam di dtk 0. Sensitivitas: BA9 tanpa korban; tanpa logo maskapai.

Bila pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang sebelum memeriksa `npx hyperframes history`.
Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil, math

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
FPS = PLAN.get("fps", 30)
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"], 2)                  # 120,2 = narasi 118,1 + ±2 dtk frame akhir (sudah di latar.mp4)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
PENUTUP = None                                   # diisi sesudah wk() didefinisikan
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…":').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]


fr = lambda shot, n: r(S[shot] + n / FPS)
PENUTUP = round(wk("dan", dari=S["8b"] + 3) - 0.05, 2)   # teks penutup di atas mulai bersama "dan meleleh"       # n frame sesudah awal shot (frame a di set_*.py = awal shot)

# ---------------- frasa teks (2–5 kata). *kata = kata kunci (jingga). Ejaan tampil, bukan ejaan TTS.
# "~" = kata TTS yang digabung ke kata sebelumnya (mis. "sembilan belas delapan puluh dua" → "1982").
FRASA = """Tahun *1982, ~ ~ ~ ~ | *keempat *mesin | sebuah jumbo jet | *mati di atas | Jawa Barat. |
Gara-gara itu, | sekarang bandara | bisa *ditutup | begitu *abu *gunung | mendekat. |
September lalu, | abu *Anak *Krakatau | menutup *Soekarno-Hatta. |
Padahal gunungnya | ada di | *tengah *laut. |
Tapi kenapa | *abu *yang *jauh | berbahaya? |
Juni *1982, ~ ~ ~ ~ | pesawat British Airways | *terbang *tinggi | di atas Jawa, | menuju Australia. |
Tak ada | yang memberi tahu kru, | Gunung *Galunggung | *sedang *meletus. |
Sampai muncul | *bau *listrik. |
*Asap *tipis | masuk ke kokpit. |
Mesinnya *berpendar | dari dalam. |
Lalu mesinnya mati, | *satu *per *satu. |
Kaptennya mengumumkan | ke kabin. |
Katanya, | kita punya | *sedikit *masalah. |
*Keempat *mesin *mati. |
Pesawat raksasa itu | meluncur turun | seperti *pesawat *layang. |
Padahal gunungnya | sekitar *150 ~ ~ *kilometer | jauhnya. |
Masalahnya, | awan abu itu | *tak *terlihat, | bahkan oleh | *radar pesawat. |
Dan abu gunung | sebenarnya | *serpihan *kaca. |
Mesin jet | *lebih *panas | dari titik leleh kaca. |
Jadi di dalam mesin, | abu itu *meleleh, | lalu menempel | dan *menyumbat. |
Mesinnya baru | *hidup *lagi | karena pesawat | yang terus turun | akhirnya *keluar | *dari *awan *abu. |
Pesawatnya *selamat | mendarat di Jakarta. |
*Tiga *minggu *kemudian, | pesawat Singapore Airlines | *kena *juga. |
*Dua *mesinnya | *mati. |
Sejak itu | dunia tahu, | abu bisa menyebabkan | *kecelakaan *besar. |
Karena itu, | badan penerbangan dunia | membuat *aturan *baru | tahun *1987. ~ ~ ~ ~ |
Letusan harus | *dilaporkan, | pilot *diperingatkan, | dan jalur udara | yang kena abu | *ditutup. |
Makanya sekarang, | setiap kali gunung | di Indonesia meletus, | *PVMBG ~ ~ ~ ~ mengirim | peringatan | untuk penerbangan. |
Pusat pengawas abu | di *Darwin, | Australia, | menghitung | *ke *mana *abunya *terbang. |
Lalu Kemenhub | memutuskan, | bandara mana | yang *ditutup. |
Jadi bandara ditutup | *bukan *karena | *gunungnya *dekat. |
Tapi karena | abunya bisa | *terbang *jauh, | *tak *terlihat *radar, | dan *meleleh | di dalam mesin."""

FR = [[(t.lstrip("*"), t.startswith("*")) for t in g.split() if t not in (",",)] for g in FRASA.replace("\n", " ").split("|")]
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
# tag tempat/waktu (storyboard: 2a, 3b, 3c, 4f, 5a, 6a, 7a, 7c, 7d) — tag hidup sampai shot SESUDAH dimulai
SESUDAH = {"2a": "2b", "3b": "3c", "3c": "3d", "4f": "5a", "5a": "5c", "6a": "6b", "7a": "7b", "7c": "7d", "7d": "8a"}
TAGDATA = [("2a", "6 Sep 2026", "Soekarno-Hatta", 0.3), ("3b", "24 Jun 1982", "Di atas Jawa", 0.3), ("3c", "24 Jun 1982", "Gunung Galunggung", 0.2),
           ("4f", "Malam itu", "Jakarta", 0.15), ("5a", "13 Jul 1982", "Di atas Jawa", 0.2), ("6a", "1987", "Montreal", 0.3),
           ("7a", "Sekarang", "Indonesia", 0.25), ("7c", "Sekarang", "Darwin, Australia", 0.25), ("7d", "Kemenhub", "Jakarta", 0.2)]
TAG = [(f"tag{n + 1}", r(S[s] + t0), r(S[SESUDAH[s]] - S[s] - t0 - 0.15), tgl, lok) for n, (s, tgl, lok, t0) in enumerate(TAGDATA)]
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

# 3k angka jarak ±150 km (muncul di kata "seratus", diorama Galunggung → pesawat)
JRK_A = r(wk("seratus", dari=S["3k"] - 1.5) - 0.1); JRK_B = r(S["4a"] - 0.1)
# 4c kartu suhu: mesin jet ±1.400 °C (kata "panas") vs titik leleh kaca ±1.100 °C (kata "leleh")
SUHU_A = r(S["4c"] + 0.05); SUHU_B = r(S["4d"] + 1.4)      # bertahan ke awal 4d ("meleleh") supaya ±1.100 °C terbaca
SUHU_M = r(max(SUHU_A + 0.3, wk("panas", dari=S["4c"] - 1.0) - 0.05)); SUHU_K = r(max(SUHU_M + 0.4, wk("leleh", dari=S["4c"] - 1.0) - 0.05))

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 200px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 120px; line-height: 1.0; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ display: block; color: {KUNING}; font-size: 190px; margin-top: 10px; }}
    #root .tag {{ position: absolute; left: 124px; top: 0; width: 840px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 840px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .jarak {{ position: absolute; left: 0; top: 300px; width: {W}px; text-align: center; overflow: visible; }}
    #root .jarak .angka {{ font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 170px; line-height: 1.0; color: {KUNING};
      -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .jarak .ket {{ margin-top: 14px; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 56px; color: #ffffff;
      -webkit-text-stroke: 10px #17181c; paint-order: stroke fill; }}
    #root .suhu {{ position: absolute; left: 130px; top: 330px; width: 820px; height: 470px; overflow: visible; }}
    #root .suhu .papan {{ position: absolute; inset: 0; background: rgba(14, 18, 26, 0.88); border-radius: 30px; box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45); }}
    #root .suhu .baris {{ position: absolute; left: 56px; right: 56px; }}
    #root .suhu .nama {{ font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 44px; color: #dfe5ee; }}
    #root .suhu .nilai {{ position: absolute; right: 0; top: 0; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 50px; }}
    #root .suhu .rel {{ margin-top: 16px; height: 46px; border-radius: 23px; background: rgba(255, 255, 255, 0.1); overflow: hidden; }}
    #root .suhu .isi {{ height: 46px; border-radius: 23px; transform-origin: 0 50%; }}
    #root .akhir {{ position: absolute; left: 0; top: 230px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 84px;
      line-height: 1.1; -webkit-text-stroke: 13px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 26px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki"><span data-var-text="hook_bulan">JUNI</span><b data-var-text="hook_tahun">1982</b></div></div>
{chr(10).join(lbl)}
    <div id="jarak" class="jarak clip" data-start="{JRK_A}" data-duration="{r(JRK_B - JRK_A)}" data-track-index="3"><div id="jaraki">
      <div class="angka" data-var-text="jarak_angka">±150 km</div><div class="ket" data-var-text="jarak_ket">dari Gunung Galunggung</div></div></div>
    <div id="suhu" class="suhu clip" data-start="{SUHU_A}" data-duration="{r(SUHU_B - SUHU_A)}" data-track-index="4"><div id="suhui" class="papan">
      <div class="baris" style="top: 70px;"><div class="nama" data-var-text="suhu_mesin">Mesin jet</div><div id="suhumv" class="nilai" style="color: #ff8a2a;">±1.400 °C</div>
        <div class="rel"><div id="suhumb" class="isi" style="width: 100%; background: linear-gradient(90deg, #ffb347, #ff5a1f);"></div></div></div>
      <div class="baris" style="top: 260px;"><div class="nama" data-var-text="suhu_kaca">Kaca meleleh</div><div id="suhukv" class="nilai" style="color: #bfe3ff;">±1.100 °C</div>
        <div class="rel"><div id="suhukb" class="isi" style="width: 78.6%; background: linear-gradient(90deg, #e8f4ff, #8cc8ff);"></div></div></div>
    </div></div>
    <div id="akhir" class="akhir clip" data-start="{PENUTUP}" data-duration="{r(DUR - PENUTUP)}" data-track-index="6">
      <div id="akhir1" data-var-text="akhir_1">Bukan gunungnya,</div><div id="akhir2" class="dua" data-var-text="akhir_2">tapi abunya.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1.25, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power3.out" }}, 0);
    tl.to("#hooki", {{ scale: 1.06, duration: 4.6, ease: "sine.inOut" }}, 0.25);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#jaraki", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)" }}, {JRK_A});
    tl.to("#jaraki", {{ opacity: 0, y: -30, duration: 0.18, ease: "power2.in" }}, {r(JRK_B - 0.2)});
    tl.fromTo("#suhui", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power3.out" }}, {SUHU_A});
    tl.fromTo("#suhumb", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power2.out" }}, {SUHU_M});
    tl.fromTo("#suhumv", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {SUHU_M});
    tl.fromTo("#suhukb", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.55, ease: "power2.out" }}, {SUHU_K});
    tl.fromTo("#suhukv", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {SUHU_K});
    tl.to("#suhui", {{ opacity: 0, duration: 0.15 }}, {r(SUHU_B - 0.17)});
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {PENUTUP});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(PENUTUP + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx + hf-base) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# id berawalan "a_" = suasana tempat (masuk J-cut sebelum gambarnya). Waktu aksi = frame di ../3d/set_*.py (frame a = awal shot).
URUT = [s["id"] for s in PLAN["shots"]]
UJUNG = lambda sh: S[URUT[URUT.index(sh) + 1]] if URUT.index(sh) + 1 < len(URUT) else DUR
NF = lambda sh: int(round((UJUNG(sh) - S[sh]) * FPS))
SPAN = lambda sh: r(UJUNG(sh) - S[sh])
MESIN, ANGIN, ANGIN2, DESIS = "low-rumble-fs638914.mp3", "wind-howl-fs331527.mp3", "wind-gusty-fs454369.mp3", "gas-hiss-fs575261.mp3"
JET, TERMINAL, GUMAM, OMBAK = "plane-landing-fs383068.mp3", "airport-terminal-fs680664.mp3", "airport-crowd-light-fs453712.mp3", "ocean-waves-fs164767.mp3"
GEMPA, JANGKRIK, DENTUM, CAMAR = "earthquake-fs529244.mp3", "crickets-night-fs451946.mp3", "distant-boom-fs142598.mp3", "harbour-gulls-fs208074.mp3"
KULKAS, AC, KLIK, THUNK, WHOOSH, POP = "fridge-hum-fs426885.mp3", "vending-hum-fs261136.mp3", "light-switch-fs390327.mp3", "thunk.mp3", "whoosh1.mp3", "pop_bubble.mp3"
ALARM, BIP, RADIO, RADAR = "klaxon-short-fs514980.mp3", "beep-warning-fs467882.mp3", "radio-beep-fs369867.mp3", "scanner-beep-fs331358.mp3"
API, UAP, KACA, KANTOR, JAM = "fire-crackling-fs181563.mp3", "steam-hiss-fs269667.mp3", "glass-shatter-fall-fs336425.mp3", "room-tone-office2-fs203305.mp3", "clock-tick-fs154906.mp3"
PALU, STEMPEL, TELEPON, SERVER = "gavel-fs618138.mp3", "rubber-stamp-fs448474.mp3", "phone-ring-old-fs275163.mp3", "server-room-fs536529.mp3"
KETIK, SPIDOL, BURUNG, SIRENE, DING = "keyboard-typing-fs361639.mp3", "marker-writing-fs153143.mp3", "birds-morning-fs117660.mp3", "siren-distant-fs635740.mp3", "elevator-ding-fs119448.mp3"


def kokpit(sh, mesin=True, v=1.0):
    out = [(f"a_kokpit{sh}", KULKAS, S[sh], SPAN(sh), 2.0, r(0.06 * v), 0.05, 0.05)]
    if mesin: out.append((f"a_mesin{sh}", MESIN, S[sh], SPAN(sh), 3.0, r(0.22 * v), 0.05, 0.05))
    else: out.append((f"a_angin{sh}", ANGIN, S[sh], SPAN(sh), 5.0, r(0.09 * v), 0.05, 0.05))
    return out


def langit(sh, ms=0.0, mesin=0.25, angin=0.12, dari=None, ke=None):
    a = S[sh] if dari is None else dari; d = r((UJUNG(sh) if ke is None else ke) - a)
    out = [(f"a_angin{sh}", ANGIN, a, d, ms, angin, 0.05, 0.05)]
    if mesin: out.append((f"a_mesin{sh}", MESIN, a, d, ms + 1.0, mesin, 0.05, 0.05))
    return out


# 1a: keempat mesin padam berurutan di kata "keempat · mesin · jet · mati" (set_A: mati[i] + 2 → kipas melambat)
PADAM1A = [wk(w, dari=0) for w in ("keempat", "mesin", "jet", "mati")]
# 3g: jarum turun satu per satu (set_E: f0 = kata "mati", langkah = max(10, (b − f0 − 6) // 4))
F0_3G = wk("mati", dari=S["3g"] - 0.3); L3G = max(10, (NF("3g") - int(round((F0_3G - S["3g"]) * FPS)) - 6) // 4) / FPS
PADAM3G = [r(F0_3G + i * L3G) for i in range(4)]
# 4e: mesin menyala lagi (set_A: kata keluar, awan +4 frame, dari, akhirnya)
NYALA4E = sorted([wk("keluar", dari=S["4e"] - 0.3), wk("awan", dari=S["4e"] - 0.3) + 4 / FPS, wk("dari", dari=S["4e"] - 0.3), wk("akhirnya", dari=S["4e"] - 0.3)])
F5B = wk("mati", dari=S["5b"] - 0.3); PADAM5B = [r(F5B - 10 / FPS), r(F5B + 2 / FPS)]
T_PALU = wk("tahun", dari=S["6a"] - 0.3); T_CAP = r(wk("aturan", dari=S["6a"] - 0.3) + 12 / FPS)
T_TEL = r(wk("ditutup", dari=S["7d"] - 0.3) - 20 / FPS)
T_MASKER = wk("masalah", dari=S["3i"] - 0.3)
T_DARAT = wk("mendarat", dari=S["4f"] - 0.3)
KILAT2B = [fr("2b", 25), wk("tengah", dari=S["2b"] - 0.3), fr("2b", 110)]
KILAT3C = [fr("3c", 18), wk("meletus", dari=S["3c"] - 0.3)]

SFX = [
    # 1a mesin tersendat & padam satu per satu SEJAK DTK 0 (Tes A); angin tinggi; desis abu
    ("a_angin1a", ANGIN, 0.0, SPAN("1a"), 0.0, 0.14, 0, 0.05),
    ("a_mesin1a", MESIN, 0.0, r(PADAM1A[-1] + 0.8), 0.0, 0.32, 0, 0.8),
    ("a_desis1a", DESIS, 0.0, SPAN("1a"), 2.0, 0.05, 0, 0.1),
] + [(f"s_padam1a_{k + 1}", THUNK, r(t + 0.08), 0.45, 0.0, r(0.3 - 0.03 * k), 0, 0.15) for k, t in enumerate(PADAM1A)] + [
    # 2a ruang tunggu Soekarno-Hatta: riuh terminal, ding pengumuman, papan berganti
    ("a_terminal2a", TERMINAL, S["2a"], SPAN("2a"), 4.0, 0.22, 0.05, 0.05),
    ("a_gumam2a", GUMAM, S["2a"], SPAN("2a"), 8.0, 0.1, 0.05, 0.05),
    ("s_ding2a", DING, r(S["2a"] + 0.3), 1.5, 0.0, 0.12, 0, 0.4),
    ("s_papan2a", "telegraph-clicks-studio.mp3", r(wk("ditutup", dari=S["2a"] - 0.3)), 1.4, 0.0, 0.1, 0.05, 0.3),
    # 2b Selat Sunda: ombak, angin, gemuruh letusan, dentum kilat, camar
    ("a_ombak2b", OMBAK, S["2b"], SPAN("2b"), 3.0, 0.24, 0.05, 0.05),
    ("a_angin2b", ANGIN2, S["2b"], SPAN("2b"), 2.0, 0.1, 0.05, 0.05),
    ("a_gemuruh2b", GEMPA, S["2b"], SPAN("2b"), 0.0, 0.26, 0.05, 0.4),
    ("s_camar2b", CAMAR, r(S["2b"] + 0.5), 3.0, 6.0, 0.05, 0.3, 0.6),
] + [(f"s_kilat2b_{k + 1}", DENTUM, r(t + 0.15), 2.2, 0.0, 0.22, 0, 0.6) for k, t in enumerate(KILAT2B)] + [
    # 3a jendela terminal: riuh teredam, desis halus abu di kaca
    ("a_terminal3a", TERMINAL, S["3a"], SPAN("3a"), 20.0, 0.1, 0.05, 0.05),
    ("a_desis3a", DESIS, S["3a"], SPAN("3a"), 6.0, 0.05, 0.05, 0.05),
] + langit("3b", ms=4.0) + [
    # 3c Galunggung malam: gemuruh, jangkrik (terputus saat meletus), dentum kilat
    ("a_gemuruh3c", GEMPA, S["3c"], SPAN("3c"), 2.0, 0.3, 0.05, 0.1),
    ("a_jangkrik3c", JANGKRIK, S["3c"], r(KILAT3C[-1] - S["3c"]), 5.0, 0.1, 0.05, 0.1),
] + [(f"s_kilat3c_{k + 1}", DENTUM, r(t + 0.1), 2.0, 0.0, 0.26, 0, 0.5) for k, t in enumerate(KILAT3C)] + kokpit("3d") + kokpit("3e") + [
    ("s_desis3e", DESIS, S["3e"], SPAN("3e"), 10.0, 0.12, 0.3, 0.1),
    # 3f jendela kabin: mesin bergetar aneh + desis uap tipis
    ("a_mesin3f", MESIN, S["3f"], SPAN("3f"), 8.0, 0.26, 0.05, 0.05),
    ("s_aneh3f", UAP, r(S["3f"] + 0.2), 1.8, 0.0, 0.06, 0.3, 0.4),
] + kokpit("3g") + [(f"s_padam3g_{k + 1}", THUNK, r(t + 0.05), 0.45, 0.0, 0.28, 0, 0.15) for k, t in enumerate(PADAM3G)] + [
    ("s_alarm3g", ALARM, r(PADAM3G[0] + 5 / FPS), 1.9, 0.0, 0.1, 0, 0.3),
] + kokpit("3h", mesin=False) + [
    ("s_mik3h", KLIK, r(S["3h"] + 0.2), 0.3, 0.0, 0.3, 0, 0.06),
    ("s_bip3h", BIP, r(S["3h"] + 0.9), 1.0, 0.0, 0.05, 0, 0.3),
    # 3i kabin tanpa mesin: angin, masker jatuh pop
    ("a_angin3i", ANGIN, S["3i"], SPAN("3i"), 9.0, 0.1, 0.05, 0.05),
] + [(f"s_masker3i_{k + 1}", POP, r(T_MASKER + 0.05 + 0.09 * k), 0.3, 0.0, 0.1, 0, 0.08) for k in range(5)] + [
    # 3j pesawat layang: hanya angin panjang
    ("a_angin3j", ANGIN, S["3j"], SPAN("3j"), 14.0, 0.22, 0.05, 0.05),
    # 3k diorama: studio sunyi, jam
    ("a_studio3k", KANTOR, S["3k"], SPAN("3k"), 3.0, 0.14, 0.05, 0.05),
    ("a_jam3k", JAM, S["3k"], SPAN("3k"), 2.0, 0.08, 0.05, 0.05),
] + kokpit("4a", mesin=False) + [
    ("s_radar4a", RADAR, r(S["4a"] + 0.3), r(SPAN("4a") - 0.4), 0.0, 0.05, 0.05, 0.2),
    ("s_desis4a", DESIS, S["4a"], SPAN("4a"), 14.0, 0.06, 0.1, 0.1),
    # 4b makro abu: gemerincing kaca halus
    ("a_dengung4b", MESIN, S["4b"], SPAN("4b"), 20.0, 0.1, 0.05, 0.05),
    ("s_kaca4b", KACA, r(S["4b"] + 0.4), 2.0, 0.6, 0.05, 0.2, 0.5),
    # 4c ruang bakar: deru api
    ("a_api4c", API, S["4c"], SPAN("4c"), 2.0, 0.16, 0.05, 0.05),
    ("a_mesin4c", MESIN, S["4c"], SPAN("4c"), 24.0, 0.22, 0.05, 0.05),
    # 4d meleleh: desis, tetes, menyumbat
    ("a_api4d", API, S["4d"], SPAN("4d"), 8.0, 0.1, 0.05, 0.4),
    ("s_uap4d", UAP, r(wk("meleleh", dari=S["4d"] - 0.3)), 2.0, 0.0, 0.12, 0.05, 0.4),
    ("s_sumbat4d", THUNK, r(wk("menyumbat", dari=S["4d"] - 0.3) + 0.2), 0.45, 0.0, 0.22, 0, 0.15),
    # 4e keluar dari awan abu: angin, mesin menyala satu per satu (whoosh), dengung kembali
    ("a_angin4e", ANGIN, S["4e"], SPAN("4e"), 18.0, 0.14, 0.05, 0.05),
    ("s_mesin4e", MESIN, r(NYALA4E[0]), r(UJUNG("4e") - NYALA4E[0]), 30.0, 0.26, 0.8, 0.05),
] + [(f"s_nyala4e_{k + 1}", WHOOSH, r(t), 1.0, 0.0, 0.2, 0, 0.3) for k, t in enumerate(NYALA4E)] + [
    # 4f Jakarta: deru pendaratan, sirene jauh, roda menyentuh
    ("a_jet4f", JET, S["4f"], SPAN("4f"), 20.0, 0.3, 0.05, 0.05),
    ("a_sirene4f", SIRENE, S["4f"], SPAN("4f"), 5.0, 0.07, 0.05, 0.05),
    ("s_roda4f", THUNK, r(T_DARAT + 0.15), 0.45, 0.0, 0.26, 0, 0.15),
] + langit("5a", ms=8.0) + langit("5b", ms=12.0, dari=S["5b"]) + [
    (f"s_padam5b_{k + 1}", THUNK, t, 0.45, 0.0, 0.28, 0, 0.15) for k, t in enumerate(PADAM5B)] + [
    # 5c hanggar: dengung ruang besar, bor, logam berderit
    ("a_hanggar5c", MESIN, S["5c"], SPAN("5c"), 34.0, 0.14, 0.05, 0.05),
    ("s_bor5c", "drill-screw-fs244242.mp3", r(S["5c"] + 0.6), 1.4, 0.0, 0.1, 0.05, 0.3),
    ("s_logam5c", "metal-creak-fs552026.mp3", r(S["5c"] + 2.2), 1.6, 0.0, 0.08, 0.1, 0.4),
    # 6a sidang Montreal: riuh pelan, palu, stempel
    ("a_riuh6a", "crowd-square-fs640625.mp3", S["6a"], SPAN("6a"), 6.0, 0.06, 0.05, 0.05),
    ("a_ruang6a", KANTOR, S["6a"], SPAN("6a"), 12.0, 0.12, 0.05, 0.05),
    ("s_palu6a", PALU, r(T_PALU), 1.2, 0.0, 0.4, 0, 0.3),
    ("s_cap6a", STEMPEL, r(T_CAP - 0.05), 0.8, 0.0, 0.3, 0, 0.2),
    # 6b pos pengamat 1987: angin, radio berderak
    ("a_angin6b", ANGIN2, S["6b"], SPAN("6b"), 10.0, 0.08, 0.05, 0.05),
    ("a_radio6b", "crt-tv-buzz-fs637870.mp3", S["6b"], SPAN("6b"), 2.0, 0.04, 0.05, 0.05),
    ("s_radio6b", RADIO, r(S["6b"] + 0.3), 0.3, 0.0, 0.08, 0, 0.1),
] + kokpit("6c") + [
    ("s_radio6c", RADIO, r(S["6c"] + 0.4), 0.3, 0.0, 0.07, 0, 0.1),
    # 6d diorama jalur: spidol menggores
    ("a_studio6d", KANTOR, S["6d"], SPAN("6d"), 20.0, 0.12, 0.05, 0.05),
    ("s_spidol6d", SPIDOL, r(S["6d"] + 0.3), 1.6, 0.0, 0.12, 0.05, 0.3),
    # 7a letusan siang: gemuruh, burung, angin
    ("a_gemuruh7a", GEMPA, S["7a"], SPAN("7a"), 4.0, 0.2, 0.05, 0.3),
    ("a_burung7a", BURUNG, S["7a"], SPAN("7a"), 2.0, 0.12, 0.05, 0.05),
    ("a_angin7a", ANGIN2, S["7a"], SPAN("7a"), 14.0, 0.06, 0.05, 0.05),
    # 7b pos PVMBG: ketikan, ruang, bunyi kirim
    ("a_ruang7b", KANTOR, S["7b"], SPAN("7b"), 30.0, 0.12, 0.05, 0.05),
    ("s_ketik7b", KETIK, r(S["7b"] + 0.2), r(wk("peringatan", dari=S["7b"] - 0.3) - S["7b"] - 0.2), 2.0, 0.1, 0.05, 0.1),
    ("s_kirim7b", DING, r(wk("peringatan", dari=S["7b"] - 0.3)), 1.2, 0.0, 0.1, 0, 0.4),
    # 7c Darwin: dengung server, klik tetikus
    ("a_server7c", SERVER, S["7c"], SPAN("7c"), 4.0, 0.14, 0.05, 0.05),
] + [(f"s_klik7c_{k + 1}", KLIK, r(S["7c"] + 0.8 + 1.1 * k), 0.25, 0.0, 0.12, 0, 0.06) for k in range(3)] + [
    # 7d Kemenhub: AC, ruang, telepon berdering lalu diangkat
    ("a_ac7d", AC, S["7d"], SPAN("7d"), 6.0, 0.07, 0.05, 0.05),
    ("a_ruang7d", KANTOR, S["7d"], SPAN("7d"), 40.0, 0.12, 0.05, 0.05),
    ("s_telepon7d", TELEPON, r(S["7d"] + 0.15), r(T_TEL - S["7d"] - 0.1), 0.0, 0.1, 0.05, 0.1),
    ("s_gagang7d", KLIK, r(T_TEL + 0.1), 0.3, 0.0, 0.25, 0, 0.06),
    # 8a ruang tunggu lagi: riuh pelan
    ("a_terminal8a", TERMINAL, S["8a"], SPAN("8a"), 30.0, 0.16, 0.05, 0.05),
    ("a_gumam8a", GUMAM, S["8a"], SPAN("8a"), 40.0, 0.08, 0.05, 0.05),
    # 8b gema 1a: angin, desis abu, mesin berpendar → memudar ke sunyi
    ("a_angin8b", ANGIN, S["8b"], SPAN("8b"), 24.0, 0.13, 0.05, 1.6),
    ("a_mesin8b", MESIN, S["8b"], SPAN("8b"), 40.0, 0.24, 0.05, 1.6),
    ("s_desis8b", DESIS, r(wk("meleleh", dari=S["8b"] - 0.3) - 0.3), r(DUR - wk("meleleh", dari=S["8b"] - 0.3) - 0.3), 20.0, 0.06, 0.3, 1.2),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {s[0] for s in SFX if s[0].startswith("a_")}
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
    <title>Tanpa Mesin di Atas Jawa — Jarum Sejarah S010</title>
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-fps="{FPS}" data-width="{W}" data-height="{H}">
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
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR, "| jarak:", JRK_A, JRK_B, "| suhu:", SUHU_A, SUHU_M, SUHU_K)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
