"""Pass detail bahan untuk semua set (pemilik 2026-11-21: "buat sedetail mungkin semuanya").

Dijalankan sesudah set dibangun (adegan_kokpit.py). Mengubah bahan yang sudah ada berdasarkan awalan namanya:
- kain (baju, celana, syal, sarung kursi, gorden, sofa): serat halus + variasi warna lembut, tidak lagi seperti plastik
- kulit: sedikit tembus cahaya (subsurface) + rona tak rata yang sangat halus
- rambut: alur helai memanjang + kilau lembut
- sepatu: mengilap
- dinding/pintu/kusen/logam dapur/bagasi: noda pemakaian samar + permukaan tidak rata halus
Bahan bergambar (layar, kalender, tekstur foto), kaca, emisi, mata, dan garis tepi tidak disentuh.
"""
import bpy

KAIN = ("baju_", "celana_", "syal", "sarung_kepala", "gorden", "sofa", "tirai_", "kain")
KULIT = ("kulit_",)
RAMBUT = ("rambut_", "alis_", "kumis_", "jenggot_")
SEPATU = ("sepatu_",)
PAKAI = ("dinding", "tembok", "daun_pintu", "kusen", "logam_dapur", "logam_gelap", "bin_", "plafon", "pintu_toilet", "dinding_toilet",
         "panel_daun", "pintu_l1", "rangka_kursi", "papan_bodi", "meja_dapur", "rak", "meja", "kursi_lipat", "kayu", "sekat", "pelat", "plat")
LEWATI = ("outline", "garis_tepi", "mata", "pupil", "kilau", "kaca", "layar", "led", "tv_", "kal_", "lampu", "neon", "jendela", "emisi")


def _bsdf(m):
    if not m or not m.use_nodes or not m.node_tree: return None
    for n in m.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED": return n
    return None


def _emisif(b):
    try: return b.inputs["Emission Strength"].default_value > 0.01 or b.inputs["Emission Strength"].is_linked
    except KeyError: return False


def _masuk(nt, b, nama_input):
    """Kembalikan socket keluaran yang kini mengisi input (atau None + nilai default)."""
    inp = b.inputs[nama_input]
    if inp.is_linked: return inp.links[0].from_socket, None
    return None, tuple(inp.default_value)


def _kalikan_warna(m, b, fac_sock, gelap=0.85):
    """Base Color ← Base Color × lerp(1, gelap, fac)."""
    nt = m.node_tree; N = nt.nodes; L = nt.links
    src, nilai = _masuk(nt, b, "Base Color")
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    if src is not None: L.new(src, mix.inputs[6])
    else: mix.inputs[6].default_value = nilai
    mix.inputs[7].default_value = (gelap, gelap, gelap, 1)
    L.new(fac_sock, mix.inputs["Factor"])
    L.new(mix.outputs[2], b.inputs["Base Color"])


def _benjol(m, b, tinggi_sock, kuat=0.15, jarak=0.002):
    nt = m.node_tree; N = nt.nodes; L = nt.links
    if b.inputs["Normal"].is_linked:
        lama = b.inputs["Normal"].links[0].from_socket
    else: lama = None
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = kuat; bp.inputs["Distance"].default_value = jarak
    L.new(tinggi_sock, bp.inputs["Height"])
    if lama is not None: L.new(lama, bp.inputs["Normal"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])


def _koord(nt):
    tc = nt.nodes.new("ShaderNodeTexCoord"); return tc.outputs["Object"]


def kain(m, b):
    nt = m.node_tree; N = nt.nodes; L = nt.links; co = _koord(nt)
    serat = N.new("ShaderNodeTexWave"); serat.wave_type = "BANDS"; serat.inputs["Scale"].default_value = 260
    serat.inputs["Distortion"].default_value = 2.0; serat.inputs["Detail"].default_value = 1.0; L.new(co, serat.inputs["Vector"])
    serat2 = N.new("ShaderNodeTexWave"); serat2.wave_type = "BANDS"; serat2.bands_direction = "Y"; serat2.inputs["Scale"].default_value = 260
    L.new(co, serat2.inputs["Vector"])
    anyam = N.new("ShaderNodeMath"); anyam.operation = "MULTIPLY"; L.new(serat.outputs["Fac"], anyam.inputs[0]); L.new(serat2.outputs["Fac"], anyam.inputs[1])
    _benjol(m, b, anyam.outputs[0], kuat=0.12, jarak=0.0015)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9; nz.inputs["Detail"].default_value = 4; L.new(co, nz.inputs["Vector"])
    rp = N.new("ShaderNodeMapRange"); rp.inputs["From Min"].default_value = 0.35; rp.inputs["From Max"].default_value = 0.75
    L.new(nz.outputs["Fac"], rp.inputs["Value"])
    _kalikan_warna(m, b, rp.outputs["Result"], gelap=0.86)          # lipatan/pudar lembut
    try: b.inputs["Sheen Weight"].default_value = 0.35; b.inputs["Sheen Roughness"].default_value = 0.4
    except KeyError: pass
    b.inputs["Roughness"].default_value = max(b.inputs["Roughness"].default_value, 0.8)


