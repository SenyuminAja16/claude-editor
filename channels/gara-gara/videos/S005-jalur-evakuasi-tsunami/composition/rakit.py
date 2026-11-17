"""Rakit komposisi HyperFrames Short 005 "Kok Ada Rambu Ini?". Sekali jalan, skrip ini menulis index.html, compositions/teks.html,
dan compositions/label.html.

Sumber waktu:
- ../audio/narasi/timing.json: waktu per kata.
- ../shots-rencana.json: batas shot.
- frame aksi dari ../3d/set_*.py, diubah ke detik dengan (f-1)/24.

Bahan:
- Latar: render Blender Colab G4 (assets/video/latar.mp4).
- Narasi: assets/audio/narasi.wav.
- Efek suara: assets/sfx/ (CC0, library/sfx).
- Tanpa musik dan tanpa ducking (gaya-visual.md).

Kalau pemilik sudah menyunting di HyperFrames, JANGAN jalankan ulang skrip ini sebelum memeriksa `npx hyperframes history`,
karena hasilnya akan menimpa suntingan itu.

Jalankan: python3 -I rakit.py
"""
import json, os, html, sys, subprocess, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
PLAN = json.load(open(os.path.join(HERE, "..", "shots-rencana.json")))
SHOT = {s["id"]: s["mulai"] for s in PLAN["shots"]}
DUR = round(PLAN["durasi"] + 1.0, 2)      # 81,7 + 1,0 dtk frame terakhir ditahan (teks akhir ≥ 2,5 dtk; latar.mp4 diberi tpad)
AKHIR = round(KATA[-1]["selesai"] + 0.08, 2)   # teks akhir muncul sesudah kata terakhir (selesai 79,67)


def wk(kata, n=1, dari=0.0):
    """Waktu mulai kata narasi ke-n (ejaan TTS, tanpa tanda baca) sesudah `dari` detik."""
    hit = [k["mulai"] for k in KATA if k["kata"].strip(".,?!…").lower() == kata.lower() and k["mulai"] >= dari]
    return hit[n - 1]
W, H = 1080, 1920
r = lambda x: round(x, 3)
f = lambda fr: r((fr - 1) / 24)            # frame Blender → detik

