"""Narasi dari script.id.md (format gaya-tutur) → audio ElevenLabs dengan jeda antar-adegan yang terukur.

Pakai:
  python3 -I tools/narasi.py <folder-video> --cek            # lihat pembagian adegan & jeda, tanpa API
  python3 -I tools/narasi.py <folder-video> [--bagian 1,3]   # bangkitkan suara

Kenapa: Eleven v4 tidak memperpanjang jeda di pergantian paragraf (diukur 2026-11-13: 0,24–0,70 dtk, sama
dengan jeda kalimat). Jadi tiap bagian dibangkitkan utuh (intonasi menyambung), lalu di batas adegan DISISIPKAN hening
sampai panjang jeda = `jeda_dtk` di <channel>/suara.json. Titik sisip = tengah jeda hening alami yang dicari dari energi audio
di sekitar cap waktu ElevenLabs (cap waktu v4 bisa meleset ±0,5 dtk; versi lama memotong pakai cap waktu dan mengiris kata →
terdengar terbata-bata, pemilik 2026-11-13). Tidak ada audio yang dibuang.

Batas di naskah:
  - baris catatan visual "[...]" di antara narasi  → jeda "adegan"
  - baris kosong saja                                 → jeda "paragraf"
  - pergantian bagian (## N.)                         → jeda "bagian"
  - catatan berisi "hening/tanpa suara … N detik"     → hening N detik di titik itu (atau di awal/akhir bagian)
  - "[Pindah: Tempat, waktu. …]"                      → PINDAH tempat/waktu: jeda "pindah" (lebih panjang), adegan
                                                        sesudahnya ditandai `pindah` di timing.json (storyboard memberi
                                                        transisi + shot pembuka). Kalimat pertama sesudahnya harus kalimat
                                                        jembatan (gaya-tutur.md "Tempo & jembatan"); --cek memeriksanya.
  - akhir kalimat (. ? ! …) di dalam adegan           → jeda minimal "kalimat" (bila ada di jeda_dtk; Short tidak)
  baris "Tempo: rapat|sedang|lega" di bagian          → semua jeda bagian itu dikali suara.json tempo_profil (ketegangan → pelepasan)
  "[klaim …]" diabaikan. Tag nada v4 dari baris `Nada TTS: `[...]`` dikirim di depan teks bagian.
Naskah Short (tabel "| # | Detik | Beat | Narasi | …"): satu bagian, tiap baris tabel = satu adegan, kolom Narasi saja yang
dibacakan; tabel lain (daftar periksa, catatan) diabaikan. Jeda & kecepatan dari suara.json → "short" (lebih rapat).
Ucapan: <channel>/suara.json "ucapan" + tabel "## Ucapan TTS" di naskah (naskah menang).

Hasil di <folder-video>/audio/narasi/: bagian-N.wav, narasi.wav (atau narasi-bagian-1-3.wav), timing.json
(adegan + kata dengan waktu di linimasa akhir), raw/ (respons API tersimpan; jalankan ulang dengan jeda lain
tidak memakai kuota).
Kunci: env ELEVENLABS_API_KEY atau ~/.config/elevenlabs/env. Tidak pernah dicetak."""
import argparse, array, base64, hashlib, json, os, pathlib, re, subprocess, sys, urllib.error, urllib.request, wave

SR = 44100
UA = "claude-editor-tts/1.0"
ANGKA = {"satu": 1, "dua": 2, "tiga": 3, "empat": 4, "lima": 5, "enam": 6, "tujuh": 7, "delapan": 8, "sembilan": 9, "sepuluh": 10}


def key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    f = pathlib.Path.home() / ".config/elevenlabs/env"
    if not k and f.exists():
        for line in f.read_text().splitlines():
            if line.startswith("ELEVENLABS_API_KEY="): k = line.split("=", 1)[1].strip().strip("'\"")
    if not k: sys.exit("ElevenLabs: API key tidak ada")
    return k


def channel_cfg(video):
    for d in [video, *video.parents]:
        if (d / "suara.json").exists(): return json.loads((d / "suara.json").read_text())
    sys.exit("suara.json channel tidak ditemukan")


