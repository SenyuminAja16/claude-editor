"""Pustaka bersama untuk alat-alat studio (cek_naskah, cek_kepatuhan, cek_sumber, status, catat_metrik, reviu_ustaz).

Hanya stdlib. Semua path relatif terhadap REPO.
"""
import json, pathlib, re

REPO = pathlib.Path(__file__).resolve().parents[1]
CH = REPO / "channels"
STATUSES = ["riset", "naskah", "storyboard", "produksi", "qa", "review", "siap-upload", "tayang"]
# kata/detik terukur dari TTS pilot Jepang (Ardi +18% / Andrew +8%, termasuk jeda antar-adegan)
WPS = {"id": 2.37, "en": 2.91}
DUR_DEFAULT, DUR_MAX = (60, 90), 120


def jload(p, default=None):
    p = pathlib.Path(p)
    return json.loads(p.read_text()) if p.exists() else ({} if default is None else default)


def L(v, lang):
    return v.get(lang, "") if isinstance(v, dict) else (v or "")


def words(t):
    return re.findall(r"\w+", t or "")


def videos(pilar=None):
    pats = [f"{pilar}/videos/*"] if pilar else ["*/videos/*"]
    out = []
    for pat in pats:
        for p in sorted(CH.glob(pat)):
            if p.is_dir() and re.match(r"[LS]?\d{3}-", p.name):
                out.append(p)
    return out


def video(p):
    """Muat satu video: meta, script.json, build-*.json, nomor, pilar, seri."""
    p = pathlib.Path(p).resolve()
    meta = jload(p / "meta.json")
    cfg = jload(p / "composition/script.json")
    return {"dir": p, "name": p.name, "num": int(re.match(r"[LS]?(\d{3})", p.name).group(1)), "pilar": p.parents[1].name,
            "series": cfg.get("series") or meta.get("series"), "meta": meta, "cfg": cfg,
            "build": {g: jload(p / f"composition/build-{g}.json") for g in ("id", "en")}}


def channels_of(pilar):
    """{lang: (slug, channel.json)} untuk satu pilar."""
    out = {}
    for f in sorted((CH / pilar).glob("*/channel.json")):
        c = json.loads(f.read_text())
        out[c["language"]] = (f.parent.name, c)
    return out


def wps(pilar, lang):
    """Kata/detik (termasuk jeda antar-adegan) untuk perkiraan durasi: channel.json → voice.wps, bila tidak ada → WPS (Edge)."""
    c = channels_of(pilar).get(lang, (None, {}))[1]
    return (c.get("voice") or {}).get("wps") or WPS[lang]


def series_duration(pilar, seri):
    """Rentang durasi (min, max) dari baris 'Durasi a–b dtk' di series/<seri>.md; cadangan 60–90."""
    f = CH / pilar / "series" / f"{seri}.md"
    if f.exists():
        m = re.search(r"Durasi\s*:?\s*(\d+)\s*[–-]\s*(\d+)\s*(?:dtk|detik)", f.read_text())
        if m:
            return int(m.group(1)), int(m.group(2))
    return DUR_DEFAULT


def series_rules(pilar, seri):
    """Aturan struktur per seri dari series/<seri>.md (opsional, 2026-11-11 format v2):
    'Batas keras N dtk' · 'Maks N kata' · 'Jawaban maks N%' · 'Urutan beat: a → b → …' · 'CTA bersuara: tidak' · 'Format: 16:9' (baris sendiri)."""
    f = CH / pilar / "series" / f"{seri}.md"
    t = f.read_text() if f.exists() else ""
    r = {}
    if m := re.search(r"Batas keras\s*:?\s*(\d+)\s*dtk", t): r["max"] = int(m.group(1))
    if m := re.search(r"Maks\.?\s*(\d+)\s*kata", t): r["kata"] = int(m.group(1))
    if m := re.search(r"Jawaban maks\.?\s*(\d+)\s*%", t): r["jawaban"] = int(m.group(1)) / 100
    if m := re.search(r"Urutan beat\s*:\s*([a-z →>-]+)", t):
        r["urutan"] = [x for x in re.split(r"\s*(?:→|->)\s*", m.group(1).strip()) if x]
    if re.search(r"CTA bersuara\s*:\s*tidak", t, re.I): r["cta"] = False
    if m := re.search(r"^Format\s*:\s*(16:9|9:16)\s*$", t, re.M): r["format"] = m.group(1)
    return r


def vo_scenes(cfg, lang):
    return [s for s in cfg.get("scenes", []) if s.get("lang", lang) == lang and L(s.get("vo", {}), lang)]


def ordered(cfg, lang):
    order = (cfg.get("order") or {}).get(lang)
    sc = {s["id"]: s for s in cfg.get("scenes", [])}
    if order:
        return [sc[i] for i in order if i in sc]
    return [s for s in cfg.get("scenes", []) if s.get("lang", lang) == lang]


def research_claims(vdir):
    """{nomor: {'text', 'urls', 'kekuatan', 'bagian'}} dari research.md (format '12. klaim — sumber — kuat')."""
    f = pathlib.Path(vdir) / "research.md"
    out, sec, part = {}, None, ""
    if not f.exists():
        return out
    for line in f.read_text().splitlines():
        if line.startswith("## "):
            sec = line[3:].strip().lower()
            continue
        if sec != "klaim":
            continue
        if line.startswith("### "):
            part = line[4:].strip()
            continue
        m = re.match(r"\s*(\d+)\.\s+(.*)", line)
        if m:
            t = m.group(2)
            k = re.search(r"—\s*(kuat|sedang|lemah)\b", t)
            out[int(m.group(1))] = {"text": t, "urls": re.findall(r"https?://[^\s),;]+", t),
                                    "kekuatan": k.group(1) if k else None, "bagian": part}
    return out


def hook_rows(hooks_md):
    """{kode_baris: pola} dari tabel bank hook di hooks.md. Pola = kolom 2 bila berbentuk kode (P3/S1/L5/K2), selain itu kode baris."""
    out = {}
    f = pathlib.Path(hooks_md)
    if not f.exists():
        return out
    for line in f.read_text().splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or set(cells[0]) <= set("-: "):
            continue
        code = cells[0].replace("~~", "")
        if not re.fullmatch(r"[A-Z]{0,3}-?\d{1,2}", code):
            continue
        pm = re.match(r"([A-Z]\d{1,2})\b", cells[1])
        out[code] = pm.group(1) if pm else code
    return out


def hooks_file(pilar, lang):
    ch = channels_of(pilar).get(lang)
    return CH / pilar / ch[0] / "hooks.md" if ch else None


def report(vdir, name, title, rows):
    """Tulis renders/<name>.md dan kembalikan teksnya. rows = [(level, pesan)]."""
    text = "\n".join([f"# {title} — {pathlib.Path(vdir).name}", ""] + [f"- **{lv}** {msg}" for lv, msg in rows]) + "\n"
    (pathlib.Path(vdir) / "renders").mkdir(exist_ok=True)
    (pathlib.Path(vdir) / "renders" / f"{name}.md").write_text(text)
    return text