# ---------------- frasa teks (2–5 kata; tidak berakhir di kata depan/sambung) ----------------
# (teks tampil, jumlah kata narasi yang diwakili, kata kunci?) — ejaan tampil, bukan ejaan TTS (Hawai → Hawaii, Unesko → UNESCO)
K = True
FRASA = [
    [("Kenapa", 1), ("di", 1), ("pantai", 1, K)],
    [("ada", 1), ("rambu", 1, K), ("jalur", 1), ("evakuasi", 1, K)],
    [("tsunami,", 1), ("padahal", 1)],
    [("lautnya", 1), ("tenang-tenang", 1, K), ("saja?", 1)],
    [("Gara-gara", 1, K), ("satu", 1, K), ("pagi", 1, K)],
    [("di", 1), ("Desember", 1), ("2004.", 1)],
    [("Tsunami", 1), ("datang", 1), ("ke", 1), ("Aceh…", 1)],
    [("tanpa", 1, K), ("satu", 1, K), ("pun", 1, K), ("peringatan.", 1, K)],
    [("Gempa", 1), ("besar", 1, K), ("mengguncang", 1, K)],
    [("dasar", 1), ("laut", 1), ("di", 1), ("barat", 1), ("Sumatra.", 1)],
    [("Sekitar", 1), ("dua", 1, K), ("puluh", 1, K), ("menit", 1, K), ("kemudian,", 1)],
    [("gelombang", 1), ("pertama", 1)],
    [("sampai", 1), ("di", 1), ("pesisir", 1), ("Aceh.", 1)],
    [("Berjam-jam", 1, K), ("sesudahnya,", 1)],
    [("gelombang", 1), ("yang", 1), ("sama", 1)],
    [("sampai", 1), ("di", 1), ("Thailand,", 1)],
    [("Sri", 1), ("Lanka,", 1), ("dan", 1), ("India.", 1)],
    [("Lebih", 1), ("dari", 1), ("dua", 1, K), ("ratus", 1, K), ("ribu", 1, K)],
    [("orang", 1, K), ("meninggal.", 1)],
    [("Tapi", 1), ("gempanya", 1)],
    [("bukan", 1, K), ("tidak", 1, K), ("ketahuan.", 1, K)],
    [("Di", 1), ("Hawaii,", 1)],
    [("pusat", 1), ("peringatan", 1), ("tsunami", 1), ("Pasifik", 1)],
    [("mencatat", 1, K), ("gempa", 1), ("itu.", 1)],
    [("Masalahnya,", 1), ("Samudra", 1), ("Hindia", 1)],
    [("tidak", 1, K), ("punya", 1, K), ("sistem", 1, K), ("peringatan.", 1, K)],
    [("Mereka", 1), ("tidak", 1), ("punya", 1)],
    [("jalur", 1, K), ("resmi", 1, K)],
    [("untuk", 1), ("memberi", 1), ("tahu", 1), ("siapa", 1), ("pun.", 1)],
    [("Mereka", 1), ("baru", 1), ("tahu", 1)],
    [("dahsyatnya", 1), ("gelombang", 1), ("itu…", 1)],
    [("dari", 1, K), ("berita.", 1, K)],
    [("Karena", 1), ("itu,", 1), ("tahun", 1), ("berikutnya,", 1)],
    [("negara-negara", 1), ("di", 1), ("Samudra", 1), ("Hindia", 1)],
    [("membangun", 1), ("sistem", 1, K), ("peringatan", 1, K), ("bersama,", 1, K)],
    [("lewat", 1), ("UNESCO.", 1)],
    [("Indonesia", 1), ("membangun", 1), ("sistemnya", 1, K), ("sendiri,", 1, K)],
    [("diresmikan", 1), ("tahun", 1), ("2008.", 1)],
    [("Sekarang,", 1), ("peringatan", 1), ("tsunami", 1)],
    [("bisa", 1), ("keluar", 1)],
    [("kurang", 1, K), ("dari", 1, K), ("tiga", 1, K), ("menit", 1, K)],
    [("sesudah", 1), ("gempa.", 1)],
    [("Makanya,", 1), ("setiap", 1), ("kali", 1), ("kamu", 1)],
    [("melihat", 1), ("rambu", 1, K), ("hijau", 1, K), ("itu", 1)],
    [("di", 1), ("pantai,", 1)],
    [("atau", 1), ("mendengar", 1), ("sirine", 1, K), ("diuji,", 1, K)],
    [("itu", 1), ("jawaban", 1, K), ("untuk", 1, K), ("pagi", 1, K), ("itu.", 1, K)],
    [("Jadi", 1), ("rambu", 1), ("itu", 1)],
    [("bukan", 1), ("karena", 1), ("lautnya", 1)],
    [("berbahaya", 1, K), ("setiap", 1, K), ("hari.", 1, K)],
    [("Rambu", 1), ("itu", 1), ("ada", 1)],
    [("supaya", 1), ("kamu", 1), ("sudah", 1), ("tahu", 1)],
    [("harus", 1, K), ("lari", 1, K), ("ke", 1, K), ("mana.", 1, K)],
    [("Dan", 1), ("kalau", 1), ("gempanya", 1)],
    [("kuat", 1, K), ("dan", 1), ("lama,", 1, K)],
    [("jangan", 1, K), ("tunggu", 1, K), ("sirine.", 1, K)],
    [("Langsung", 1), ("ke", 1), ("tempat", 1, K), ("tinggi.", 1, K)],
]
assert sum(t[1] for g in FRASA for t in g) == len(KATA), (sum(t[1] for g in FRASA for t in g), len(KATA))