def hening(cue):
    c = cue.lower()
    if "hening" not in c and "tanpa suara" not in c: return None
    m = re.search(r"(\d+(?:[.,]\d+)?|" + "|".join(ANGKA) + r")\s+detik", c)
    if not m: return None
    v = m.group(1)
    return float(ANGKA.get(v, v.replace(",", ".") if v not in ANGKA else 0))


def pindah(cue):
    """'[Pindah: Batavia, sore. …]' → 'Batavia, sore' (isi sampai titik pertama), selain itu None."""
    m = re.match(r"\[\s*pindah\s*:\s*([^\].]+)", cue, re.I)
    return m.group(1).strip() if m else None


KALIMAT = re.compile(r"[.?!…][\"”’)]*\s+(?=[^\sa-z])")


def akhir_kalimat(s):
    """Indeks karakter terakhir tiap akhir kalimat di dalam s (bukan yang terakhir di ujung s)."""
    return [m.start() for m in KALIMAT.finditer(s)]


def parse_short(t):
    """Naskah Short: tabel beat dengan kolom Narasi. Satu bagian, satu adegan per baris."""
    m = re.search(r"Nada TTS: `(\[[^\]]+\])`", t)
    b = {"bagian": "1", "judul": "Short", "nada": m.group(1) if m else "", "adegan": [], "hening_awal": 0.0, "hening_akhir": 0.0}
    rows = t.split("\n")
    hi = next(i for i, l in enumerate(rows) if re.match(r"^\|\s*#\s*\|.*\|\s*Narasi\s*\|", l))
    cols = [c.strip() for c in rows[hi].strip().strip("|").split("|")]
    ni = cols.index("Narasi"); vi = next((i for i, c in enumerate(cols) if c.lower().startswith("teks layar") or c.lower() == "visual"), None)
    for l in rows[hi + 2:]:
        if not l.startswith("|"): break
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) <= ni or not c[ni]: continue
        vis = c[vi] if vi is not None else ""
        hs = [hening(x) for x in re.findall(r"\[[^\]]*\]", vis)]   # "[hening satu detik]" di kolom visual = hening sesudah beat (suasana)
        b["adegan"].append({"teks": c[ni], "visual": vis, "jeda_sesudah": "adegan", "hening": next((h for h in hs if h is not None), None)})
    if b["adegan"]: b["adegan"][-1]["jeda_sesudah"] = "bagian"
    return [b], {}


def is_short(t):
    return re.search(r"^\|\s*#\s*\|.*\|\s*Narasi\s*\|", t, re.M) is not None


def parse(script):
    t = script.read_text()
    body, _, rest = t.partition("## Ucapan TTS")
    uc = dict(re.findall(r"^\| ([^|]+?) \| ([^|]+?) \|$", rest.split("\n## ")[0], re.M))
    uc.pop("Teks", None)
    if is_short(t):
        return parse_short(body)[0], uc
    body = body.split("\n---\n", 1)[1] if "\n---\n" in body else body
    out = []
    for sec in re.split(r"^## ", body, flags=re.M)[1:]:
        lines = sec.splitlines()
        num = lines[0].split(".")[0].strip()
        m = re.search(r"Nada TTS: `(\[[^\]]+\])`", sec)
        b = {"bagian": num, "judul": lines[0].strip(), "nada": m.group(1) if m else "", "adegan": [], "hening_awal": 0.0, "hening_akhir": 0.0}
        mt = re.search(r"^Tempo:\s*(\w+)", sec, re.M)
        if mt: b["tempo"] = mt.group(1).lower()
        cur, cue, pend_h, pend_p = [], "", None, None
        def tutup(jeda):
            b["adegan"].append({"teks": " ".join(cur), "visual": cue, "jeda_sesudah": jeda, "hening": None, "pindah": cur_p})
        cur_p = None
        for l in lines[1:]:
            s = l.strip()
            if s.startswith("Nada TTS") or s.startswith("Tempo:") or s.startswith("[klaim") or s == "---": continue
            if s.startswith("["):
                h = hening(s)
                if h is not None: pend_h = h
                p = pindah(s)
                jeda = "pindah" if p else "adegan"
                if cur:  # tutup adegan sekarang
                    tutup(jeda); cur = []
                elif b["adegan"]:  # catatan visual sesudah baris kosong: tetap pergantian adegan
                    if b["adegan"][-1]["jeda_sesudah"] != "pindah": b["adegan"][-1]["jeda_sesudah"] = jeda
                if p: pend_p = p
                cue = s
                continue
            if not s:
                if cur:
                    tutup("paragraf"); cur = []
                continue
            if pend_h is not None:
                if b["adegan"]: b["adegan"][-1]["hening"] = pend_h
                else: b["hening_awal"] = pend_h
                pend_h = None
            if not cur:
                cur_p, pend_p = pend_p, None
            cur.append(s)
        if cur: tutup("bagian")
        if pend_h is not None: b["hening_akhir"] = pend_h
        if b["adegan"]: b["adegan"][-1]["jeda_sesudah"] = "bagian"
        out.append(b)
    return out, uc