def kulit(m, b):
    nt = m.node_tree; N = nt.nodes; L = nt.links; co = _koord(nt)
    try:
        b.inputs["Subsurface Weight"].default_value = 0.18
        b.inputs["Subsurface Radius"].default_value = (1.0, 0.45, 0.25)
        b.inputs["Subsurface Scale"].default_value = 0.03
    except KeyError: pass
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 14; nz.inputs["Detail"].default_value = 3; L.new(co, nz.inputs["Vector"])
    rp = N.new("ShaderNodeMapRange"); rp.inputs["From Min"].default_value = 0.45; rp.inputs["From Max"].default_value = 0.7
    L.new(nz.outputs["Fac"], rp.inputs["Value"])
    _kalikan_warna(m, b, rp.outputs["Result"], gelap=0.95)
    pori = N.new("ShaderNodeTexNoise"); pori.inputs["Scale"].default_value = 420; L.new(co, pori.inputs["Vector"])
    _benjol(m, b, pori.outputs["Fac"], kuat=0.04, jarak=0.0005)
    b.inputs["Roughness"].default_value = 0.5


def rambut(m, b):
    nt = m.node_tree; N = nt.nodes; L = nt.links; co = _koord(nt)
    helai = N.new("ShaderNodeTexWave"); helai.wave_type = "BANDS"; helai.bands_direction = "X"; helai.inputs["Scale"].default_value = 90
    helai.inputs["Distortion"].default_value = 4.0; helai.inputs["Detail"].default_value = 3.0; L.new(co, helai.inputs["Vector"])
    _benjol(m, b, helai.outputs["Fac"], kuat=0.3, jarak=0.002)
    rp = N.new("ShaderNodeMapRange"); rp.inputs["From Min"].default_value = 0.3; rp.inputs["From Max"].default_value = 0.9
    L.new(helai.outputs["Fac"], rp.inputs["Value"])
    _kalikan_warna(m, b, rp.outputs["Result"], gelap=0.78)
    b.inputs["Roughness"].default_value = 0.42
    try: b.inputs["Coat Weight"].default_value = 0.15; b.inputs["Coat Roughness"].default_value = 0.3
    except KeyError: pass


def sepatu(m, b):
    b.inputs["Roughness"].default_value = 0.22
    try: b.inputs["Coat Weight"].default_value = 0.4
    except KeyError: pass


def pakai(m, b):
    """Noda pemakaian samar (lebih banyak di bagian bawah) + permukaan tidak rata halus."""
    nt = m.node_tree; N = nt.nodes; L = nt.links; co = _koord(nt)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.5; nz.inputs["Detail"].default_value = 8; nz.inputs["Roughness"].default_value = 0.65
    L.new(co, nz.inputs["Vector"])
    rp = N.new("ShaderNodeMapRange"); rp.inputs["From Min"].default_value = 0.5; rp.inputs["From Max"].default_value = 0.78
    L.new(nz.outputs["Fac"], rp.inputs["Value"])
    _kalikan_warna(m, b, rp.outputs["Result"], gelap=0.88)
    gores = N.new("ShaderNodeTexNoise"); gores.inputs["Scale"].default_value = 60; gores.inputs["Detail"].default_value = 2
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, 12.0); L.new(co, mp.inputs["Vector"]); L.new(mp.outputs["Vector"], gores.inputs["Vector"])
    _benjol(m, b, gores.outputs["Fac"], kuat=0.06, jarak=0.001)
    # kilap tidak rata (bekas sentuhan)
    rr = N.new("ShaderNodeMapRange"); L.new(nz.outputs["Fac"], rr.inputs["Value"])
    r0 = b.inputs["Roughness"].default_value
    if not b.inputs["Roughness"].is_linked:
        rr.inputs["To Min"].default_value = max(0.05, r0 - 0.12); rr.inputs["To Max"].default_value = min(1.0, r0 + 0.08)
        L.new(rr.outputs["Result"], b.inputs["Roughness"])


def jalankan():
    n = {"kain": 0, "kulit": 0, "rambut": 0, "sepatu": 0, "pakai": 0}
    for m in list(bpy.data.materials):
        nm = m.name.lower()
        if any(k in nm for k in LEWATI) or m.get("_detail"): continue
        b = _bsdf(m)
        if b is None or _emisif(b): continue
        if any(t.type == "TEX_IMAGE" for t in m.node_tree.nodes): continue
        for awal, fn, kunci in ((KULIT, kulit, "kulit"), (RAMBUT, rambut, "rambut"), (SEPATU, sepatu, "sepatu"), (KAIN, kain, "kain"), (PAKAI, pakai, "pakai")):
            if nm.startswith(awal) or (kunci in ("kain", "pakai") and any(a in nm for a in awal)):
                fn(m, b); m["_detail"] = 1; n[kunci] += 1
                break
    print("detail bahan:", n)