grup, i = [], 0
for g in FRASA:
    kata = []
    for t in g:
        ws = KATA[i:i + t[1]]; i += t[1]
        kata.append({"teks": t[0], "mulai": ws[0]["mulai"], "selesai": ws[-1]["selesai"], "kunci": len(t) > 2})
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
STABILO, NAVY = "#FFE66D", "#1D3557"      # gaya teks "stabilo-jakarta" (pemilik 2026-11-12), sama dengan Short 001–002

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
    pos = ' style="top: 170px"' if SHOT["5c"] <= a < SHOT["6a"] else ""      # 5c: papan TERKIRIM di tengah bawah, zona UI di bawahnya → teks naik ke utara peta
    blok.append(f'    <div id="{gid}" class="grup clip"{pos} data-start="{a}" data-duration="{r(b - a)}" data-track-index="1">'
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
S = SHOT
# tag tempat/waktu (storyboard: 2a, 4a, 5a, 5b). 4a tanpa tanggal: di Hawaii saat itu masih 25 Des siang.
TAG = [("tag1", r(S["2a"] + 0.3), r(S["3a"] - S["2a"] - 0.45), "26 Des 2004", "Aceh"),
       ("tag2", r(S["4a"] + 0.3), r(S["4b"] - S["4a"] - 0.45), "Hari yang sama", "Hawaii"),
       ("tag3", r(S["5a"] + 0.3), r(S["5b"] - S["5a"] - 0.45), "2005", "Samudra Hindia"),
       ("tag4", r(S["5b"] + 0.3), r(S["5c"] - S["5b"] - 0.45), "2008", "Jakarta")]
LAPIS = []
lbl, ljs = [], []
for tid, a, d, tgl, lok in TAG:
    lbl.append(f'''    <div id="{tid}" class="tag clip" data-start="{a}" data-duration="{d}" data-track-index="2">
      <div id="{tid}a" class="ayun"><div class="tali"></div><div class="kertas"><div class="lubang"></div>
        <div id="{tid}d" class="tgl" data-layout-allow-overlap data-var-text="{tid}_tanggal">{tgl}</div><div class="lok">{PIN}<span id="{tid}l" data-var-text="{tid}_lokasi">{lok}</span></div></div></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{tid}a", {{ y: -560, rotation: 14 }}, {{ y: 0, rotation: -7, duration: 0.55, ease: "power2.out" }}, {a});')
    keluar = r(a + d - 0.47)
    for rot, dur_, t0 in ((4, 0.45, 0.55), (-2, 0.5, 1.0), (0.6, 0.6, 1.5)):   # ayunan yang selesai sebelum tag naik
        if a + t0 + dur_ <= keluar:
            ljs.append(f'tl.to("#{tid}a", {{ rotation: {rot}, duration: {dur_}, ease: "sine.inOut" }}, {r(a + t0)});')
    ljs.append(f'tl.to("#{tid}a", {{ y: -560, rotation: -6, duration: 0.45, ease: "power2.in" }}, {keluar});')
for n, (lid, a, no, isi) in enumerate(LAPIS):
    d = r(S["5c"] - 0.1 - a)
    lbl.append(f'''    <div id="{lid}" class="lapis clip" style="top: {250 + n * 118}px" data-start="{a}" data-duration="{d}" data-track-index="3">
      <div id="{lid}k" class="keping"><b id="{lid}n">{no}</b><span id="{lid}s" data-var-text="{lid}_isi">{isi}</span></div>
    </div>''')
    ljs.append(f'tl.fromTo("#{lid}k", {{ opacity: 0, x: -50, scale: 0.9 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {a});')
    ljs.append(f'tl.to("#{lid}k", {{ opacity: 0, x: -30, duration: 0.22, ease: "power2.in" }}, {r(a + d - 0.24)});')

label = f"""<template>
  <style>{FONT}
    #root {{ position: absolute; inset: 0; }}
    #root .hook {{ position: absolute; left: 0; top: 200px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800;
      font-size: 128px; line-height: 1.02; color: #ffffff; -webkit-text-stroke: 16px #17181c; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(0, 0, 0, 0.35); }}
    #root .hook b {{ color: {JINGGA}; font-weight: 800; }}
    #root .tag {{ position: absolute; left: 64px; top: 0; width: 940px; height: 520px; overflow: visible; }}
    #root .ayun {{ position: absolute; left: 0; top: 0; width: 940px; height: 520px; transform-origin: 70px 0px; }}
    #root .tali {{ position: absolute; left: 68px; top: 0; width: 5px; height: 236px; background: #c8322a; border-radius: 3px; }}
    #root .kertas {{ position: absolute; left: 22px; top: 222px; padding: 30px 40px 26px 44px; background: #f4e7c9; border-radius: 14px 14px 18px 18px;
      box-shadow: 0 10px 0 rgba(60, 40, 20, 0.25), 0 18px 30px rgba(0, 0, 0, 0.3); border: 3px solid #d9c49a; white-space: nowrap; }}
    #root .lubang {{ position: absolute; left: 36px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #3b2d22; border: 4px solid #c8322a; }}
    #root .tgl {{ font-family: "Fraunces"; font-weight: 900; font-size: 62px; line-height: 1.05; color: #2a2019; margin-top: 18px; }}
    #root .lok {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; font-family: "Courier Prime"; font-weight: 700; font-size: 36px; color: #4a3a2c; }}
    #root .lapis {{ position: absolute; left: 64px; width: 800px; height: 100px; overflow: visible; }}
    #root .keping {{ position: absolute; left: 0; top: 0; display: flex; align-items: center; gap: 18px; padding: 12px 34px 12px 14px; background: #fff7e2;
      border-radius: 60px; border: 4px solid #17181c; box-shadow: 0 8px 0 rgba(0, 0, 0, 0.3); white-space: nowrap; }}
    #root .keping b {{ display: block; width: 68px; height: 68px; line-height: 68px; border-radius: 50%; background: #c8322a; color: #fff7e2; text-align: center;
      font-family: "Fraunces"; font-weight: 900; font-size: 46px; }}
    #root .keping span {{ font-family: "Courier Prime"; font-weight: 700; font-size: 42px; color: #2a2019; }}
    #root .akhir {{ position: absolute; left: 0; top: 430px; width: {W}px; text-align: center; font-family: "Plus Jakarta Sans"; font-weight: 800; font-size: 104px;
      line-height: 1.12; -webkit-text-stroke: 15px #17181c; paint-order: stroke fill; text-shadow: 0 9px 0 rgba(0, 0, 0, 0.35); }}
    #root .akhir div {{ color: #ffffff; }}
    #root .akhir .dua {{ color: {KUNING}; }}
  </style>
  <div id="root" data-composition-id="label" data-width="{W}" data-height="{H}">
    <div id="hook" class="hook clip" data-start="0" data-duration="{r(S["2a"] - 0.05)}" data-track-index="1"><div id="hooki">Kok ada<br><b data-var-text="hook_kunci">rambu ini?</b></div></div>
{chr(10).join(lbl)}
    <div id="akhir" class="akhir clip" data-start="{AKHIR}" data-duration="{r(DUR - AKHIR)}" data-track-index="5">
      <div id="akhir1" data-var-text="akhir_1">Gempa kuat?</div><div id="akhir2" class="dua" data-var-text="akhir_2">Langsung ke<br>tempat tinggi.</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hooki", {{ scale: 1, rotation: -2 }}, {{ scale: 1.05, rotation: 1, duration: 2.2, ease: "sine.inOut" }}, 0);
    tl.to("#hooki", {{ scale: 1.0, rotation: 0, duration: 2.0, ease: "sine.inOut" }}, 2.2);
    tl.to("#hooki", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(S["2a"] - 0.27)});
    {(chr(10) + '    ').join(ljs)}
    tl.fromTo("#akhir1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {AKHIR});
    tl.fromTo("#akhir2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {r(AKHIR + 0.4)});
    window.__timelines["label"] = tl;
  </script>
</template>
"""

# ---------------- efek suara (CC0, library/sfx) ----------------
# (id, file, mulai, durasi, potong-awal-berkas, volume, fade-in, fade-out) — tanpa musik, tanpa ducking (pemilik 2026-11-14)
# waktu aksi = frame/kata yang dipakai K() di ../3d/set_*.py
LONJAK_4A = f(721 - 8)                     # set_D f_lonjak = K("4a", "ketahuan.") - 8
TV_4D = f(1002 + 10)                       # set_D f_tv = awal 4d + 10
GEMPA_5C, KIRIM_5C = f(1347 + 5), f(1416 - 2)   # set_E f_gempa, f_stop
GETAR_7C, JALAN_7C = wk("gempanya", dari=74) - 0.17, wk("jangan", dari=76) - 0.25
SFX = [
    # 1a–1b pantai hari ini: ombak, angin, camar, anak-anak jauh, langkah di pasir
    ("s_ombak1", "ocean-waves-fs164767.mp3", 0.0, S["2a"], 5.0, 0.34, 0, 0.03),
    ("s_angin1", "wind-gusty-fs454369.mp3", 0.0, S["2a"], 2.0, 0.12, 0, 0.03),
    ("s_anak1", "beach-children-fs182800.mp3", 0.0, S["2a"], 8.0, 0.1, 0, 0.03),
    ("s_camar1", "seagull-fs263786.mp3", 0.9, 0.39, 0.0, 0.22, 0, 0.05),
    ("s_langkah1", "footsteps-sand-fs383490.mp3", 0.0, 2.7, 3.0, 0.3, 0, 0.3),
    # 2a pesisir Aceh pagi: ombak pelan, burung pagi, ayam berkokok jauh, ayam mematuk
    ("s_ombak2", "ocean-waves-fs164767.mp3", S["2a"], r(S["3a"] - S["2a"]), 40.0, 0.26, 0.05, 0.05),
    ("s_burung", "birds-morning-fs117660.mp3", S["2a"], r(S["3a"] - S["2a"]), 2.0, 0.24, 0.05, 0.05),
    ("s_kokok", "rooster-village-fs627335.mp3", r(S["2a"] + 0.6), 3.2, 16.3, 0.3, 0.05, 0.6),
    ("s_ayam", "chicken-cluck-fs155145.mp3", r(S["2a"] + 3.4), 1.6, 1.8, 0.22, 0.05, 0.3),
    # 3a–3c meja diorama: studio sunyi, gemuruh gempa (meja bergetar), detak jam, tik tiap negara tersentuh cincin
    ("s_studio1", "room-tone-office-fs135097.mp3", S["3a"], r(S["3d"] - S["3a"]), 3.0, 0.3, 0.05, 0.05),
    ("s_gempa", "earthquake-fs529244.mp3", r(wk("mengguncang") - 0.25), 3.6, 1.2, 0.5, 0.15, 0.9),
    ("s_gemuruh", "low-rumble-fs638914.mp3", r(wk("mengguncang") - 0.35), r(S["3b"] - wk("mengguncang") + 0.2), 4.0, 0.16, 0.2, 0.6),
    ("s_jam1", "clock-tick-fs154906.mp3", S["3b"], r(S["3c"] - S["3b"]), 0.0, 0.3, 0.1, 0.05),
    ("s_jam2", "clock-tick-fs154906.mp3", S["3c"], r(S["3d"] - S["3c"]), 3.0, 0.32, 0.05, 0.3),
] + [(f"s_tik{i + 1}", "thumbtack-fs119798.mp3", r(t - 0.03), 0.35, 0.25, 0.4, 0, 0.1)
     for i, t in enumerate((wk("Aceh", dari=19), wk("Thailand"), wk("Sri"), wk("India")))] + [
    # 3d pantai Aceh kosong: ombak & angin pelan saja, memudar ke hening
    ("s_ombak3", "ocean-waves-fs164767.mp3", S["3d"], r(S["4a"] - S["3d"]), 70.0, 0.2, 0.05, 0.8),
    ("s_angin3", "wind-gusty-fs454369.mp3", S["3d"], r(S["4a"] - S["3d"]), 12.0, 0.12, 0.05, 0.8),
    # 4a ruang pemantau Hawaii: ruang kantor, pena seismograf menggores, bip saat jarum melonjak
    ("s_kantor1", "room-tone-office2-fs203305.mp3", S["4a"], r(S["4b"] - S["4a"]), 10.0, 0.3, 0.05, 0.05),
    ("s_pena", "pencil-writing-fs461702.mp3", S["4a"], r(S["4b"] - S["4a"]), 4.0, 0.7, 0.05, 0.3),
    ("s_bip_lonjak", "beep-warning-fs467882.mp3", r(LONJAK_4A + 0.1), 1.7, 0.0, 0.26, 0, 0.3),
    # 4b diorama dua samudra: studio sunyi
    ("s_studio2", "room-tone-office-fs135097.mp3", S["4b"], r(S["4c"] - S["4b"]), 30.0, 0.3, 0.05, 0.05),
    # 4c–4d ruang Hawaii: nada sambung tanpa jawaban, kertas dibalik, TV menyala
    ("s_kantor2", "room-tone-office2-fs203305.mp3", S["4c"], r(S["5a"] - S["4c"]), 40.0, 0.3, 0.05, 0.05),
    ("s_nada", "dial-tone-fs158427.mp3", r(S["4c"] + 0.2), 2.8, 0.5, 0.14, 0.1, 0.5),
    ("s_kertas", "page-turn-fs136778.mp3", r(S["4c"] + 0.4), 1.0, 0.6, 0.35, 0, 0.2),
    ("s_tv_nyala", "crt-tv-buzz-fs637870.mp3", r(TV_4D - 0.08), 0.9, 0.0, 0.4, 0, 0.3),
    ("s_tv_dengung", "crt-tv-hum-fs824864.mp3", r(TV_4D + 0.1), r(S["5a"] - TV_4D - 0.1), 2.0, 0.18, 0.2, 0.2),
    # 5a diorama Samudra Hindia: tik tiap pelampung/stasiun dipasang (8 dari 24, berurutan)
    ("s_studio3", "room-tone-office-fs135097.mp3", S["5a"], r(S["5b"] - S["5a"]), 50.0, 0.3, 0.05, 0.05),
] + [(f"s_pasang{i + 1}", "thumbtack-fs119798.mp3", r(f(1126) + 0.2 + i * 0.47), 0.35, 0.25, 0.34, 0, 0.1) for i in range(8)] + [
    # 5b–5c ruang pemantau Jakarta: dengung server, ketikan, bip gempa, detak hitung, nada peringatan
    ("s_server", "server-room-fs536529.mp3", S["5b"], r(S["6a"] - S["5b"]), 5.0, 0.3, 0.05, 0.05),
    ("s_ketik", "keyboard-typing-fs361639.mp3", r(S["5b"] + 0.4), r(S["5c"] - S["5b"] - 0.4), 2.0, 0.16, 0.2, 0.3),
    ("s_bip_gempa", "radio-beep-fs369867.mp3", r(GEMPA_5C), 0.2, 0.0, 0.4, 0, 0.02),
    ("s_hitung", "clock-tick-fs154906.mp3", r(GEMPA_5C + 0.2), r(KIRIM_5C - GEMPA_5C - 0.2), 5.0, 0.26, 0.05, 0.05),
    ("s_kirim", "beep-warning-fs467882.mp3", r(KIRIM_5C), 1.7, 0.0, 0.36, 0, 0.3),
    # 6a–akhir pantai hari ini: ombak, anak-anak, camar; 6b sirine diuji (jauh); 7c gelas bergetar; langkah di pasir; memudar di akhir
    ("s_ombak4", "ocean-waves-fs164767.mp3", S["6a"], r(DUR - S["6a"]), 90.0, 0.32, 0.05, 1.6),
    ("s_anak2", "beach-children-fs182800.mp3", S["6a"], r(DUR - S["6a"]), 20.0, 0.1, 0.05, 1.6),
    ("s_angin4", "wind-gusty-fs454369.mp3", S["6a"], r(DUR - S["6a"]), 2.0, 0.1, 0.05, 1.6),
    ("s_camar2", "seagull-fs263786.mp3", r(S["6a"] + 1.1), 0.39, 0.0, 0.2, 0, 0.05),
    ("s_sirine", "civil-defence-siren-fs22370.mp3", r(S["6b"] + 0.05), r(S["7a"] - S["6b"] - 0.1), 0.0, 0.16, 0.5, 0.9),
    ("s_camar3", "seagull-fs263786.mp3", r(S["7a"] + 1.4), 0.39, 0.0, 0.18, 0, 0.05),
    ("s_gelas", "teacup-taps-fs764773.mp3", r(GETAR_7C), 1.38, 0.0, 0.32, 0, 0.2),
    ("s_getar", "low-rumble-fs638914.mp3", r(GETAR_7C - 0.1), 1.7, 10.0, 0.1, 0.2, 0.6),
    ("s_langkah2", "footsteps-sand-fs383490.mp3", r(JALAN_7C), r(DUR - JALAN_7C - 0.3), 12.0, 0.28, 0.1, 1.2),
]

# J-cut di potongan keras ganti tempat: suasana tempat baru masuk POTONG_KERAS dtk sebelum gambarnya dengan fade-in pendek,
# sedangkan suasana lama tetap terpotong di potongan. Hanya suasana utama tiap tempat, bukan efek momen. 
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "..", "tools"))
from j_cut import j_cut, POTONG_KERAS
J_CUT = True
MASUK_SET = {"s_ombak2", "s_burung", "s_studio1", "s_ombak3", "s_angin3", "s_kantor1", "s_studio2", "s_kantor2", "s_studio3", "s_server",
             "s_ombak4", "s_anak2", "s_angin4"}
if J_CUT:
    maju, _ = j_cut(None, potong_keras=POTONG_KERAS)
    SFX = [(sid, fl, r(a - maju), r(d + maju), r(max(0.0, ms - maju)), vol, max(fi, 0.25), fo) if sid in MASUK_SET and a > 0 else
           (sid, fl, a, d, ms, vol, fi, fo) for sid, fl, a, d, ms, vol, fi, fo in SFX]

audio = [f'    <audio id="narasi" class="clip" data-start="0" data-duration="{min(TM["durasi"], DUR)}" data-track-index="10" data-volume="1" src="assets/audio/narasi.wav"></audio>']
lajur = []                                   # lajur Studio: efek yang tumpang tindih tidak berbagi lajur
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
    <title>Kok Ada Rambu Ini? — Jarum Sejarah S005</title>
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
print("frasa:", len(grup), "| efek suara:", len(SFX))
for g in grup:
    print(f'  {g[0]["_awal"]:6.2f}–{g[0]["_akhir"]:6.2f}  ' + " ".join(w["teks"] for w in g))

# cek sintaks JS (2026-11-15: komentar Python "#" bocor ke label.html mematikan seluruh timeline; `hyperframes check` tidak menangkapnya)
if shutil.which("node"):
    cek = ("const fs=require('fs');let n=0;for(const f of process.argv.slice(1)){for(const m of fs.readFileSync(f,'utf8').matchAll(/<script>([\\s\\S]*?)<\\/script>/g))"
           "{try{new Function(m[1])}catch(e){console.log('GALAT JS',f,e.message);n++}}};process.exit(n?1:0)")
    fs_ = [os.path.join(HERE, x) for x in ("index.html", "compositions/teks.html", "compositions/label.html")]
    if subprocess.run(["node", "-e", cek] + fs_).returncode: raise SystemExit("rakit: ada galat sintaks JS")
    print("JS: sintaks OK")