def ucap(s, uc):
    for a, r in sorted(uc.items(), key=lambda x: -len(x[0])): s = s.replace(a, r)
    return s


def tts(text, cfg, raw_dir):
    body = {"text": text, "model_id": cfg["model"], "language_code": cfg.get("language_code", "id"),
            "voice_settings": {"stability": cfg["stability"], "similarity_boost": cfg["similarity"], "speed": cfg.get("speed", 1.0)}}
    h = hashlib.sha1(json.dumps([body, cfg["voice_id"]], sort_keys=True).encode()).hexdigest()[:12]
    p = raw_dir / f"{h}.json"
    if p.exists(): return json.loads(p.read_text()), False
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{cfg['voice_id']}/with-timestamps?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode(), headers={"xi-api-key": key(), "Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=300) as r: d = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {e.code}: {e.read()[:300]!r}")
    raw_dir.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"text": text, "audio_base64": d["audio_base64"], "alignment": d["alignment"]}))
    return json.loads(p.read_text()), True


def pcm(d, raw_dir):
    mp3 = raw_dir / "_tmp.mp3"; mp3.write_bytes(base64.b64decode(d["audio_base64"]))
    b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    mp3.unlink(); a = array.array("h"); a.frombytes(b); return a


def write_wav(p, a):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())


FR = 0.01  # bingkai energi 10 ms


def energi(audio, t0, t1):
    i0, i1 = max(0, int(t0 * SR)), min(len(audio), int(t1 * SR))
    n = max(1, int(FR * SR)); out = []
    for i in range(i0, i1 - n, n):
        s = audio[i:i + n]; out.append((i / SR, (sum(x * x for x in s) / n) ** 0.5))
    return out


def ambang(audio):
    if not hasattr(ambang, "c") or ambang.c[0] is not audio:
        pk = max(1, max(abs(x) for x in audio[::7])); ambang.c = (audio, pk * 0.02)
    return ambang.c[1]


def titik_hening(audio, akhir, awal_berikut):
    """Tengah jeda hening terpanjang di sekitar batas adegan (jendela ±0,6 dtk dari cap waktu); bila tak ada hening,
    bingkai paling pelan."""
    lo, hi = min(akhir, awal_berikut) - 0.6, max(akhir, awal_berikut) + 0.6
    fr = energi(audio, lo, hi); thr = ambang(audio)
    best, run = None, []
    for t, e in fr + [(hi, thr * 10)]:
        if e < thr: run.append(t)
        elif run:
            if best is None or len(run) > len(best): best = run
            run = []
    if best: return (best[0] + best[-1] + FR) / 2
    return min(fr, key=lambda x: x[1])[0] + FR / 2


def panjang_hening(audio, t):
    """Panjang jeda hening alami yang memuat titik t."""
    thr = ambang(audio); n = int(FR * SR); a = b = int(t * SR)
    def pelan(i): s = audio[max(0, i):i + n]; return len(s) and (sum(x * x for x in s) / len(s)) ** 0.5 < thr
    while a - n >= 0 and pelan(a - n): a -= n
    while b + n < len(audio) and pelan(b): b += n
    return (b - a) / SR


def fade(seg, masuk, ms=10):
    n = min(len(seg), int(SR * ms / 1000))
    for i in range(n):
        j = i if masuk else len(seg) - 1 - i
        seg[j] = int(seg[j] * i / n)


