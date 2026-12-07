"""Uji alat malam suasana.py: mengintip lewat celah gedek ke halaman berkabut dengan obor; teplok di dalam."""
import sys, os, math
_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))
import bpy
from kit import *
from tokoh import *
from suasana import *
OUT = os.path.join(_ROOT, "tools/.cache/b3d/uji-upgrade-visual")
reset(); setup_render(res=(540, 960), samples=24, frames=(1, 30)); mode_halus(30)
box("tanah", (40, 40, 0.1), (0, 8, -0.05), mat_foto("tanah", "Ground054", 0.4, kotor=0.5), bevel=0)
gedek("dinding", 3.0, 2.6, (0, 0, 1.3), celah=(0.05, 0.22, 0.6, 2.1))
box("lantai_dalam", (3, 3, 0.05), (0, -1.5, 0.0), mat_foto("papan", "Planks037A", 0.8, kotor=0.4), bevel=0)
teplok("teplok", (0.9, -0.25, 1.2))
for i, x in enumerate((-1.2, 0.4, 1.8)):
    obor(f"obor{i}", (x, 6 + i * 0.8, 0), 1.7)
rumah("rumah_sebrang", (0.5, 11, 0), 5, 4, 2.8, mat_foto("tembok", "Plaster007", 0.5, kotor=0.6), mat_seng("a", 0.8), emper=True)
for i in range(3): kelapa(f"kelapa{i}", (-4 + i * 4, 15 + i, 0), 7)
P = tokoh("Pak", (0.2, 7.0, 0), 0.0, baju="#3d5f8a", halus=True, garis=0.015); hidup(P, 1, 30)
langit("sore", kuat=0.08)
bulan = bpy.data.objects.new("bulan", bpy.data.lights.new("bulan", "SUN")); link(bulan)
bulan.data.energy = 0.35; bulan.data.color = lin("#9fb4ff"); bulan.rotation_euler = (math.radians(60), 0, math.radians(200))
kabut_rendah("kabut", (30, 20, 1.2), (0, 9, 0), 0.25)
kabut("kabut_jauh", (40, 20, 10), (0, 18, 5), 0.03, "#8fa4c8")
kunang("kunang", (0, 7, 0), (6, 6, 2), 30)
c, rig, tg = kamera("k", (0.05, -0.45, 1.45), (0.1, 6.5, 1.1), 35, dof=(P["head"], 1.8))
bpy.context.scene.camera = c
bloom(0.5, 1.0); grade(vinyet=0.5, hangat=-0.03)
bpy.context.scene.frame_set(15)
bpy.context.scene.render.filepath = os.path.join(OUT, "malam.png"); bpy.ops.render.render(write_still=True)
