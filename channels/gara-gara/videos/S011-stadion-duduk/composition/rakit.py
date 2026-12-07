"""Rakit komposisi HyperFrames Short 011 "Kok Duduk Semua?" — menulis index.html, compositions/teks.html,
compositions/label.html (pola Short 010).

Sumber waktu: ../audio/narasi/timing.json (kata), ../shots-rencana.json (batas shot), frame aksi dari ../3d/set_*.py ((f-1)/30).
Bahan: latar = render Blender Colab G4 30 fps (assets/video/latar.mp4, tools/sambung_latar.py) · narasi assets/audio/narasi.wav ·
efek suara CC0 (library/sfx). Tanpa musik, tanpa ducking (gaya-visual.md). Tes C (uji-hook.md): hook "Pernah mikir nggak…" +
teks besar "kok duduk semua?" sejak frame 0; penutup Tes B (pertanyaan "duduk atau berdiri?", 8c menyambung ke frame 0).
Sensitivitas Hillsborough: tanpa darah/wajah korban, tanpa logo klub; Kanjuruhan tanpa gambar tragedi.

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
DUR = round(PLAN["durasi"], 2)                  # 142,2 = narasi 140,1 + ±2 dtk ekor 8c (loop ke frame 0)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)
W, H = 1080, 1920
r = lambda x: round(x, 3)
S = SHOT


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip('.,?!…":').lower() == kata.lower() and k["mulai"] >= dari - 0.35]
    return hit[n - 1]



FRASA = """Pernah mikir nggak, | kenapa penonton | *Liga *Inggris | *duduk *semua, |
padahal dulu | *berdiri? |
Jawabannya ada | di satu sore | tahun *1989. |
Gara-gara *tragedi | di stadion | *Hillsborough, ~ | Sheffield. |
Hari itu | ada *semifinal | Piala FA. |
Tribun di belakang | satu gawang | adalah | *tribun *berdiri. |
Tribunnya dibagi | *pagar *besi, | jadi seperti | *kandang-kandang. |
Menjelang pertandingan, | antrean di luar gerbang | *makin *padat. |
Supaya tidak ada | yang terhimpit di luar, | sebuah *gerbang | *dibuka. |
Ribuan orang masuk, | lewat | *satu *terowongan. |
Dan terowongan itu | langsung menuju | *dua *kandang | di tengah, | yang *sudah *penuh. |
Yang di depan | *terdorong | *ke *pagar. |
Pagar yang dipasang | supaya penonton | *tidak *masuk *lapangan. |
*97 ~ ~ suporter | *tewas *terhimpit. |
Bertahun-tahun, | suporternya | yang *disalahkan. |
Tapi pengadilan ulang | tahun *2016 | memutuskan, | suporter | *tidak *bersalah. |
Masalahnya ada | di *tribun *itu. |
Kandangnya diisi | *melebihi *kapasitas. |
Dan terowongannya | *tidak *ditutup. |
Karena itu, | hakim *Peter *Taylor | menulis *laporan, | Januari *1990. |
Isinya, | *kursi | *lebih *ampuh | daripada | langkah apa pun. |
Kalau duduk, | *satu *orang | punya | *satu *tempat. |
Dorongan dari belakang | *tidak *merambat | ke depan. |
Dan jumlah penonton | bisa *dihitung | *dengan *pasti. |
Pemerintah Inggris | lalu *memaksa klub | membuang | *tribun *berdiri. |
Agustus *1994, | stadion-stadion besar | Inggris sudah | *kursi *semua. |
Tapi sejak *2022, | penonton Liga Inggris | *malah *boleh | *berdiri *lagi. |
Bedanya, | mereka berdiri | di barisan | *kursi *berpagar. |
Tetap | *satu *orang, | *satu *tempat. |
Di Indonesia sendiri, | stadionnya | *masih *campuran. |
Ada yang *duduk, | ada yang *berdiri. |
Tapi stadion-stadion besar | mulai *dibenahi | mengikuti | *standar *FIFA. |
*GBK direnovasi | tahun *2018, | bangku panjangnya | diganti | *kursi *satu *per *satu. |
*JIS di Jakarta | dibangun dengan kursi | untuk | *semua *penonton. |
Dan Stadion | *Kanjuruhan | di Malang | *dibangun *ulang | sesudah tragedi | tahun *2022. |
Sekarang, | *seluruh *tribunnya | menggunakan | *kursi. |
Jadi kursi di stadion | *bukan *soal *nyaman. |
Tapi supaya | setiap orang | punya | *tempatnya *sendiri. |
Kamu pernah | nonton langsung | di stadion? |
Kamu *duduk… | atau *berdiri? |
Tulis di | *kolom *komentar."""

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
URUT = [s["id"] for s in PLAN["shots"]]
SESUDAH = lambda sh: URUT[URUT.index(sh) + 1]
# tag tempat/waktu (storyboard): (shot, tanggal, lokasi, tunda dtk) — tag hidup sampai shot SESUDAH dimulai
TAGDATA = [("2b", "15 Apr 1989", "Sheffield, Inggris", 0.3), ("4a", "Sesudah 1989", "Inggris", 0.3),
           ("4b", "26 Apr 2016", "Pengadilan · Warrington", 0.3), ("5a", "Jan 1990", "London", 0.4),
           ("5f", "29 Jan 1990", "Parlemen · London", 0.3), ("5g", "Agustus 1994", "Inggris", 0.3),
           ("6a", "2022", "Inggris", 0.3), ("7a", "Sekarang", "Indonesia", 0.25), ("7c", "Sekarang", "Jakarta", 0.3),
           ("7d", "2018", "GBK · Jakarta", 0.25), ("7e", "Sekarang", "JIS · Jakarta", 0.3), ("7f", "2025", "Kanjuruhan · Malang", 0.3)]
TAG = [(f"tag{n + 1}", r(S[s] + t0), r(S[SESUDAH(s)] - S[s] - t0 - 0.15), tgl, lok) for n, (s, tgl, lok, t0) in enumerate(TAGDATA)]
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f"""    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{html.escape(tgl)}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{html.escape(lok)}</span></div></div></div>
    </div>""")
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')

# angka besar: 2a "1989" (kata 1989) + Sheffield · 3j "97" (kata sembilan) · kandang 3 & 4 di 3g (kata dua kandang)
ANGKA = {}
ANGKA["th"] = (r(wk("1989", dari=S["2a"]) - 0.05), r(S["2b"] - 0.1))
ANGKA["97"] = (r(wk("sembilan", dari=S["3j"] - 0.5) - 0.05), r(S["4a"] - 0.1))
ANGKA["k34"] = (r(wk("kandang", dari=S["3g"]) - 0.05), r(S["3h"] - 0.1))
PENUTUP = r(wk("duduk", dari=S["8c"]) - 0.05)

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 260px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 128px; line-height: 1.02; color: {JINGGA}; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ display: block; color: #ffffff; font-size: 128px; }}
    #root .tag {{ position: absolute; left: 124px; top: 0; width: 840px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 840px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .angka {{ position: absolute; left: 0; top: 330px; width: {W}px; text-align: center; overflow: visible; }}
    #root .angka .besar {{ font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 200px; line-height: 1.0; color: {KUNING};
      -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .angka .ket {{ margin-top: 14px; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 58px; color: #ffffff;
      -webkit-text-stroke: 10px #17181c; paint-order: stroke fill; }}
    #root .akhir {{ position: absolute; left: 0; top: 260px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 104px;
      line-height: 1.1; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; margin-top: 22px; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki"><span data-var-text="hook_1">kok duduk</span><b data-var-text="hook_2">semua?</b></div></div>
{chr(10).join(lbl)}
    <div id="th" class="angka clip" data-start="{ANGKA["th"][0]}" data-duration="{r(ANGKA["th"][1] - ANGKA["th"][0])}" data-track-index="3"><div id="thi">
      <div class="besar" data-var-text="th_angka">1989</div><div class="ket" data-var-text="th_ket">Sheffield, Inggris</div></div></div>
    <div id="k34" class="angka clip" data-start="{ANGKA["k34"][0]}" data-duration="{r(ANGKA["k34"][1] - ANGKA["k34"][0])}" data-track-index="4"><div id="k34i">
      <div class="ket" data-var-text="k34_ket">kandang</div><div class="besar" data-var-text="k34_angka">3 · 4</div></div></div>
    <div id="n97" class="angka clip" data-start="{ANGKA["97"][0]}" data-duration="{r(ANGKA["97"][1] - ANGKA["97"][0])}" data-track-index="5"><div id="n97i">
      <div class="besar" data-var-text="n97_angka">97</div><div class="ket" data-var-text="n97_ket">suporter tewas</div></div></div>
    <div id="akhir" class="akhir clip" data-start="{PENUTUP}" data-duration="{r(DUR - PENUTUP)}" data-track-index="6">
      <div id="akhir1" data-var-text="akhir_1">Duduk…</div><div id="akhir2" class="dua" data-var-text="akhir_2">atau berdiri?</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1.25, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "power3.out" }}, 0);
    tl.to("#hooki", {{ scale: 1.05, duration: 4.6, ease: "sine.inOut" }}, 0.2);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#thi", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)" }}, {ANGKA["th"][0]});
    tl.to("#thi", {{ opacity: 0, y: -30, duration: 0.18, ease: "power2.in" }}, {r(ANGKA["th"][1] - 0.2)});
    tl.fromTo("#k34i", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.0)" }}, {ANGKA["k34"][0]});
    tl.to("#k34i", {{ opacity: 0, duration: 0.15 }}, {r(ANGKA["k34"][1] - 0.17)});
    tl.fromTo("#n97i", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "power1.out" }}, {ANGKA["97"][0]});
    tl.to("#n97i", {{ opacity: 0, duration: 0.4 }}, {r(ANGKA["97"][1] - 0.42)});
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {PENUTUP});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(wk("atau", dari=S["8c"]) - 0.05)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx + hf-base) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# id berawalan "a_" = suasana tempat (masuk J-cut sebelum gambarnya). Waktu aksi = frame di ../3d/set_*.py (frame a = awal shot).
UJUNG = lambda sh: S[URUT[URUT.index(sh) + 1]] if URUT.index(sh) + 1 < len(URUT) else DUR
SPAN = lambda sh: r(UJUNG(sh) - S[sh])
fr = lambda shot, n: r(S[shot] + n / FPS)
STAD, STAD2, AMB = "soccer-stadium-fs494360.mp3", "football-match-ambience-fs206003.mp3", "stadium-ambience-fs704764.mp3"
CHANT, SING, OOH, APPL = "stadium-chant-derby-fs424354.mp3", "stadium-crowd-sing-fs733614.mp3", "crowd-oooh-fs324890.mp3", "crowd-applause-fs707871.mp3"
DRUM, PELUIT, TBIP, TPUTAR = "drums-parade-fs340936.mp3", "referee-whistle-fs538422.mp3", "turnstile-beep-fs461153.mp3", "turnstile-turn-fs419380.mp3"
RANA, PARL, GEMA = "camera-shutter-fs155385.mp3", "parliament-murmur-fs178247.mp3", "footsteps-echo-fs773286.mp3"
KOTA, RAMAI, CAMAR, KLAKSON = "busy-street-fs538952.mp3", "crowd-square-fs640625.mp3", "harbour-gulls-fs208074.mp3", "car-horn-distant-fs553149.mp3"
KUDA, DERIT, RANTAI, ANGIN, ANGIN2 = "horse-whinny-fs437110.mp3", "metal-creak-fs552026.mp3", "chain-rattle-fs401621.mp3", "wind-howl-fs331527.mp3", "wind-gusty-fs454369.mp3"
KANTOR, JAM, PENSIL, HALAMAN, KERTAS = "room-tone-office2-fs203305.mp3", "clock-tick-fs154906.mp3", "pencil-writing-fs461702.mp3", "page-turn-fs136778.mp3", "paper-rustle-fs171325.mp3"
DAPUR, RADIO, CANGKIR, PAKU, KLIK = "room-tone-apartment-night-fs635732.mp3", "crt-tv-buzz-fs637870.mp3", "teacup-taps-fs764773.mp3", "thumbtack-fs119798.mp3", "light-switch-fs390327.mp3"
BOR, BOR2, MESIN, THUNK, BURUNG = "drill-screw-fs244242.mp3", "drill-fs595069.mp3", "low-rumble-fs638914.mp3", "thunk.mp3", "birds-morning-fs117660.mp3"

T_PIN = wk("1989", dari=S["2a"])
T_GERBANG = wk("dibuka", dari=S["3e"] - 0.3)
T_TEH = wk("disalahkan", dari=S["4a"] - 0.3)
T_TUTUP = wk("januari", dari=S["5a"] - 0.3)
T_BERDIRI8A = fr("8a", 14)                       # set_A: suporter berdiri di a + 14

SFX = [
    # 1a frame 0: tepuk tangan & riuh stadion (dipakai lagi di 8c → loop)
    ("a_tepuk1a", APPL, 0.0, SPAN("1a"), 2.0, 0.3, 0, 0.1),
    ("a_stadion1a", STAD, 0.0, SPAN("1a"), 10.0, 0.2, 0, 0.1),
    # 1b teras 1980-an: nyanyian kerumunan berdiri, gema beton
    ("a_nyanyi1b", SING, S["1b"], SPAN("1b"), 2.0, 0.22, 0.1, 0.1),
    ("a_stadion1b", STAD2, S["1b"], SPAN("1b"), 20.0, 0.1, 0.1, 0.1),
    # 2a peta: studio sunyi, pin tok
    ("a_studio2a", KANTOR, S["2a"], SPAN("2a"), 3.0, 0.12, 0.05, 0.05),
    ("s_pin2a", PAKU, r(T_PIN - 0.02), 0.6, 0.0, 0.3, 0, 0.1),
    # 2b udara Sheffield: kota sore, nyanyian jauh, camar
    ("a_kota2b", KOTA, S["2b"], SPAN("2b"), 5.0, 0.12, 0.05, 0.05),
    ("a_nyanyi2b", SING, S["2b"], SPAN("2b"), 6.0, 0.07, 0.05, 0.05),
    ("s_camar2b", CAMAR, r(S["2b"] + 0.4), 2.6, 6.0, 0.05, 0.3, 0.6),
    # 3a jalan: ramai, nyanyian, klakson jauh
    ("a_ramai3a", RAMAI, S["3a"], SPAN("3a"), 3.0, 0.18, 0.05, 0.05),
    ("a_nyanyi3a", SING, S["3a"], SPAN("3a"), 9.0, 0.08, 0.05, 0.05),
    ("s_klakson3a", KLAKSON, r(S["3a"] + 1.2), 1.2, 0.0, 0.06, 0.05, 0.3),
    # 3b tribun Leppings Lane: gema riuh tribun
    ("a_tribun3b", STAD2, S["3b"], SPAN("3b"), 30.0, 0.16, 0.05, 0.05),
    # 3c dari atap: riuh, rantai/pagar besi berdentang
    ("a_tribun3c", STAD2, S["3c"], SPAN("3c"), 45.0, 0.18, 0.05, 0.05),
    ("s_pagar3c", RANTAI, r(S["3c"] + 0.8), 1.4, 0.0, 0.07, 0.05, 0.3),
    # 3d antrean padat: riuh padat, kuda, peluit polisi
    ("a_padat3d", RAMAI, S["3d"], SPAN("3d"), 12.0, 0.26, 0.05, 0.05),
    ("a_kota3d", KOTA, S["3d"], SPAN("3d"), 20.0, 0.06, 0.05, 0.05),
    ("s_kuda3d", KUDA, r(S["3d"] + 1.0), 1.6, 0.0, 0.08, 0.05, 0.3),
    ("s_peluit3d", PELUIT, r(S["3d"] + 2.4), 0.5, 0.0, 0.07, 0, 0.1),
    # 3e gerbang dibuka: derit besi, langkah berlari, riuh membesar
    ("a_padat3e", RAMAI, S["3e"], SPAN("3e"), 25.0, 0.2, 0.05, 0.05),
    ("s_gerbang3e", DERIT, r(T_GERBANG - 0.1), 1.8, 0.0, 0.2, 0.05, 0.4),
    ("s_langkah3e", GEMA, r(T_GERBANG + 0.3), r(UJUNG("3e") - T_GERBANG - 0.3), 5.0, 0.14, 0.2, 0.1),
    # 3f terowongan: gema langkah, riuh teredam di ujung
    ("a_gema3f", GEMA, S["3f"], SPAN("3f"), 12.0, 0.26, 0.05, 0.05),
    ("a_ujung3f", STAD2, S["3f"], SPAN("3f"), 60.0, 0.06, 0.05, 0.05),
    # 3g diorama: studio sunyi, riuh stadion teredam
    ("a_studio3g", KANTOR, S["3g"], SPAN("3g"), 10.0, 0.12, 0.05, 0.05),
    ("a_teredam3g", STAD2, S["3g"], SPAN("3g"), 75.0, 0.04, 0.05, 0.05),
    # 3h terdorong ke pagar: riuh tegang, kawat & besi berderit (tanpa jeritan)
    ("a_riuh3h", STAD2, S["3h"], SPAN("3h"), 90.0, 0.16, 0.05, 0.05),
    ("s_kawat3h", RANTAI, r(S["3h"] + 0.3), 1.8, 0.4, 0.1, 0.05, 0.3),
    ("s_derit3h", DERIT, r(S["3h"] + 1.0), 1.2, 0.3, 0.1, 0.05, 0.3),
    # 3i pagar: peluit wasit panjang, riuh mereda
    ("a_riuh3i", STAD2, S["3i"], SPAN("3i"), 100.0, 0.12, 0.05, 1.6),
    ("s_peluit3i", PELUIT, r(S["3i"] + 0.5), 0.5, 0.0, 0.2, 0, 0.1),
    # 3j lapangan sesudahnya: angin di stadion, lalu hening
    ("a_angin3j", ANGIN, S["3j"], SPAN("3j"), 6.0, 0.1, 0.3, 1.2),
    # 4a dapur: radio samar, kertas, cangkir diletakkan
    ("a_dapur4a", DAPUR, S["4a"], SPAN("4a"), 5.0, 0.12, 0.3, 0.05),
    ("a_radio4a", RADIO, S["4a"], SPAN("4a"), 3.0, 0.035, 0.3, 0.05),
    ("s_kertas4a", KERTAS, r(S["4a"] + 0.4), 1.4, 0.0, 0.1, 0.05, 0.3),
    ("s_cangkir4a", CANGKIR, r(T_TEH + 0.2), 0.8, 0.0, 0.2, 0, 0.2),
    # 4b ruang sidang hening, kertas dibalik
    ("a_sidang4b", KANTOR, S["4b"], SPAN("4b"), 20.0, 0.12, 0.05, 0.05),
    ("s_halaman4b", HALAMAN, r(S["4b"] + 0.6), 1.2, 0.0, 0.12, 0.05, 0.2),
    # 4c tangga pengadilan: tepuk tangan, rana kamera
    ("a_tepuk4c", APPL, S["4c"], SPAN("4c"), 12.0, 0.2, 0.05, 0.05),
    ("s_rana4c", RANA, r(S["4c"] + 0.2), r(SPAN("4c") - 0.3), 0.0, 0.14, 0, 0.2),
    # 4d / 4e diorama: studio, figur-figur kecil, klik palang
    ("a_studio4d", KANTOR, S["4d"], r(UJUNG("4e") - S["4d"]), 30.0, 0.12, 0.05, 0.05),
] + [(f"s_figur4d_{k + 1}", PAKU, r(S["4d"] + 0.5 + 0.55 * k), 0.4, 0.0, 0.07, 0, 0.1) for k in range(4)] + [
    ("s_palang4e", KLIK, r(S["4e"] + 0.4), 0.3, 0.0, 0.22, 0, 0.06),
    # 5a ruang kerja hakim: jam, pensil menggores, sampul ditutup
    ("a_ruang5a", KANTOR, S["5a"], r(UJUNG("5b") - S["5a"]), 40.0, 0.1, 0.05, 0.05),
    ("a_jam5a", JAM, S["5a"], r(UJUNG("5b") - S["5a"]), 2.0, 0.08, 0.05, 0.05),
    ("s_pensil5a", PENSIL, r(S["5a"] + 0.3), r(T_TUTUP - S["5a"] - 0.8), 0.0, 0.1, 0.1, 0.2),
    ("s_tutup5a", THUNK, r(T_TUTUP + 0.15), 0.45, 0.0, 0.15, 0, 0.15),
    ("s_halaman5b", HALAMAN, r(S["5b"] + 0.15), 1.2, 0.0, 0.14, 0.05, 0.2),
    # 5c / 5d diorama: studio, klik kotak, desis gelombang dorongan
    ("a_studio5c", KANTOR, S["5c"], r(UJUNG("5d") - S["5c"]), 50.0, 0.12, 0.05, 0.05),
] + [(f"s_kotak5c_{k + 1}", KLIK, r(S["5c"] + 0.6 + 0.4 * k), 0.25, 0.0, 0.06, 0, 0.06) for k in range(4)] + [
    ("s_gelombang5d", ANGIN2, r(S["5d"] + 0.2), 2.0, 3.0, 0.07, 0.2, 0.6),
    # 5e pintu putar modern: bip tiket & putaran, riuh di luar
    ("a_luar5e", AMB, S["5e"], SPAN("5e"), 3.0, 0.08, 0.05, 0.05),
] + [(f"s_bip5e_{k + 1}", TBIP, r(S["5e"] + 0.3 + 0.62 * k), 0.4, 0.0, 0.1, 0, 0.1) for k in range(4)] + [
] + [(f"s_putar5e_{k + 1}", TPUTAR, r(S["5e"] + 0.55 + 0.62 * k), 0.8, 0.0, 0.12, 0, 0.1) for k in range(4)] + [
    # 5f parlemen: riuh sidang "hear, hear" samar
    ("a_parlemen5f", PARL, S["5f"], SPAN("5f"), 8.0, 0.22, 0.05, 0.05),
    # 5g pembongkaran: mesin alat berat, bor, benturan
    ("a_mesin5g", MESIN, S["5g"], SPAN("5g"), 3.0, 0.2, 0.05, 0.6),
    ("s_bor5g", BOR, r(S["5g"] + 0.8), 1.6, 0.0, 0.12, 0.05, 0.3),
    ("s_bor5g_2", BOR2, r(S["5g"] + 2.8), 1.4, 0.0, 0.08, 0.05, 0.3),
    ("s_hantam5g", THUNK, r(S["5g"] + 1.9), 0.45, 0.0, 0.15, 0, 0.15),
    # 6a–6c 2022: nyanyian stadion penuh, mereda di 6c
    ("a_nyanyi6a", CHANT, S["6a"], r(UJUNG("6c") - S["6a"]), 4.0, 0.28, 0.05, 0.8),
    ("a_stadion6a", STAD, S["6a"], r(UJUNG("6c") - S["6a"]), 40.0, 0.1, 0.05, 0.8),
    ("s_pagar6b", RANTAI, r(S["6b"] + 0.6), 1.2, 2.0, 0.06, 0.05, 0.3),
    # 7a / 7b Indonesia malam: drum & nyanyian suporter
    ("a_drum7a", DRUM, S["7a"], r(UJUNG("7b") - S["7a"]), 0.0, 0.3, 0.05, 0.3),
    ("a_nyanyi7a", SING, S["7a"], r(UJUNG("7b") - S["7a"]), 3.0, 0.2, 0.05, 0.3),
    ("a_stadion7b", STAD2, S["7b"], SPAN("7b"), 120.0, 0.12, 0.05, 0.3),
    # 7c GBK udara: kota Jakarta, angin
    ("a_kota7c", KOTA, S["7c"], SPAN("7c"), 30.0, 0.12, 0.05, 0.05),
    ("a_angin7c", ANGIN2, S["7c"], SPAN("7c"), 20.0, 0.05, 0.05, 0.05),
    # 7d renovasi: bor, baut, kursi klak
    ("a_bor7d", BOR, r(S["7d"] + 0.4), 1.8, 0.0, 0.12, 0.05, 0.3),
    ("a_bor7d_2", BOR2, r(S["7d"] + 3.0), 1.6, 0.0, 0.08, 0.05, 0.3),
] + [(f"s_klak7d_{k + 1}", KLIK, r(S["7d"] + 1.4 + 0.9 * k), 0.25, 0.0, 0.12, 0, 0.06) for k in range(4)] + [
    # 7e JIS kosong: gema, angin di rangka atap
    ("a_angin7e", ANGIN2, S["7e"], SPAN("7e"), 40.0, 0.09, 0.05, 0.05),
    ("a_gema7e", AMB, S["7e"], SPAN("7e"), 15.0, 0.03, 0.05, 0.05),
    # 7f / 7g Kanjuruhan: burung, angin, tenang
    ("a_burung7f", BURUNG, S["7f"], r(UJUNG("7g") - S["7f"]), 10.0, 0.1, 0.05, 0.4),
    ("a_angin7f", ANGIN2, S["7f"], r(UJUNG("7g") - S["7f"]), 60.0, 0.06, 0.05, 0.4),
    # 8a–8c kembali ke stadion Inggris: riuh, "ooh" saat peluang gol, tepuk tangan seperti frame 0 (loop)
    ("a_stadion8a", STAD, S["8a"], r(DUR - S["8a"]), 60.0, 0.18, 0.05, 0.0),
    ("s_ooh8a", OOH, r(T_BERDIRI8A - 0.1), 2.2, 0.0, 0.2, 0.05, 0.5),
    ("a_tepuk8c", APPL, S["8c"], SPAN("8c"), 2.0, 0.3, 0.6, 0.0),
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
    <title>Kok Duduk Semua? — Jarum Sejarah S011</title>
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
print("frasa:", len(grup), "| efek suara:", len(SFX), "| durasi:", DUR, "| teks akhir:", AKHIR, "| angka:", ANGKA)
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