def render_bagian(b, uc, cfg, raw_dir):
    """Kembalikan (pcm, daftar adegan dengan waktu lokal, kata lokal, karakter terkirim, baru?)."""
    parts, ranges = [], []
    text = (b["nada"] + " ") if b["nada"] else ""
    for a in b["adegan"]:
        s = ucap(a["teks"], uc)
        if parts: text += "\n\n"
        ranges.append((len(text), len(text) + len(s))); text += s; parts.append(s)
    d, baru = tts(text, cfg, raw_dir)
    al = d["alignment"]; ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    if "".join(ch) != text: sys.exit(f"bagian {b['bagian']}: alignment tidak cocok dengan teks ({len(ch)} vs {len(text)} karakter)")
    audio = pcm(d, raw_dir); dur = len(audio) / SR
    spans = []
    for i0, i1 in ranges:
        idx = [i for i in range(i0, i1) if not ch[i].isspace()]
        spans.append((st[idx[0]], en[idx[-1]]))
    J = jeda_b(cfg, b)
    # Titik potong dicari dari ENERGI audio, bukan dari cap waktu (cap waktu v4 bisa meleset ±0,5 dtk → dulu kata terpotong,
    # terdengar terbata-bata; pemilik 2026-11-13). Tidak ada audio yang dibuang: di titik paling hening antar-adegan
    # (dan antar-kalimat bila jeda_dtk punya "kalimat") hanya DISISIPKAN hening tambahan, dengan fade 10 ms.
    nx = lambda i: next(j for j in range(i, len(ch)) if not ch[j].isspace())
    potong = []  # (detik, target jeda)
    for k in range(len(spans)):
        if J.get("kalimat"):
            for e in akhir_kalimat(parts[k]):
                i = ranges[k][0] + e
                potong.append((titik_hening(audio, en[i], st[nx(i + 1)]), J["kalimat"]))
        if k < len(spans) - 1:
            a = b["adegan"][k]
            potong.append((titik_hening(audio, spans[k][1], spans[k + 1][0]), a["hening"] if a["hening"] is not None else J[a["jeda_sesudah"]]))
    potong.sort()
    out = array.array("h", [0] * int(b["hening_awal"] * SR))
    geser = [(0.0, len(out) / SR)]  # (sejak detik asli, tambahan waktu)
    c0 = 0.0
    for c, target in potong + [(dur, None)]:
        seg = audio[int(c0 * SR):int(c * SR)]
        if c0 > 0: fade(seg, masuk=True)
        if target is not None: fade(seg, masuk=False)
        out.extend(seg)
        if target is not None:
            tambah = int(max(0.0, target - panjang_hening(audio, c)) * SR)
            out.extend(array.array("h", [0] * tambah))
            geser.append((c, len(out) / SR - c))
        c0 = c
    off = lambda t: next(g for s0, g in reversed(geser) if t >= s0)
    sc, words = [], []
    for k, (a, (t0, t1)) in enumerate(zip(b["adegan"], spans)):
        i0, i1 = ranges[k]; w, ws = "", None
        for i in range(i0, i1 + 1):
            if i < i1 and not ch[i].isspace():
                if ws is None: ws = st[i]
                w += ch[i]; we = en[i]
            elif w:
                g = off(ws)  # satu kata tidak pernah terbelah oleh sisipan
                words.append({"kata": w, "mulai": round(ws + g, 3), "selesai": round(we + g, 3)}); w, ws = "", None
        sc.append({"bagian": b["bagian"], "adegan": k + 1, "visual": a["visual"], "teks": a["teks"],
                   "mulai": round(t0 + off(t0), 3), "selesai": round(t1 + off(t0), 3), "jeda_sesudah": a["jeda_sesudah"],
                   **({"tempo": b["tempo"]} if b.get("tempo") else {}),
                   **({"pindah": a["pindah"]} if a.get("pindah") else {})})
        sc[-1]["selesai"] = max(sc[-1]["selesai"], words[-1]["selesai"])
    out.extend(array.array("h", [0] * int(b["hening_akhir"] * SR)))
    return out, sc, words, len(text), baru


