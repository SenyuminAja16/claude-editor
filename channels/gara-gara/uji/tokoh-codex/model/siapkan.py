"""GLB image-to-3D → model siap rig: tinggi 1,66 m, kaki di z=0, tengah di x=y=0, menghadap −Y, poligon disederhanakan.
blender -b -P siapkan.py -- IN.glb OUT.blend [--rasio 0.15] [--lihat DIR]   (--lihat: render orto depan & samping bergaris ukur)"""
import sys, os, math, bpy, bmesh
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
IN, OUT = a[0], a[1]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=IN)
mesh = [o for o in bpy.data.objects if o.type == "MESH"]
bpy.context.view_layer.objects.active = mesh[0]
for o in bpy.data.objects: o.select_set(o in mesh)
if len(mesh) > 1: bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in list(bpy.data.objects):
    if o != ob: bpy.data.objects.remove(o)
ob.name = ob.data.name = "model"
def satukan(jarak):
    """Satukan titik yang dipecah GLB di jahitan UV (tanpa ini kulit retak saat bergerak)."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    n0 = len(bm.verts); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=jarak); print("SATUKAN", n0, "->", len(bm.verts))
    bm.to_mesh(ob.data); bm.free()
def kurangi():
    md = ob.modifiers.new("kurangi", "DECIMATE"); md.ratio = float(opt("--rasio", 0.15))
    bpy.ops.object.modifier_apply(modifier=md.name)
if "--kurangi-dulu" in a:                                 # pak-3: satukan dulu membuat decimate rusak (bersegi) → balik urutan
    kurangi(); satukan(2e-4)
else:
    satukan(1e-5); kurangi()
vs = [v.co for v in ob.data.vertices]
lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))); hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
k = 1.66 / (hi.z - lo.z)
for v in ob.data.vertices:
    v.co = Vector(((v.co.x - (lo.x + hi.x) / 2) * k, (v.co.y - (lo.y + hi.y) / 2) * k, (v.co.z - lo.z) * k))
for p in ob.data.polygons: p.use_smooth = True
print("SIAP", os.path.basename(IN), "poligon", len(ob.data.polygons), "lebar", round((hi.x - lo.x) * k, 3), "tebal", round((hi.y - lo.y) * k, 3))
bpy.ops.wm.save_as_mainfile(filepath=OUT)
if opt("--lihat"):
    sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x, sc.render.resolution_y = 1000, 1100
    sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "TEXTURE"; sc.view_settings.view_transform = "Standard"
    # garis ukur tiap 0,05 m (tebal tiap 0,1 m)
    m = bpy.data.materials.new("garis"); m.diffuse_color = (1, 0, 0, 1)
    bm = bmesh.new()
    for i in range(0, 35):
        z = i * 0.05; t = 0.003 if i % 2 == 0 else 0.0012
        bmesh.ops.create_cube(bm, size=1, matrix=__import__("mathutils").Matrix.LocRotScale(Vector((0, 0, z)), None, Vector((2.0, 2.0, t))))
    for i in range(-12, 13):
        x = i * 0.05; t = 0.003 if i % 2 == 0 else 0.0012
        bmesh.ops.create_cube(bm, size=1, matrix=__import__("mathutils").Matrix.LocRotScale(Vector((x, 0, 0.85)), None, Vector((t, t, 1.8))))
        bmesh.ops.create_cube(bm, size=1, matrix=__import__("mathutils").Matrix.LocRotScale(Vector((0, x, 0.85)), None, Vector((t, t, 1.8))))
    gm = bpy.data.meshes.new("grid"); bm.to_mesh(gm); g = bpy.data.objects.new("grid", gm); sc.collection.objects.link(g); g.data.materials.append(m)
    g.display_type = "TEXTURED"
    cd = bpy.data.cameras.new("k"); cd.type = "ORTHO"; cd.ortho_scale = 1.9
    cam = bpy.data.objects.new("k", cd); sc.collection.objects.link(cam); sc.camera = cam
    os.makedirs(opt("--lihat"), exist_ok=True); n = os.path.splitext(os.path.basename(OUT))[0]
    for nama, loc, rot in (("depan", (0, -5, 0.86), (math.pi / 2, 0, 0)), ("samping", (5, 0, 0.86), (math.pi / 2, 0, math.pi / 2))):
        cam.location = loc; cam.rotation_euler = rot
        sc.render.filepath = os.path.join(opt("--lihat"), f"{n}-{nama}.png"); bpy.ops.render.render(write_still=True)