def jeda_b(cfg, b):
    """jeda_dtk untuk bagian b, dikali profil `Tempo:` bagian itu (suara.json → tempo_profil). Hening eksplisit & jeda antar-bagian tidak dikali."""
    J = dict(cfg["jeda_dtk"]); t = b.get("tempo")
    if t:
        prof = cfg.get("tempo_profil", {})
        if t not in prof: sys.exit(f"bagian {b['bagian']}: Tempo '{t}' tidak ada di suara.json tempo_profil {list(prof)}")
        for k in ("kalimat", "paragraf", "adegan", "pindah"):
            if k in J: J[k] = round(J[k] * prof[t], 2)
    return J


def jeda_bagian(cfg, b):
    J = cfg["jeda_dtk"]
    return max(J["bagian"], J.get("pindah", 0)) if b["adegan"] and b["adegan"][0].get("pindah") else J["bagian"]


# Patokan video panjang ada di suara.json → patokan_panjang (titik awal, evaluasi ulang setelah 3 video). Nilai di sini cadangan saja.
# wpm_efektif = kecepatan narator termasuk jeda alami antar-kalimat (±0,3–0,5 dtk), tanpa jeda sisipan
# (Finn eleven_v4 speed 1.1: 1165 kata dalam 548,6 dtk dikurangi ±52 dtk sisipan → ±141). Ukur ulang bila narator/model berganti.
PATOKAN = {"kata_per_menit": [108, 125], "maks_kata_per_menit_bagian": 132, "pindah_per_menit": 2.5, "bolak_balik_naskah_dtk": 45,
           "wpm_efektif": {"nilai": 141, "pada_speed": 1.1}}
JEDA_KALIMAT_ALAMI = 0.4
SEDIA = re.compile(r"\b(sementara itu|kembali ke|di (?:saat|waktu|hari) yang sama|pada (?:saat|waktu) yang sama|"
                   r"(?:beberapa|puluhan|ratusan|\d+) (?:menit|jam|hari|minggu|bulan|tahun) (?:kemudian|sebelumnya|sesudahnya)|"
                   r"keesokan|malam itu|pagi itu|sore itu|siang itu|hari itu|jauh dari|kilometer dari|pukul|jam \d)", re.I)


# Naskah Short (series/shorts.md "Aturan naskah"): pemeriksaan otomatis tambahan. Butir yang tidak bisa dicek mesin
# (penutup menjawab hook dengan bahasa sehari-hari, istilah teknis diberi pembanding akrab) ada di skill /naskah-short.
ANGKA_KATA = re.compile(r"\b(dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas|\w+belas|\w*puluh|\w*ratus|\w*ribu|juta|miliar|"
                        r"triliun|setengah|separuh)\b", re.I)
ANGKA_DIGIT = re.compile(r"(?<![\w-])(?!(?:1[5-9]|20)\d\d\b)\d+(?:[.,]\d+)?(?![\w-]*[A-Za-z])")
CTA = re.compile(r"\b(halo|hai|guys|teman-teman|sobat|subscribe|langganan|like|komen(?:tar)?|follow|ikuti|share|bagikan|part \d|bagian \d|"
                 r"nantikan|jangan lupa|tonton sampai)\b", re.I)


def cek_short_naskah(b, wpm, J, ps=None):
    k0, k1 = (ps or {}).get("kata", [110, 150])
    teks = [s["teks"] for s in b["adegan"]]; semua = " ".join(teks)
    kata = len(semua.split()); hook = re.split(r"(?<=[?!.…])\s+", teks[0])[0] if teks else ""
    # Pola "peristiwa dulu" (channels/gara-gara/uji-hook.md, Tes A 2026-11-21): beat 1 = momen kejadian sebagai pernyataan
    # ("2010. Hampir tiap minggu, tabung melon meledak di dapur."), lalu "gara-gara itu…" ≤6 dtk. Hook = beat 1 sampai "gara-gara".
    # Tes C (uji-hook.md, 2026-11-24): "Pernah mikir nggak…", "Bayangin kamu…", "Kamu kira…" = pola pertanyaan/ajakan, batas jawaban 10 dtk.
    POLA_C = r"(pernah mikir|bayangin|bayangkan|kamu kira)\b"
    peristiwa = bool(teks) and not re.match(r"(kenapa|tahukah kamu)\b|" + POLA_C, hook, re.I)
    if peristiwa: hook = re.split(r"\bgara-gara\b", teks[0], flags=re.I)[0].strip()
    per = []
    print(f"  NASKAH SHORT: {kata} kata · hook {len(hook.split())} kata: \"{hook}\"")
    if not k0 <= kata <= k1: per.append(f"{kata} kata di luar {k0}–{k1}")
    if len(hook.split()) > 12: per.append(f"hook {len(hook.split())} kata > 12")
    if peristiwa:
        print("  · hook \"peristiwa dulu\" (uji-hook.md): detik 0 = momen dramatis sudah bergerak + teks besar + SFX, tanpa pembuka tenang")
        if hook.endswith("?"): per.append("hook peristiwa harus pernyataan kejadian, bukan pertanyaan")
    elif not (re.match(r"kenapa\b", hook, re.I) and re.search(r"\bpadahal\b", hook, re.I) and hook.endswith("?")):
        if re.match(r"tahukah kamu\b", hook, re.I): print("  · hook \"Tahukah kamu\": klaim anehnya harus selesai di kalimat yang sama")
        elif re.match(POLA_C, hook, re.I): print("  · hook Tes C (uji-hook.md): " + hook.split(",")[0])
        else: per.append("hook bukan pola \"Kenapa … padahal …?\" (atau \"Tahukah kamu, …\")")
    batas = 6 if peristiwa else 10
    t = 0.0; jwb = None
    for s in b["adegan"]:
        m = re.search(r"\bgara-gara\b", s["teks"], re.I)
        if m: jwb = t + len(s["teks"][:m.start()].split()) / wpm * 60; break
        t += len(s["teks"].split()) / wpm * 60 + J["adegan"]
    if jwb is None: per.append("tidak ada \"gara-gara …\" (jawaban inti)")
    elif jwb > batas: per.append(f"jawaban \"gara-gara\" baru di ±{jwb:.0f} dtk (> {batas})")
    else: print(f"  · jawaban \"gara-gara\" di ±{jwb:.0f} dtk")
    ang = [m.group(0) for m in ANGKA_KATA.finditer(semua)] + [m.group(0) for m in ANGKA_DIGIT.finditer(semua)]
    if len(ang) > 3: per.append(f"{len(ang)} angka di luar tahun (> 3): {', '.join(ang)}")
    else: print(f"  · angka di luar tahun: {len(ang)} ({', '.join(ang) or '-'})")
    # Tes B (uji-hook.md): ajakan komentar boleh di kalimat terakhir beat terakhir (pemilik 2026-11-24, S011)
    akhir = re.split(r"(?<=[?!.…])\s+", teks[-1].strip())[-1] if teks else ""
    tanpa_akhir = semua[: len(semua) - len(akhir)] if akhir and semua.endswith(akhir) else semua
    if akhir and tanpa_akhir is not semua and CTA.search(akhir): print(f"  · ajakan di kalimat terakhir (Tes B): \"{akhir}\"")
    cta = sorted({m.group(0).lower() for m in CTA.finditer(tanpa_akhir)})
    if cta: per.append("sapaan/CTA: " + ", ".join(cta))
    for p_ in per: print("  ⚠", p_)


def cek(secs, uc, cfg, short):
    kata = jeda = kal = 0; pindah_ = []; per_bagian = []; lalu = []
    P = {**PATOKAN, **cfg.get("patokan_panjang", {})}; we = P["wpm_efektif"]
    if short: we = cfg.get("wpm_efektif", we)   # Short: kalibrasi sendiri (suara.json → short.wpm_efektif)
    wpm = we["nilai"] * cfg.get("speed", 1.0) / we["pada_speed"]
    lo, hi = P["kata_per_menit"]; pm = P["pindah_per_menit"]
    for i, b in enumerate(secs):
        J = jeda_b(cfg, b); k0, j0 = kata, jeda
        if i: jeda += jeda_bagian(cfg, b)
        jeda += b["hening_awal"] + b["hening_akhir"]
        print(f"## {b['judul']}  nada {b['nada'] or '-'}  tempo {b.get('tempo', '-')}" + (f"  hening awal {b['hening_awal']}s" if b["hening_awal"] else ""))
        for k, s in enumerate(b["adegan"], 1):
            if k > 1 and re.match(r"(lalu|kemudian|selanjutnya|setelah itu|sesudah itu)\b", s["teks"], re.I):
                lalu.append(f"{b['bagian']}.{k} \"{s['teks'][:40]}\"")
            n = len(s["teks"].split()); nk = len(akhir_kalimat(s["teks"]))
            if s.get("pindah"):
                kal1 = re.split(r"(?<=[.?!…])\s+", s["teks"])[0]
                kunci = [w for w in re.findall(r"\w{4,}", s["pindah"].lower()) if w in kal1.lower()]
                ok = bool(kunci or SEDIA.search(kal1))
                pindah_.append((b["bagian"], k, s["pindah"], kal1, ok, kata / wpm * 60 + jeda))
                print(f"  ▶ PINDAH: {s['pindah']}  — jembatan: {'ya' if ok else 'BELUM JELAS'}: \"{kal1[:80]}\"")
            kata += n; kal += nk
            if k < len(b["adegan"]):
                jeda += s["hening"] if s["hening"] is not None else J[s["jeda_sesudah"]]
            jeda += nk * max(0.0, J.get("kalimat", 0) - JEDA_KALIMAT_ALAMI)
            j = f"hening {s['hening']}s" if s["hening"] is not None else f"{s['jeda_sesudah']} {J[s['jeda_sesudah']]}s"
            print(f"  {k:2}. {s['teks'][:70]:70} → {j}")
        if b["hening_akhir"]: print(f"  hening akhir {b['hening_akhir']}s")
        d = (kata - k0) / wpm * 60 + (jeda - j0)
        per_bagian.append((b["judul"][:38], b.get("tempo", "-"), d, (kata - k0) / d * 60 if d else 0))
    n = sum(len(ucap(s["teks"], uc)) for b in secs for s in b["adegan"])
    print(f"±{n} karakter ke ElevenLabs")
    bicara = kata / wpm * 60
    total = bicara + jeda
    print(f"\nPERKIRAAN TEMPO: {kata} kata, bicara (dgn jeda alami) ±{bicara:.0f} dtk + jeda sisipan ±{jeda:.0f} dtk "
          f"= ±{total / 60:.1f} mnt · ±{kata / total * 60:.0f} kata/mnt keseluruhan")
    if short:   # patokan Short sendiri (suara.json → short.patokan); patokan video panjang tidak berlaku
        ps = cfg.get("patokan", {}); lo_s, hi_s = ps.get("kata_per_menit", [125, 165]); d0, d1 = ps.get("durasi_narasi_dtk", [40, 78])
        ws = kata / total * 60
        print(f"  patokan Short: {lo_s}–{hi_s} kata/mnt, narasi {d0}–{d1} dtk")
        if not lo_s <= ws <= hi_s: print(f"  ⚠ ±{ws:.0f} kata/mnt di luar {lo_s}–{hi_s}")
        if not d0 <= total <= d1: print(f"  ⚠ narasi ±{total:.0f} dtk di luar {d0}–{d1}")
        if lalu: print(f"  ⚠ {len(lalu)} beat dibuka \"Lalu/Kemudian\" (pakai sebab/belokan: karena itu, tapi, makanya): " + "; ".join(lalu[:6]))
        cek_short_naskah(secs[0], wpm, jeda_b(cfg, secs[0]), ps)
        return
    w = kata / total * 60
    print("  per bagian:")
    for j, t, d, bw in per_bagian:
        print(f"    {j:38} tempo {t:6} ±{d:4.0f} dtk  ±{bw:3.0f} kata/mnt")
    tempos = {t for _, t, _, _ in per_bagian}
    if len(secs) >= 4 and len(tempos) < 2:
        print("  ⚠ semua bagian bertempo sama: beri `Tempo: rapat` di bagian tegang dan `Tempo: lega` sesudah puncak / di penutup "
              "(ketegangan → pelepasan, gaya-tutur.md \"Teknik cerita\")")
    for j, t, d, bw in per_bagian:
        if bw > P["maks_kata_per_menit_bagian"]:
            print(f"  ⚠ bagian \"{j}\" ±{bw:.0f} kata/mnt > {P['maks_kata_per_menit_bagian']} (bagian rapat pun jangan terburu-buru)")
    if lalu:
        print(f"  ⚠ {len(lalu)} adegan dibuka \"Lalu/Kemudian\" (urutan 'dan lalu', bukan 'tapi/karena itu'): " + "; ".join(lalu[:6]))
    if w > hi: print(f"  ⚠ {w:.0f} kata/mnt > {hi}: terlalu cepat untuk video panjang (gaya-tutur.md \"Tempo & jembatan\"). "
                     f"Tambah jeda/kalimat pendek atau kurangi kata.")
    if w < lo: print(f"  ⚠ {w:.0f} kata/mnt < {lo}: mulai terasa lambat; kurangi jeda.")
    print(f"  {len(pindah_)} pindah tempat/waktu (±{len(pindah_) / (total / 60):.1f}/mnt, batas {pm})")
    if len(pindah_) / (total / 60) > pm: print("  ⚠ terlalu sering pindah: kelompokkan adegan per tempat")
    tempat = [re.split(r"[,;]", p[2])[0].strip().lower() for p in pindah_]
    for i in range(2, len(tempat)):
        if tempat[i] == tempat[i - 2] and tempat[i] != tempat[i - 1] and pindah_[i][5] - pindah_[i - 2][5] < P["bolak_balik_naskah_dtk"]:
            print(f"  ⚠ bolak-balik {tempat[i - 2]} → {tempat[i - 1]} → {tempat[i]} dalam {pindah_[i][5] - pindah_[i - 2][5]:.0f} dtk")
    for p in pindah_:
        if not p[4]: print(f"  ⚠ bagian {p[0]} adegan {p[1]} pindah ke \"{p[2]}\" tanpa kalimat jembatan yang jelas")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--bagian", default=""); ap.add_argument("--cek", action="store_true")
    a = ap.parse_args()
    video = pathlib.Path(a.video).resolve(); cfg = channel_cfg(video)
    if is_short((video / "script.id.md").read_text()):  # Short: jeda & kecepatan sendiri
        cfg = {**cfg, **cfg.get("short", {})}
    secs, uc_script = parse(video / "script.id.md")
    uc = {**cfg.get("ucapan", {}), **uc_script}
    if a.bagian: secs = [s for s in secs if s["bagian"] in a.bagian.split(",")]
    if a.cek:
        cek(secs, uc, cfg, is_short((video / "script.id.md").read_text())); return
    od = video / "audio" / "narasi"; raw = od / "raw"; od.mkdir(parents=True, exist_ok=True)
    full, scenes, words, sent = array.array("h"), [], [], 0
    for i, b in enumerate(secs):
        p, sc, ws, n, baru = render_bagian(b, uc, cfg, raw)
        sent += n if baru else 0
        write_wav(od / f"bagian-{b['bagian']}.wav", p)
        if i: full.extend(array.array("h", [0] * int(jeda_bagian(cfg, b) * SR)))
        off = len(full) / SR
        for s in sc: s["mulai"] = round(s["mulai"] + off, 3); s["selesai"] = round(s["selesai"] + off, 3)
        for w in ws: w["mulai"] = round(w["mulai"] + off, 3); w["selesai"] = round(w["selesai"] + off, 3)
        full.extend(p); scenes += sc; words += ws
        print(f"bagian {b['bagian']}: {len(sc)} adegan, {len(p) / SR:.1f} dtk" + (" (baru)" if baru else " (dari raw)"))
    name = "narasi.wav" if not a.bagian else f"narasi-bagian-{a.bagian.replace(',', '-')}.wav"
    write_wav(od / name, full)
    tj = od / ("timing.json" if not a.bagian else f"timing-bagian-{a.bagian.replace(',', '-')}.json")
    tj.write_text(json.dumps({"suara": cfg["nama"], "model": cfg["model"], "jeda_dtk": cfg["jeda_dtk"], "durasi": round(len(full) / SR, 2),
                              "adegan": scenes, "kata": words}, ensure_ascii=False, indent=2))
    print(f"{name}: {len(full) / SR:.1f} dtk · {tj.name} · {sent} karakter baru terpakai")
    if not a.bagian:  # laporan tempo (gaya-tutur.md "Tempo & jembatan")
        sys.stdout.flush()
        subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).with_name("cek_tempo.py")), str(video), "--narasi"])


if __name__ == "__main__":
    main()
