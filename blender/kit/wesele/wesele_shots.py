"""'Wesele' blocky animation - builds and renders one shot.

  & "E:\\blender.exe" --background --python wesele_shots.py -- --shot 3 --preview      (first frame, half res)
  & "E:\\blender.exe" --background --python wesele_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python wesele_shots.py -- --shot 3                (whole shot, 1080x1920 JPG frames)
"""
import bpy, bmesh, math, random, sys, os, json
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default=None, cast=str):
    return cast(argv[argv.index(name) + 1]) if name in argv else default
SHOT = arg("--shot", 1, int)
PREVIEW = "--preview" in argv
ONE_FRAME = arg("--frame", None, int)
TL = json.load(open(os.path.join(HERE, "audio", "timeline.json"), encoding="utf-8"))
FPS = 30
N = round(TL["shots"][SHOT - 1]["length"] * FPS)
VOICE0 = round((TL["shots"][SHOT - 1]["voice_start"] - TL["shots"][SHOT - 1]["start"]) * FPS) + 1
VOICE_N = round(TL["shots"][SHOT - 1]["voice_len"] * FPS)
FONT_PATH = os.path.join(HERE, "assets", "fonts", "PixelifySans.ttf")
random.seed(SHOT * 17)

# ===================================================================== scene setup
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.fps = FPS
scn.frame_start, scn.frame_end = 1, N
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
scn.render.resolution_percentage = 50 if (PREVIEW or ONE_FRAME) else 100
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scn.render.engine = eng; break
    except TypeError:
        pass
ee = scn.eevee
for attr, val in (("taa_render_samples", 24), ("use_shadows", True), ("volumetric_end", 80.0),
                  ("volumetric_tile_size", "8"), ("use_raytracing", False)):
    try:
        setattr(ee, attr, val)
    except (AttributeError, TypeError):
        pass
scn.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scn.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
scn.view_settings.look = "None"
FONT = bpy.data.fonts.load(FONT_PATH)
COLL = scn.collection

def link(ob):
    COLL.objects.link(ob); return ob

def srgb(c):  # 0-255 tuple -> 0-1
    return tuple(v / 255 for v in c)

# ===================================================================== images & materials
_mats = {}
def image(name, rows):
    """rows: list (top->bottom) of lists of rgb tuples (0-1)."""
    h, w = len(rows), len(rows[0])
    a = np.ones((h, w, 4), dtype=np.float32)
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            a[h - 1 - y, x, :3] = c
    img = bpy.data.images.new(name, w, h)
    img.pixels.foreach_set(a.ravel())
    img.pack()
    return img

def noise_rows(w, h, base, var=0.1, fn=None):
    rows = []
    for y in range(h):
        row = []
        for x in range(w):
            c = fn(x, y) if fn else base
            k = 1 + random.uniform(-var, var)
            row.append(tuple(min(1, v * k) for v in c))
        rows.append(row)
    return rows

def mat_img(name, img, emit=0.0, rough=0.9):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; t.interpolation = "Closest"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    if emit:
        nt.links.new(t.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emit
    return m

def mat_tex(name, w, h, base, var=0.1, fn=None, emit=0.0):
    key = (name, emit)
    if key not in _mats:
        _mats[key] = mat_img(name, image(name, noise_rows(w, h, base, var, fn)), emit)
    return _mats[key]

def mat_flat(name, col, var=0.05, emit=0.0):
    return mat_tex(name, 4, 4, col, var, emit=emit)

def mat_emit(name, col, strength=1.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*col, 1); em.inputs["Strength"].default_value = strength
    if alpha < 1:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mix = nt.nodes.new("ShaderNodeMixShader")
        mix.inputs["Fac"].default_value = alpha
        nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs["Surface"])
    else:
        nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m

def ghostify(m, tint, strength=1.3, alpha=0.35):
    """Turn an image material into a glowing see-through ghost; returns the mix node (Fac = opacity)."""
    nt = m.node_tree
    tex = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    for n in list(nt.nodes):
        if n not in (tex,):
            nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0
    nt.links.new(tex.outputs["Color"], mul.inputs["A"]); mul.inputs["B"].default_value = (*tint, 1)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = strength
    nt.links.new(mul.outputs["Result"], em.inputs["Color"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader"); mix.inputs["Fac"].default_value = alpha
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return mix

# ===================================================================== voxel geometry
DIRS = {"+X": Vector((1, 0, 0)), "-X": Vector((-1, 0, 0)), "+Y": Vector((0, 1, 0)),
        "-Y": Vector((0, -1, 0)), "+Z": Vector((0, 0, 1)), "-Z": Vector((0, 0, -1))}
CUBE_F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]

def add_box(bm, uvl, lo, hi, slot=0, slots=None, tile=None):
    """tile: world units per texture repeat (None = whole texture on each face)."""
    vs = [bm.verts.new((hi[0] if i & 4 else lo[0], hi[1] if i & 2 else lo[1], hi[2] if i & 1 else lo[2]))
          for i in range(8)]
    c = (Vector(lo) + Vector(hi)) / 2
    for fi in CUBE_F:
        f = bm.faces.new([vs[i] for i in fi])
        n = (sum((v.co for v in f.verts), Vector()) / 4 - c)
        ax = max(range(3), key=lambda k: abs(n[k]) / max(1e-6, hi[k] - lo[k]))
        sgn = 1 if n[ax] > 0 else -1
        key = ("+" if sgn > 0 else "-") + "XYZ"[ax]
        f.material_index = (slots or {}).get(key, slot)
        for loop in f.loops:
            p = loop.vert.co
            if ax == 0:
                u, v, a0, a1 = p.y, p.z, 1, 2
                u = (p.y - lo[1]) if sgn > 0 else (hi[1] - p.y)
                su, sv = hi[1] - lo[1], hi[2] - lo[2]; v = p.z - lo[2]
            elif ax == 1:
                u = (p.x - lo[0]) if sgn < 0 else (hi[0] - p.x)
                su, sv = hi[0] - lo[0], hi[2] - lo[2]; v = p.z - lo[2]
            else:
                u, v = p.x - lo[0], p.y - lo[1]
                su, sv = hi[0] - lo[0], hi[1] - lo[1]
            if tile:
                loop[uvl].uv = (u / tile, v / tile)
            else:
                loop[uvl].uv = (u / max(su, 1e-6), v / max(sv, 1e-6))

def mesh_obj(name, boxes, mats, parent=None, loc=(0, 0, 0)):
    """boxes: list of (lo, hi) or (lo, hi, slot) or (lo, hi, slot, slots) or dicts."""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new()
    for b in boxes:
        if isinstance(b, dict):
            add_box(bm, uvl, b["lo"], b["hi"], b.get("slot", 0), b.get("slots"), b.get("tile"))
        else:
            add_box(bm, uvl, b[0], b[1], b[2] if len(b) > 2 else 0, b[3] if len(b) > 3 else None)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in (mats if isinstance(mats, (list, tuple)) else [mats]):
        me.materials.append(m)
    ob = link(bpy.data.objects.new(name, me))
    ob.location = loc
    if parent:
        ob.parent = parent
    return ob

def ground(name, mat, size=60, cx=0, cy=0, z=0.0, tile=1.0):
    return mesh_obj(name, [{"lo": (cx - size, cy - size, z - 0.5), "hi": (cx + size, cy + size, z), "tile": tile}], mat)

# ===================================================================== common materials
C = lambda *v: srgb(v)
def grass_fn(x, y):
    return C(86, 140, 52) if random.random() > 0.2 else C(66, 112, 40)
GRASS = mat_tex("grass", 16, 16, None, 0.12, grass_fn)
DIRT = mat_tex("dirt", 16, 16, C(122, 88, 58), 0.15, lambda x, y: C(122, 88, 58) if random.random() > 0.2 else C(98, 70, 46))
LOG = mat_tex("log", 16, 16, None, 0.08, lambda x, y: C(110, 74, 44) if y % 4 else C(70, 46, 28))
PLANK = mat_tex("plank", 16, 16, None, 0.08, lambda x, y: C(150, 108, 66) if (x % 8) else C(104, 72, 42))
THATCH = mat_tex("thatch", 16, 16, None, 0.15, lambda x, y: C(196, 160, 80) if (x + y) % 5 else C(150, 118, 56))
STRAW = mat_tex("straw", 8, 8, None, 0.18, lambda x, y: C(214, 180, 96) if x % 3 else C(170, 136, 64))
BARK = mat_tex("bark", 16, 16, None, 0.1, lambda x, y: C(92, 66, 40) if x % 4 else C(60, 42, 26))
LEAF = mat_tex("leaf", 16, 16, None, 0.15, lambda x, y: C(54, 112, 40) if random.random() > 0.25 else C(34, 78, 26))
CLOTH = mat_tex("cloth", 8, 8, None, 0.03, lambda x, y: C(240, 236, 226) if (x + y) % 7 else C(214, 60, 60))
WINDOW = mat_flat("window", C(255, 196, 110), 0.05, emit=3.0)
GOLD = mat_flat("gold", C(240, 190, 60), 0.15, emit=1.2)
STEEL = mat_flat("steel", C(170, 176, 186), 0.08)
WOOD = mat_flat("wood", C(120, 84, 50), 0.12)
ROPE = mat_tex("rope", 4, 4, None, 0.1, lambda x, y: C(190, 40, 40) if (x + y) % 2 else C(230, 190, 70))

# ===================================================================== characters
SKIN, SKIN_D = C(226, 178, 140), C(176, 126, 96)
def face_img(name, skin, hair, eye, beard=None, sleepy=False, glasses=False, bald=False, long_hair=False, grin=False):
    s, h = skin, hair
    g = [[s] * 8 for _ in range(8)]
    g[0] = [h] * 8 if not bald else [tuple(v * 0.9 for v in s)] * 8
    if not bald:
        g[1][0] = g[1][7] = h
        if long_hair:
            for y in range(1, 8):
                g[y][0] = g[y][7] = h
    brow = tuple(v * 0.6 for v in (h if not bald else s))
    for x in (1, 2, 5, 6):
        g[2][x] = brow
    if sleepy:
        for x in (1, 2, 5, 6):
            g[3][x] = tuple(v * 0.55 for v in s)
    else:
        g[3][1], g[3][2], g[3][5], g[3][6] = C(250, 250, 250), eye, eye, C(250, 250, 250)
    if glasses:
        for x in (0, 3, 4, 7):
            g[3][x] = C(40, 40, 40)
    g[4][3] = g[4][4] = tuple(v * 0.85 for v in s)           # nose
    mouth = C(120, 50, 40)
    g[5][3] = g[5][4] = mouth
    if grin:
        g[5][2] = g[5][5] = mouth; g[6][3] = g[6][4] = C(250, 250, 250)
    if beard:
        for y in (5, 6, 7):
            for x in range(8):
                if not (y == 5 and x in (3, 4)):
                    g[y][x] = beard
    return image(name + "_face", g)

def side_img(name, skin, hair, bald=False, long_hair=False, beard=None, back=False):
    g = [[skin] * 8 for _ in range(8)]
    for y in range(8):
        for x in range(8):
            if bald:
                continue
            if back:
                if y < (8 if long_hair else 6):
                    g[y][x] = hair
            elif y < 2 or (x >= 5 and y < (8 if long_hair else 4)):
                g[y][x] = hair
    if beard and not back:
        for y in (5, 6, 7):
            for x in range(0, 3):
                g[y][x] = beard
    return image(name + ("_back" if back else "_side"), g)

OUTFITS = {
    # front(8x12 rows fn), main colour, sleeve colour, pants colour, boot colour
    "suit":    dict(main=C(36, 36, 42), sleeve=C(36, 36, 42), pants=C(30, 30, 36), boots=C(20, 20, 22)),
    "peasant": dict(main=C(236, 232, 222), sleeve=C(236, 232, 222), pants=None, boots=C(30, 24, 20)),
    "sukmana": dict(main=C(188, 160, 120), sleeve=C(188, 160, 120), pants=C(236, 232, 222), boots=C(30, 24, 20)),
    "bride":   dict(main=C(30, 30, 34), sleeve=C(248, 246, 240), pants=C(248, 246, 240), boots=C(150, 30, 30)),
    "jester":  dict(main=C(200, 40, 40), sleeve=C(230, 190, 40), pants=C(200, 40, 40), boots=C(230, 190, 40)),
    "rags":    dict(main=C(110, 100, 86), sleeve=C(110, 100, 86), pants=C(84, 76, 64), boots=C(50, 40, 32)),
    "white":   dict(main=C(232, 230, 220), sleeve=C(232, 230, 220), pants=C(232, 230, 220), boots=C(120, 100, 70)),
    "dress":   dict(main=C(70, 110, 170), sleeve=C(248, 246, 240), pants=C(248, 246, 240), boots=C(40, 30, 30)),
}

def body_front(name, outfit):
    o = OUTFITS[outfit]; m = o["main"]
    g = [[m] * 8 for _ in range(12)]
    if outfit == "suit":
        for y in range(0, 6):
            for x in (2, 3, 4, 5):
                if (x in (3, 4)) or y < 2:
                    g[y][x] = C(245, 245, 245)
        for y in range(1, 6):
            g[y][3] = g[y][4] = C(110, 20, 30) if y > 0 else g[y][3]
        g[7][3] = g[9][3] = C(70, 70, 76)
    elif outfit == "peasant":
        vest = C(196, 34, 40)
        for y in range(0, 11):
            for x in (0, 1, 2, 5, 6, 7):
                g[y][x] = vest
        for y in (2, 5, 8):
            g[y][2] = g[y][5] = C(240, 200, 80)
        g[10] = [C(90, 60, 36)] * 8
    elif outfit == "sukmana":
        for y in range(12):
            g[y][3] = g[y][4] = C(150, 40, 40) if y % 3 else C(60, 60, 60)
        g[8] = [C(60, 44, 30)] * 8
    elif outfit == "bride":
        for y in range(0, 4):
            g[y] = [C(248, 246, 240)] * 8
        for y in range(4, 12):
            for x in range(8):
                if (x + y) % 4 == 0:
                    g[y][x] = random.choice([C(210, 40, 50), C(60, 150, 70), C(240, 200, 60)])
            g[y][3] = g[y][4] = C(240, 200, 60) if y % 2 else m
    elif outfit == "jester":
        for y in range(12):
            for x in range(4, 8):
                g[y][x] = C(230, 190, 40)
            if y % 4 == 1:
                g[y][3] = g[y][4] = C(40, 40, 40)
    elif outfit == "rags":
        for (x, y) in ((1, 2), (2, 2), (5, 7), (6, 7), (6, 8), (2, 9)):
            g[y][x] = C(140, 120, 90)
        g[6] = [C(70, 50, 34)] * 8
    elif outfit == "white":
        for y in range(12):
            g[y][3] = g[y][4] = C(220, 180, 70)
        g[6] = [C(150, 40, 40)] * 8
    elif outfit == "dress":
        for y in range(0, 4):
            g[y] = [C(248, 246, 240)] * 8
        for y in range(4, 12):
            for x in range(8):
                if (x * 3 + y) % 5 == 0:
                    g[y][x] = C(240, 200, 60)
    return image(name + "_bodyF", g)

def limb_img(name, upper, lower, split=10):
    return image(name, [[upper if y < split else lower] * 4 for y in range(12)])

class Char:
    pass

def make_char(name, outfit="peasant", pos=(0, 0, 0), rot=0.0, hair=C(80, 52, 30), eye=C(60, 90, 160),
              skin=SKIN, beard=None, hat=None, sleepy=False, glasses=False, bald=False, long_hair=False,
              grin=False, tag=None, pants=None, ghost=None, tag_z=None):
    o = OUTFITS[outfit]
    c = Char(); c.name = name; c.parts = {}; c.ghost_mix = []
    root = link(bpy.data.objects.new(name, None)); root.location = pos; root.rotation_euler.z = rot
    c.root = root
    fm = mat_img(name + "_face", face_img(name, skin, hair, eye, beard, sleepy, glasses, bald, long_hair, grin))
    sm = mat_img(name + "_side", side_img(name, skin, hair, bald, long_hair, beard))
    bkm = mat_img(name + "_back", side_img(name, skin, hair, bald, long_hair, back=True))
    tm = mat_flat(name + "_top", hair if not bald else tuple(v * 0.9 for v in skin))
    c.head = mesh_obj(name + "_head", [((-0.25, -0.25, 0), (0.25, 0.25, 0.5), 0,
                                        {"-Y": 1, "+Y": 2, "+Z": 3})], [sm, fm, bkm, tm], root, (0, 0, 1.5))
    bodyF = mat_img(name + "_bF", body_front(name, outfit))
    main = mat_flat(name + "_main", o["main"])
    c.body = mesh_obj(name + "_body", [((-0.25, -0.125, 0), (0.25, 0.125, 0.75), 0, {"-Y": 1})],
                      [main, bodyF], root, (0, 0, 0.75))
    sleeveL = o["sleeve"] if outfit != "jester" else C(200, 40, 40)
    armL_m = mat_img(name + "_armL", limb_img(name + "_armL", sleeveL, skin, 9))
    armR_m = mat_img(name + "_armR", limb_img(name + "_armR", o["sleeve"], skin, 9))
    c.armL = mesh_obj(name + "_armL", [((-0.125, -0.125, -0.65), (0.125, 0.125, 0.1))], armL_m, root, (-0.375, 0, 1.4))
    c.armR = mesh_obj(name + "_armR", [((-0.125, -0.125, -0.65), (0.125, 0.125, 0.1))], armR_m, root, (0.375, 0, 1.4))
    pc = pants or o["pants"]
    if pc is None:    # krakow striped trousers
        legimg = image(name + "_leg", [[C(236, 232, 222) if x % 2 else C(190, 40, 46) for x in range(4)] if y < 10
                                       else [o["boots"]] * 4 for y in range(12)])
    else:
        legimg = limb_img(name + "_leg", pc, o["boots"])
    leg_m = mat_img(name + "_leg", legimg)
    c.legL = mesh_obj(name + "_legL", [((-0.125, -0.125, -0.75), (0.125, 0.125, 0))], leg_m, root, (-0.125, 0, 0.75))
    c.legR = mesh_obj(name + "_legR", [((-0.125, -0.125, -0.75), (0.125, 0.125, 0))], leg_m, root, (0.125, 0, 0.75))
    extras = []
    if outfit in ("bride", "dress"):
        skirt = mat_tex(name + "_skirt", 8, 8, None, 0.05,
                        lambda x, y: C(200, 40, 50) if (x + 2 * y) % 5 else random.choice([C(240, 200, 60), C(60, 150, 70), C(250, 250, 250)])) \
            if outfit == "bride" else mat_tex(name + "_skirt", 8, 8, C(70, 110, 170), 0.08)
        extras.append(mesh_obj(name + "_skirt", [((-0.36, -0.24, 0.3), (0.36, 0.24, 0.82))], skirt, root))
    if outfit in ("sukmana", "white"):
        coat = mat_flat(name + "_coat", o["main"])
        extras.append(mesh_obj(name + "_coat", [((-0.27, -0.15, 0.25), (0.27, 0.15, 0.78))], coat, root))
    # ---- hats / hair accessories (parented to head)
    top = 0.5
    if hat == "peacock":
        red = mat_flat("czapka", C(190, 30, 40)); fe = mat_flat("feather", C(30, 120, 110)); eye_m = mat_flat("feye", C(40, 60, 170))
        mesh_obj(name + "_hat", [((-0.28, -0.28, 0.46), (0.28, 0.28, 0.66)), ((-0.3, -0.3, 0.44), (0.3, 0.3, 0.5))], red, c.head)
        fx = [(-0.12, 0.2, 0.62, 0.62), (0.0, 0.22, 0.62, 0.78), (0.12, 0.2, 0.62, 0.66)]
        for i, (x, y, z0, l) in enumerate(fx):
            mesh_obj(f"{name}_feather{i}", [((x - 0.03, y - 0.03, z0), (x + 0.03, y + 0.03, z0 + l))], fe, c.head)
            mesh_obj(f"{name}_feye{i}", [((x - 0.055, y - 0.04, z0 + l - 0.1), (x + 0.055, y + 0.04, z0 + l + 0.02))], eye_m, c.head)
        c.hat = bpy.data.objects[name + "_hat"]
        top = 1.3
    elif hat == "wreath":
        cols = [C(210, 40, 50), C(250, 220, 80), C(70, 160, 80), C(80, 110, 210), C(250, 250, 250)]
        fl = [((-0.27 + 0.11 * i, -0.28, 0.46), (-0.18 + 0.11 * i, -0.2, 0.58), i % 5) for i in range(5)]
        fl += [((-0.27 + 0.11 * i, 0.2, 0.46), (-0.18 + 0.11 * i, 0.28, 0.58), (i + 2) % 5) for i in range(5)]
        fl += [((sx * 0.28 - 0.04, -0.2 + 0.11 * i, 0.46), (sx * 0.28 + 0.04, -0.11 + 0.11 * i, 0.58), (i + 1) % 5)
               for sx in (-1, 1) for i in range(4)]
        mesh_obj(name + "_wreath", fl, [mat_flat(f"flower{i}", cc) for i, cc in enumerate(cols)], c.head)
        rib = [((-0.2 + 0.1 * i, 0.26, -0.9), (-0.14 + 0.1 * i, 0.29, 0.46), i % 5) for i in range(5)]
        mesh_obj(name + "_ribbons", rib, [mat_flat(f"flower{i}", cc) for i, cc in enumerate(cols)], c.head)
        top = 0.7
    elif hat == "kapelusz":
        bl = mat_flat("kapelusz", C(30, 28, 30))
        mesh_obj(name + "_hat", [((-0.36, -0.36, 0.48), (0.36, 0.36, 0.54)), ((-0.24, -0.24, 0.5), (0.24, 0.24, 0.74))], bl, c.head)
        top = 0.8
    elif hat == "jester":
        r, y = mat_flat("jr", C(200, 40, 40)), mat_flat("jy", C(230, 190, 40))
        mesh_obj(name + "_jhat", [((-0.27, -0.27, 0.44), (0.27, 0.27, 0.62), 0),
                                  ((-0.45, -0.08, 0.55), (-0.2, 0.08, 0.72), 0), ((-0.55, -0.06, 0.4), (-0.4, 0.06, 0.6), 1),
                                  ((0.2, -0.08, 0.55), (0.45, 0.08, 0.72), 1), ((0.4, -0.06, 0.4), (0.55, 0.06, 0.6), 0)], [r, y], c.head)
        top = 0.9
    if beard == C(240, 240, 240):     # long white beard
        mesh_obj(name + "_beard", [((-0.22, -0.3, -0.45), (0.22, -0.22, 0.15))], mat_flat(name + "_bd", beard), c.head)
    c.parts = dict(root=root, head=c.head, body=c.body, armL=c.armL, armR=c.armR, legL=c.legL, legR=c.legR)
    c.tag = None
    if tag:
        c.tag = name_tag(tag, root, 1.5 + top + 0.45 if tag_z is None else tag_z)
    if ghost:
        objs = [ob for ob in bpy.data.objects if ob.name.startswith(name + "_") and ob.type == "MESH"]
        done = set()
        for ob in objs:
            for m in ob.data.materials:
                if m and m.name not in done:
                    done.add(m.name)
                    c.ghost_mix.append(ghostify(m, ghost))
    return c

TAG_BG = None
def name_tag(text, parent, z):
    global TAG_BG
    if TAG_BG is None:
        TAG_BG = mat_emit("tag_bg", (0, 0, 0), 1, alpha=0.5)
    cu = bpy.data.curves.new("tag_" + text, "FONT"); cu.body = text; cu.font = FONT
    cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.size = 0.22
    ob = link(bpy.data.objects.new("tag_" + text, cu))
    ob.data.materials.append(mat_emit("tag_white", (1, 1, 1), 1.2))
    ob.parent = parent; ob.location = (0, 0, z + (0.32 if len(TAGS) % 2 else 0))
    bpy.context.view_layer.update()
    w = ob.dimensions.x + 0.14
    mesh_obj("tagbg_" + text, [((-w / 2, -0.15, -0.03), (w / 2, 0.15, -0.02))], TAG_BG, ob)
    TAGS.append(ob)
    return ob
TAGS = []

# ===================================================================== props
def scythe(name, parent=None, loc=(0, 0, 0), held=True):
    """Scythe set upright on its pole (kosa na sztorc). If held: parent to arm, pole through the hand."""
    boxes = [((-0.045, -0.045, -1.3), (0.045, 0.045, 1.5), 0)]
    for i in range(7):
        boxes.append(((0.03 + 0.07 * i, -0.02, 1.25 + 0.05 * i - 0.004 * i * i), (0.13 + 0.07 * i, 0.02, 1.4 + 0.05 * i - 0.004 * i * i), 1))
    ob = mesh_obj(name, boxes, [WOOD, STEEL], parent, loc)
    return ob

def golden_horn(name, parent=None, loc=(0, 0, 0), rope=True):
    boxes = []
    for i in range(9):
        a = i / 8 * 2.2
        r = 0.05 + 0.022 * i
        x, z = 0.55 * math.sin(a), 0.55 * (1 - math.cos(a))
        boxes.append(((x - r, -r, z - r), (x + r, r, z + r), 0))
    boxes.append(((0.45, -0.25, 0.68), (0.7, 0.25, 0.8), 0))     # bell mouth
    if rope:
        for i in range(6):
            boxes.append(((-0.03 + 0.09 * i, -0.025, -0.06 - 0.04 * math.sin(i / 5 * math.pi)),
                          (0.03 + 0.09 * i, 0.025, -0.01 - 0.04 * math.sin(i / 5 * math.pi)), 1))
    ob = mesh_obj(name, boxes, [GOLD, ROPE], parent, loc)
    ob.scale = (0.6, 0.6, 0.6)
    return ob

def rope_only(name, parent=None, loc=(0, 0, 0)):
    boxes = [((-0.03, -0.03, -0.06 * i - 0.06), (0.03, 0.03, -0.06 * i), 0) for i in range(9)]
    boxes += [((-0.05 + 0.02 * math.sin(i), -0.04, -0.56 - 0.05 * i), (0.05 + 0.02 * math.sin(i), 0.04, -0.5 - 0.05 * i), 0) for i in range(3)]
    return mesh_obj(name, boxes, ROPE, parent, loc)

def fiddle(name, parent=None, loc=(0, 0, 0)):
    return mesh_obj(name, [((-0.12, -0.05, -0.2), (0.12, 0.05, 0.12), 0), ((-0.03, -0.03, 0.12), (0.03, 0.03, 0.42), 1)],
                    [mat_flat("fiddle", C(150, 70, 30)), WOOD], parent, loc)

def tree(boxes_t, boxes_l, x, y, h, z0=0):
    for z in range(h):
        boxes_t.append(((x, y, z0 + z), (x + 1, y + 1, z0 + z + 1)))
    for dz in range(3):
        r = 2 if dz < 2 else 1
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                if abs(dx) == r and abs(dy) == r and random.random() < 0.6:
                    continue
                z = z0 + h - 1 + dz
                boxes_l.append(((x + dx, y + dy, z), (x + dx + 1, y + dy + 1, z + 1)))

def forest(points):
    bt, bl = [], []
    for (x, y, h) in points:
        tree(bt, bl, x, y, h)
    if bt:
        mesh_obj("trunks", [{"lo": a, "hi": b, "tile": 1} for a, b in bt], BARK)
        mesh_obj("leaves", [{"lo": a, "hi": b, "tile": 1} for a, b in bl], LEAF)

def ring_trees(cx, cy, rmin, rmax, n, keep_out=None):
    pts = []
    for _ in range(n):
        a = random.uniform(0, 2 * math.pi); d = random.uniform(rmin, rmax)
        x, y = int(cx + d * math.cos(a)), int(cy + d * math.sin(a))
        if keep_out and keep_out(x, y):
            continue
        pts.append((x, y, random.randint(4, 7)))
    forest(pts)

def chochol(name, loc=(0, 0, 0), alive=False):
    root = link(bpy.data.objects.new(name, None)); root.location = loc
    boxes = []
    for z, r in ((0, 0.55), (0.4, 0.6), (0.8, 0.55), (1.2, 0.48), (1.6, 0.38), (2.0, 0.26)):
        boxes.append(((-r, -r, z), (r, r, z + 0.42)))
    boxes.append(((-0.12, -0.12, 2.4), (0.12, 0.12, 2.75)))
    body = mesh_obj(name + "_body", [{"lo": a, "hi": b, "tile": 0.5} for a, b in boxes], STRAW, root)
    rose = mat_flat("rose", C(200, 30, 60)); stem = mat_flat("stem", C(50, 110, 40))
    mesh_obj(name + "_rose", [((-0.04, -0.04, 2.7), (0.04, 0.04, 3.1), 1), ((-0.13, -0.13, 3.05), (0.13, 0.13, 3.25), 0),
                              ((0.15, -0.03, 2.6), (0.21, 0.03, 2.95), 1), ((0.1, -0.09, 2.92), (0.27, 0.08, 3.06), 0)],
             [rose, stem], body)
    ch = Char(); ch.root = root; ch.body = body; ch.arm = None
    if alive:
        mesh_obj(name + "_eyes", [((-0.25, -0.54, 1.55), (-0.08, -0.5, 1.66)), ((0.08, -0.54, 1.55), (0.25, -0.5, 1.66))],
                 mat_emit("ch_eyes", (1.0, 0.85, 0.3), 4), body)
        ch.arm = mesh_obj(name + "_arm", [{"lo": (-0.11, -0.11, -0.8), "hi": (0.11, 0.11, 0.05), "tile": 0.5}], STRAW, body, (0.5, 0, 1.45))
        ch.armL = mesh_obj(name + "_armL", [{"lo": (-0.11, -0.11, -0.8), "hi": (0.11, 0.11, 0.05), "tile": 0.5}], STRAW, body, (-0.5, 0, 1.45))
    return ch

def cottage(cx=0, cy=8, w=10, d=6, lit=True):
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy, cy + d
    walls = [((x0, y0, 0), (x1, y0 + 0.4, 3.4)), ((x0, y1 - 0.4, 0), (x1, y1, 3.4)),
             ((x0, y0, 0), (x0 + 0.4, y1, 3.4)), ((x1 - 0.4, y0, 0), (x1, y1, 3.4))]
    mesh_obj("cottage_walls", [{"lo": a, "hi": b, "tile": 1} for a, b in walls], LOG)
    roof = []
    for i in range(8):
        z = 3.4 + i * 0.5
        roof.append(((x0 - 0.6 + i * 0.12, y0 - 0.6 + i * 0.45, z), (x1 + 0.6 - i * 0.12, y1 + 0.6 - i * 0.45, z + 0.5)))
    mesh_obj("cottage_roof", [{"lo": a, "hi": b, "tile": 1} for a, b in roof], THATCH)
    mesh_obj("cottage_door", [((cx - 0.6, y0 - 0.06, 0), (cx + 0.6, y0 + 0.05, 2.3))], mat_flat("door", C(80, 52, 30)))
    wm = WINDOW if lit else mat_flat("dwin", C(40, 50, 70))
    frame = mat_flat("wframe", C(230, 226, 210))
    for wx in (cx - 3, cx + 3):
        mesh_obj("win", [((wx - 0.7, y0 - 0.05, 1.1), (wx + 0.7, y0 + 0.02, 2.4))], wm)
        mesh_obj("winf", [((wx - 0.8, y0 - 0.09, 1.0), (wx + 0.8, y0 - 0.04, 1.1)), ((wx - 0.8, y0 - 0.09, 2.4), (wx + 0.8, y0 - 0.04, 2.5)),
                          ((wx - 0.05, y0 - 0.1, 1.1), (wx + 0.05, y0 - 0.06, 2.4)), ((wx - 0.7, y0 - 0.1, 1.7), (wx + 0.7, y0 - 0.06, 1.8))], frame)
        if lit:
            L = bpy.data.lights.new("winlight", "POINT"); L.energy = 120; L.color = (1.0, 0.7, 0.4); L.shadow_soft_size = 0.5
            o = link(bpy.data.objects.new("winlight", L)); o.location = (wx, y0 - 1.0, 1.8)
    # fence
    posts = []
    for x in range(-9, 10, 2):
        if abs(x) < 2:
            continue
        posts.append(((x - 0.1, -1.1, 0), (x + 0.1, -0.9, 1.1)))
    posts += [((-9, -1.05, 0.5), (-2, -0.95, 0.62)), ((2, -1.05, 0.5), (9, -0.95, 0.62)),
              ((-9, -1.05, 0.85), (-2, -0.95, 0.97)), ((2, -1.05, 0.85), (9, -0.95, 0.97))]
    mesh_obj("fence", posts, WOOD)

def flowers(n, area, z=0):
    cols = [C(230, 60, 60), C(250, 220, 80), C(240, 240, 250), C(150, 90, 200)]
    boxes = []
    for _ in range(n):
        x, y = random.uniform(area[0], area[1]), random.uniform(area[2], area[3])
        k = random.randrange(4)
        boxes.append(((x - 0.025, y - 0.025, z), (x + 0.025, y + 0.025, z + 0.22), 4))
        boxes.append(((x - 0.06, y - 0.06, z + 0.2), (x + 0.06, y + 0.06, z + 0.28), k))
    mesh_obj("flowers", boxes, [mat_flat(f"fl{i}", c) for i, c in enumerate(cols)] + [mat_flat("stem", C(50, 110, 40))])

def tall_grass(n, area):
    boxes = []
    for _ in range(n):
        x, y = random.uniform(area[0], area[1]), random.uniform(area[2], area[3])
        h = random.uniform(0.25, 0.6)
        boxes.append(((x - 0.05, y - 0.02, 0), (x + 0.05, y + 0.02, h)))
        boxes.append(((x - 0.02, y - 0.05, 0), (x + 0.02, y + 0.05, h * 0.8)))
    mesh_obj("tallgrass", boxes, mat_flat("tgrass", C(96, 150, 58), 0.15))

# ===================================================================== world / light
def sky(top, horizon, below=None, strength=1.0, fog=0.0, fog_col=(1, 1, 1)):
    w = bpy.data.worlds.new("sky"); scn.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    # Generated = view direction; Z is 0 at the horizon, 1 straight up (negatives clamp to 0)
    ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (*horizon, 1)
    ramp.color_ramp.elements[1].position = 0.45; ramp.color_ramp.elements[1].color = (*top, 1)
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs[0], out.inputs["Surface"])
    if fog > 0:
        vs = nt.nodes.new("ShaderNodeVolumeScatter")
        vs.inputs["Density"].default_value = fog; vs.inputs["Color"].default_value = (*fog_col, 1)
        nt.links.new(vs.outputs[0], out.inputs["Volume"])

def sun(energy, color, elev, azim, angle=1.5):
    L = bpy.data.lights.new("sun", "SUN"); L.energy = energy; L.color = color; L.angle = math.radians(angle)
    o = link(bpy.data.objects.new("sun", L))
    o.rotation_euler = (math.radians(90 - elev), 0, math.radians(azim))
    return o

def point(loc, energy, color=(1, 0.75, 0.45), radius=0.3):
    L = bpy.data.lights.new("pt", "POINT"); L.energy = energy; L.color = color; L.shadow_soft_size = radius
    o = link(bpy.data.objects.new("pt", L)); o.location = loc
    return o

def mist(vertical=True, col=(1.0, 0.9, 0.84)):
    """cheap morning fog: stacked see-through sheets (world volume renders black here)"""
    if vertical:
        for i, (y, a) in enumerate(((12, 0.08), (20, 0.12), (30, 0.18), (45, 0.3))):
            m = mat_emit(f"mist{i}", col, 0.9, alpha=a)
            mesh_obj(f"mist{i}", [((-80, y, -1), (80, y + 0.01, 7 + i))], m)
    for i, (z, a) in enumerate(((0.3, 0.05),)):
        m = mat_emit(f"lowmist{i}", col, 0.9, alpha=a)
        mesh_obj(f"lowmist{i}", [((-60, -60, z), (60, 60, z + 0.01))], m)

def light_preset(mode):
    if mode == "dusk":
        sky((0.30, 0.42, 0.68), (1.0, 0.62, 0.38), (0.25, 0.2, 0.18), 0.8)
        sun(3.2, (1.0, 0.62, 0.36), 11, -60)
    elif mode == "night":
        sky((0.01, 0.015, 0.045), (0.05, 0.07, 0.16), (0.02, 0.02, 0.03), 1.0)
        sun(0.35, (0.55, 0.65, 1.0), 35, 30, angle=0.5)
    elif mode == "predawn":
        sky((0.04, 0.05, 0.14), (0.75, 0.32, 0.22), (0.05, 0.04, 0.05), 1.0)
        sun(0.9, (1.0, 0.5, 0.35), 3, -150)
    elif mode == "dawn":
        sky((0.5, 0.6, 0.78), (1.0, 0.8, 0.66), (0.3, 0.28, 0.3), 0.9)
        sun(3.4, (1.0, 0.76, 0.52), 9, -150)
    elif mode == "interior":
        sky((0.05, 0.04, 0.03), (0.05, 0.04, 0.03), None, 0.4)

# ===================================================================== animation helpers
def key(ob, path, frame, value=None, idx=None):
    if value is not None:
        if idx is None:
            setattr(ob, path, value)
        else:
            getattr(ob, path)[idx] = value
    ob.keyframe_insert(path, frame=frame)

# every helper keys ONE channel only, so gestures, idle motion and walking never overwrite each other
def kx(ob, f, a):
    ob.rotation_euler.x = a; ob.keyframe_insert("rotation_euler", index=0, frame=f)
def ky(ob, f, a):
    ob.rotation_euler.y = a; ob.keyframe_insert("rotation_euler", index=1, frame=f)
def kz(ob, f, a):
    ob.rotation_euler.z = a; ob.keyframe_insert("rotation_euler", index=2, frame=f)
def klz(ob, f, z):
    ob.location.z = z; ob.keyframe_insert("location", index=2, frame=f)

def rotx(ob, pairs):
    for f, a in pairs:
        kx(ob, f, a)

def roty(ob, pairs):
    for f, a in pairs:
        ky(ob, f, a)

def rotz(ob, pairs):
    for f, a in pairs:
        kz(ob, f, a)

def locs(ob, pairs):
    for f, p in pairs:
        ob.location = p; ob.keyframe_insert("location", frame=f)

def walk_cycle(c, f0, f1, period=16, swing=0.55, arms=True):
    f, s = f0, 1
    while f <= f1:
        a = swing * s
        kx(c.legL, f, a); kx(c.legR, f, -a)
        if arms:
            kx(c.armL, f, -a * 0.8); kx(c.armR, f, a * 0.8)
        f += period // 2; s = -s
    for p in ((c.legL, c.legR, c.armL, c.armR) if arms else (c.legL, c.legR)):
        kx(p, f1 + 4, 0)

def idle(c, f0, f1, amp=0.05, period=None, phase=None):
    """subtle head turn + arm sway (z of head, y of arms) so nobody is frozen"""
    period = period or random.randint(40, 70); phase = phase if phase is not None else random.uniform(0, 6)
    base = c.head.rotation_euler.z
    f = f0
    while f <= f1 + period:
        t = (f + phase * 10) / period * 2 * math.pi
        if not getattr(c, "head_z_locked", False):
            kz(c.head, f, base + amp * 2 * math.sin(t * 0.5))
        ky(c.armL, f, -0.04 - 0.03 * math.sin(t)); ky(c.armR, f, 0.04 + 0.03 * math.sin(t))
        f += period // 4

def seated(c):
    c.root.location.z -= 0.15
    c.legL.rotation_euler.x = c.legR.rotation_euler.x = 1.5

def laugh(c, f0, f1, speed=6):
    f = f0; s = 1
    while f <= f1:
        klz(c.body, f, 0.75 + (0.04 if s > 0 else 0)); klz(c.head, f, 1.5 + (0.06 if s > 0 else 0))
        kx(c.head, f, -0.25 if s > 0 else -0.1)
        f += speed; s = -s
    klz(c.body, f1 + speed, 0.75); klz(c.head, f1 + speed, 1.5); kx(c.head, f1 + speed, 0)

def nod_talk(c, f0, f1, speed=7):
    f, s = f0, 1
    while f <= f1:
        kx(c.head, f, 0.12 * s)
        f += speed; s = -s
    kx(c.head, f1 + speed, 0)

def fade(c_or_list, pairs):
    mixes = c_or_list.ghost_mix if hasattr(c_or_list, "ghost_mix") else c_or_list
    for m in mixes:
        for f, a in pairs:
            m.inputs["Fac"].default_value = a; m.inputs["Fac"].keyframe_insert("default_value", frame=f)

def hide(ob, pairs):
    for f, h in pairs:
        ob.hide_render = h; ob.hide_viewport = h
        ob.keyframe_insert("hide_render", frame=f); ob.keyframe_insert("hide_viewport", frame=f)
        for ch in ob.children_recursive:
            ch.hide_render = h; ch.hide_viewport = h
            ch.keyframe_insert("hide_render", frame=f); ch.keyframe_insert("hide_viewport", frame=f)

# ===================================================================== camera
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 24; cam_data.clip_end = 400
CAM = link(bpy.data.objects.new("cam", cam_data)); scn.camera = CAM
AIM = link(bpy.data.objects.new("aim", None))
tc = CAM.constraints.new("TRACK_TO"); tc.target = AIM; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"

def cam(keys, lens=None):
    """keys: list of (frame, cam_loc, aim_loc)"""
    if lens:
        cam_data.lens = lens
    for f, cl, al in keys:
        CAM.location = cl; AIM.location = al
        CAM.keyframe_insert("location", frame=f); AIM.keyframe_insert("location", frame=f)

def cam_cut(segments):
    """segments: list of (f_start, f_end, cam0, aim0, cam1, aim1) -> hard cuts between them"""
    for (fs, fe, c0, a0, c1, a1) in segments:
        cam([(fs, c0, a0), (fe, c1, a1)])

def finish_tags():
    for t in TAGS:
        con = t.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_Z"; con.up_axis = "UP_Y"

def V(p):   # frame at fraction p of the voice line
    return int(VOICE0 + p * VOICE_N)

# ===================================================================== reusable sets
def set_exterior(mode):
    light_preset(mode)
    ground("grass", GRASS, 80)
    mesh_obj("yard", [{"lo": (-7, -1, -0.49), "hi": (7, 8, 0.01), "tile": 1}], DIRT)
    mesh_obj("path", [{"lo": (-1.2, -30, -0.49), "hi": (1.2, -1, 0.01), "tile": 1}], DIRT)
    cottage(0, 8, 10, 6, lit=True)
    ring_trees(0, 10, 14, 40, 110, keep_out=lambda x, y: y < 2 and abs(x) < 10)
    forest([(-9, 4, 6), (9, 3, 5), (-12, 9, 7), (12, 10, 6)])
    flowers(60, (-12, 12, -12, -2)); tall_grass(260, (-20, 20, -20, -2))

def set_interior():
    light_preset("interior")
    mesh_obj("floor", [{"lo": (-7, -6, -0.3), "hi": (7, 6.2, 0), "tile": 1}], PLANK)
    walls = [((-7, 6, 0), (7, 6.4, 4)), ((-7.4, -6, 0), (-7, 6.4, 4)), ((7, -6, 0), (7.4, 6.4, 4))]
    mesh_obj("iwalls", [{"lo": a, "hi": b, "tile": 1} for a, b in walls], LOG)
    mesh_obj("ceiling", [{"lo": (-7.4, -6, 4), "hi": (7.4, 6.4, 4.3), "tile": 1}], PLANK)
    mesh_obj("beams", [((-7, y - 0.15, 3.7), (7, y + 0.15, 4.0)) for y in (-3, 0, 3)], WOOD)
    # table + cloth + food
    mesh_obj("table", [((-4.5, 1.6, 0), (-4.3, 1.8, 0.7)), ((4.3, 1.6, 0), (4.5, 1.8, 0.7)),
                       ((-4.5, 2.6, 0), (-4.3, 2.8, 0.7)), ((4.3, 2.6, 0), (4.5, 2.8, 0.7))], WOOD)
    mesh_obj("cloth", [((-4.7, 1.4, 0.7), (4.7, 3.0, 0.78)), ((-4.7, 1.38, 0.4), (4.7, 1.42, 0.78))], CLOTH)
    food = []
    for x in np.arange(-4.0, 4.1, 0.9):
        food.append(((x - 0.15, 1.7, 0.78), (x + 0.15, 2.0, 0.88), 0))
        food.append(((x + 0.2, 2.2, 0.78), (x + 0.32, 2.32, 1.05), 1))
    food += [((-0.3, 2.3, 0.78), (0.3, 2.7, 1.1), 2), ((-0.25, 2.35, 1.1), (0.25, 2.65, 1.2), 3)]
    mesh_obj("food", food, [mat_flat("bowl", C(230, 230, 220)), mat_flat("bottle", C(60, 110, 70)),
                            mat_flat("cake", C(200, 150, 90)), mat_flat("cream", C(250, 240, 230))])
    mesh_obj("bench", [((-4.6, 3.1, 0.5), (4.6, 3.6, 0.6)), ((-4.4, 3.2, 0), (-4.2, 3.5, 0.5)), ((4.2, 3.2, 0), (4.4, 3.5, 0.5))], WOOD)
    # planted detail: scythes hanging on the back wall
    for i, x in enumerate((-5.5, -4.6, 4.6, 5.5)):
        s = scythe(f"wall_scythe{i}", None, (x, 5.85, 1.6)); s.scale = (0.8, 0.8, 0.8)
    # back wall window + holy picture + garlands
    mesh_obj("iwin", [((-1.2, 5.95, 1.6), (1.2, 6.0, 3.0))], mat_flat("nightwin", C(30, 40, 80), 0.05, emit=0.4))
    gar = []
    for i in range(28):
        x = -6.5 + i * 0.48
        gar.append(((x, 5.8, 3.3 - 0.25 * math.sin(i / 27 * math.pi * 4) ** 2), (x + 0.22, 5.9, 3.52 - 0.25 * math.sin(i / 27 * math.pi * 4) ** 2), i % 4))
    mesh_obj("garland", gar, [mat_flat(f"g{i}", c) for i, c in enumerate([C(210, 40, 50), C(250, 220, 80), C(70, 160, 80), C(240, 240, 250)])])
    for x in (-4, 0, 4):
        mesh_obj("lantern", [((x - 0.15, -0.15 + 1, 3.2), (x + 0.15, 0.15 + 1, 3.55))], mat_flat("lamp", C(255, 200, 120), emit=5))
        point((x, 1, 3.0), 260)
    point((0, -4, 3.2), 180, (1, 0.8, 0.6), 1.5)
    point((0, 4.5, 2.8), 120, (1, 0.7, 0.45), 1.0)

def set_field(mode, cottage_far=True):
    light_preset(mode)
    ground("grass", GRASS, 120)
    mesh_obj("road", [{"lo": (-120, -1.5, -0.49), "hi": (120, 1.5, 0.01), "tile": 1}], DIRT)
    tall_grass(900, (-30, 30, 2, 30)); tall_grass(500, (-30, 30, -25, -2))
    ring_trees(0, 0, 30, 70, 160)
    if cottage_far:
        for (x, y) in ((-18, 40), (14, 46), (30, 38)):
            mesh_obj("farhouse", [{"lo": (x - 3, y - 2, 0), "hi": (x + 3, y + 2, 3), "tile": 1}], LOG)
            mesh_obj("farroof", [{"lo": (x - 3.4 + i * 0.3, y - 2.4 + i * 0.5, 3 + i * 0.5),
                                  "hi": (x + 3.4 - i * 0.3, y + 2.4 - i * 0.5, 3.5 + i * 0.5), "tile": 1} for i in range(5)], THATCH)

# ===================================================================== cast
def groom(pos, rot=0, **k):
    return make_char("PanMlody", "suit", pos, rot, hair=C(40, 30, 24), eye=C(60, 90, 160), tag="Pan Młody", **k)
def bride(pos, rot=0, **k):
    return make_char("PannaMloda", "bride", pos, rot, hair=C(150, 96, 40), eye=C(60, 120, 80), hat="wreath",
                     long_hair=True, tag="Panna Młoda", **k)
def czepiec(pos, rot=0, **k):
    return make_char("Czepiec", "peasant", pos, rot, hair=C(110, 70, 36), eye=C(90, 70, 50), beard=C(110, 70, 36),
                     hat="kapelusz", tag="Czepiec", **k)
def dziennikarz(pos, rot=0, **k):
    return make_char("Dziennikarz", "suit", pos, rot, hair=C(30, 30, 30), eye=C(70, 70, 70), glasses=True, tag="Dziennikarz", **k)
def poeta(pos, rot=0, **k):
    return make_char("Poeta", "suit", pos, rot, hair=C(120, 80, 40), eye=C(60, 90, 160), long_hair=True, tag="Poeta", **k)
def gospodarz(pos, rot=0, **k):
    return make_char("Gospodarz", "sukmana", pos, rot, hair=C(90, 70, 50), eye=C(70, 90, 120), beard=C(90, 70, 50),
                     tag="Gospodarz", **k)
def jasiek(pos, rot=0, **k):
    return make_char("Jasiek", "peasant", pos, rot, hair=C(220, 180, 90), eye=C(60, 110, 190), hat="peacock", tag="Jasiek", **k)
def dziad(pos, rot=0, **k):
    return make_char("Dziad", "rags", pos, rot, hair=C(200, 200, 200), eye=C(80, 80, 80), bald=True,
                     beard=C(240, 240, 240), tag="Dziad", **k)
def stanczyk(pos, rot=0, **k):
    return make_char("Stanczyk", "jester", pos, rot, hair=C(60, 40, 30), eye=C(30, 30, 30), hat="jester",
                     tag="Stańczyk", ghost=(0.55, 0.75, 1.0), **k)
def szela(pos, rot=0, **k):
    return make_char("Szela", "rags", pos, rot, hair=C(60, 40, 30), eye=C(200, 20, 20), beard=C(70, 40, 30),
                     tag="Szela", ghost=(1.0, 0.25, 0.2), **k)
def wernyhora(pos, rot=0, **k):
    return make_char("Wernyhora", "white", pos, rot, hair=C(240, 240, 240), eye=C(80, 120, 200), beard=C(240, 240, 240),
                     tag="Wernyhora", **k)
PEASANT_HAIR = [C(110, 70, 36), C(60, 40, 26), C(200, 160, 90), C(40, 30, 24), C(140, 100, 60)]
def peasant(i, pos, rot=0, woman=False, **k):
    if woman:
        return make_char(f"Chlopka{i}", "dress", pos, rot, hair=random.choice(PEASANT_HAIR), long_hair=True, **k)
    return make_char(f"Chlop{i}", random.choice(["peasant", "sukmana", "peasant"]), pos, rot,
                     hair=random.choice(PEASANT_HAIR), hat=random.choice([None, "kapelusz", None]), **k)

def horse(name, pos, rot=0):
    root = link(bpy.data.objects.new(name, None)); root.location = pos; root.rotation_euler.z = rot
    hm = mat_tex("horse", 8, 8, C(120, 78, 46), 0.08); dk = mat_flat("mane", C(40, 28, 20)); sad = mat_flat("saddle", C(150, 40, 40))
    body = mesh_obj(name + "_body", [((-0.45, -1.1, 1.0), (0.45, 1.1, 1.9), 0), ((-0.5, -0.3, 1.88), (0.5, 0.5, 1.98), 1)], [hm, sad], root)
    neck = mesh_obj(name + "_neck", [((-0.3, -0.35, 0), (0.3, 0.3, 1.0), 0), ((-0.08, 0.3, 0.1), (0.08, 0.42, 1.0), 1),
                                     ((-0.28, -0.95, 0.55), (0.28, -0.15, 1.05), 0), ((-0.3, -0.3, 1.0), (-0.18, -0.2, 1.2), 1),
                                     ((0.18, -0.3, 1.0), (0.3, -0.2, 1.2), 1), ((-0.29, -0.7, 0.85), (0.29, -0.6, 0.95), 2)],
                     [hm, dk, mat_flat("horse_eye", C(20, 20, 20))], root, (0, -1.0, 1.7))
    neck.rotation_euler.x = 0.35
    legs = []
    for i, (x, y) in enumerate(((-0.3, -0.85), (0.3, -0.85), (-0.3, 0.85), (0.3, 0.85))):
        legs.append(mesh_obj(f"{name}_leg{i}", [((-0.12, -0.12, -1.0), (0.12, 0.12, 0), 0), ((-0.13, -0.13, -1.0), (0.13, 0.13, -0.85), 1)],
                             [hm, dk], root, (x, y, 1.05)))
    tail = mesh_obj(name + "_tail", [((-0.08, 0, -0.9), (0.08, 0.16, 0.05))], dk, root, (0, 1.1, 1.8)); tail.rotation_euler.x = -0.4
    h = Char(); h.root = root; h.legs = legs; h.neck = neck; h.tail = tail; h.body = body
    return h

def gallop(h, f0, f1, period=10):
    f, s = f0, 1
    while f <= f1:
        for i, L in enumerate(h.legs):
            L.rotation_euler.x = 0.7 * s * (1 if i in (0, 3) else -1); L.keyframe_insert("rotation_euler", frame=f)
        h.body.location.z = 0.1 if s > 0 else 0; h.body.keyframe_insert("location", frame=f)
        h.neck.rotation_euler.x = 0.35 + 0.15 * s; h.neck.keyframe_insert("rotation_euler", frame=f)
        f += period // 2; s = -s

def ride(c, h):
    c.root.parent = h.root; c.root.location = (0, 0.1, 1.25); c.root.rotation_euler.z = 0
    c.legL.rotation_euler = (0.5, -0.5, 0); c.legR.rotation_euler = (0.5, 0.5, 0)

# ===================================================================== shots
def shot1():
    set_exterior("dusk")
    chochol("Chochol", (4.5, 4.0, 0))
    g = bride((-0.6, 6.6, 0), 0); p = groom((0.6, 6.6, 0), 0)
    for c in (g, p):
        idle(c, 1, N)
    hide(g.tag, [(1, True)]); hide(p.tag, [(1, True)])
    cam([(1, (3.5, -14, 2.6), (0, 6, 3.5)), (N, (2.0, -7.5, 2.0), (0, 6, 3.0))])

def shot2():
    set_interior()
    b = bride((-0.6, 3.3, 0)); g = groom((0.6, 3.3, 0))
    po = poeta((1.9, 3.3, 0)); dz = dziennikarz((3.1, 3.3, 0))
    cz = czepiec((-1.9, 3.3, 0)); go = gospodarz((-3.1, 3.3, 0))
    for c in (po, dz, cz):
        c.head_z_locked = True
    for c in (b, g, po, dz, cz, go):
        seated(c); idle(c, 1, N)
    js = jasiek((-2.6, 5.0, 0)); idle(js, 1, N)
    w = peasant(1, (-4.2, 4.9, 0), woman=True); idle(w, 1, N)
    # city guests "admire" the peasants: turn towards them
    rotz(po.head, [(1, 0), (V(0.2), 0.6), (N, 0.6)]); rotz(dz.head, [(1, 0), (V(0.3), 0.5), (N, 0.5)])
    rotz(cz.head, [(1, 0), (V(0.6), -0.3)])
    nod_talk(po, V(0.25), V(0.7)); laugh(dz, V(0.6), V(0.95))
    cam([(1, (-4.0, -4.2, 2.3), (-2.5, 3.0, 1.6)), (N, (3.5, -4.0, 2.3), (2.2, 3.0, 1.6))])

def shot3():
    set_interior()
    cz = czepiec((-1.0, 0.2, 0), -0.9); dz = dziennikarz((1.1, 0.4, 0), 0.9)
    b = bride((-0.6, 3.3, 0)); g = groom((0.6, 3.3, 0))
    for c in (b, g):
        seated(c); idle(c, 1, N)
    js = jasiek((-3.0, 4.6, 0), 0.3); idle(js, 1, N)
    idle(cz, 1, N); idle(dz, 1, N)
    # Czepiec raises his fist: "I'll fight for Poland!"
    rotx(cz.armR, [(1, 0), (V(0.05), 0.3), (V(0.15), 2.9), (V(0.45), 2.9), (V(0.55), 0.2)])
    nod_talk(cz, V(0.05), V(0.45))
    # Journalist waves it away and laughs
    rotx(dz.armL, [(1, 0), (V(0.5), 0), (V(0.58), 1.3)])
    roty(dz.armL, [(V(0.58), 0), (V(0.66), -0.6), (V(0.74), 0.4), (V(0.82), -0.5), (V(0.9), 0.2)])
    laugh(dz, V(0.6), N)
    cam([(1, (0.2, -4.4, 2.0), (0, 0.4, 1.7)), (N, (0.1, -3.6, 1.9), (0, 0.4, 1.7))])

def dance_circle(chars, center, radius, f0, f1, speed=0.02, hop=0.12, sway=False):
    n = len(chars)
    for i, c in enumerate(chars):
        a0 = i / n * 2 * math.pi
        f = f0
        while f <= f1 + 6:
            a = a0 + (f - f0) * speed
            x, y = center[0] + radius * math.cos(a), center[1] + radius * math.sin(a)
            z = hop * abs(math.sin((f - f0) * 0.35 + i)) if not sway else 0
            c.root.location = (x, y, z); c.root.keyframe_insert("location", frame=f)
            c.root.rotation_euler.z = a + (math.pi if speed > 0 else 0)
            if sway:
                c.root.rotation_euler.y = 0.08 * math.sin((f - f0) * 0.08 + i)
            c.root.keyframe_insert("rotation_euler", frame=f)
            f += 3
        if not sway:
            walk_cycle(c, f0, f1, period=12, swing=0.6, arms=False)
            rotx(c.armL, [(f0, 0), (f0 + 6, 2.6), (f1, 2.6)]); rotx(c.armR, [(f0, 0), (f0 + 6, 2.6), (f1, 2.6)])
        else:
            walk_cycle(c, f0, f1, period=40, swing=0.2, arms=True)

def shot4():
    set_interior()
    cast = [bride((0, 0, 0)), groom((0, 0, 0)), jasiek((0, 0, 0)), czepiec((0, 0, 0)), poeta((0, 0, 0)),
            peasant(1, (0, 0, 0), woman=True), dziennikarz((0, 0, 0)), peasant(2, (0, 0, 0))]
    dance_circle(cast, (0, -0.3), 2.0, 1, N, speed=0.03)
    for c in cast:
        idle(c, 1, N)
    cam([(1, (0, -5.9, 3.0), (0, -0.3, 1.0)), (N, (0.4, -5.4, 3.7), (0, -0.3, 0.6))])

def shot5():
    set_exterior("night")
    ch = chochol("Chochol", (3.2, 3.2, 0))
    g = groom((0.3, 2.2, 0), -1.25); idle(g, 1, N)
    rotx(g.armR, [(1, 0), (V(0.1), 0), (V(0.2), 1.45), (N, 1.45)])
    laugh(g, V(0.45), N)
    cam([(1, (-2.6, -3.5, 1.9), (2.0, 3.0, 1.5)), (N, (-1.8, -2.4, 1.8), (2.0, 3.0, 1.5))])

def shot6():
    set_exterior("night")
    ch = chochol("Chochol", (3.2, 3.2, 0), alive=True)
    # comes alive: shiver, then hops forward
    f = 1; s = 1
    while f < N:
        ch.body.rotation_euler.y = 0.07 * s if f > V(0.0) else 0; ch.body.keyframe_insert("rotation_euler", frame=f)
        f += 3; s = -s
    locs(ch.root, [(1, (3.2, 3.2, 0)), (V(0.3), (3.2, 3.2, 0)), (V(0.38), (2.8, 2.2, 0.4)), (V(0.46), (2.5, 1.3, 0)), (N, (2.4, 1.0, 0))])
    rotx(ch.arm, [(1, 0), (V(0.4), 0.6)]); rotx(ch.armL, [(1, 0), (V(0.4), 0.6)])
    ghosts = [stanczyk((0.0, 6.0, 0), 0.4), szela((5.5, 5.8, 0), -0.4), wernyhora((-1.5, 5.0, 0), 0.6),
              make_char("Rycerz", "suit", (6.5, 3.5, 0), -0.8, hair=C(20, 20, 20), tag="Zawisza", ghost=(0.6, 0.8, 1.0))]
    for gch in ghosts:
        fade(gch, [(1, 0.0), (V(0.55), 0.0), (V(0.85), 0.75)])
        hide(gch.tag, [(1, True), (V(0.7), False)])
        idle(gch, 1, N)
    point((2.5, 1.5, 3.0), 60, (0.6, 0.8, 1.0), 1.0)
    cam([(1, (0.4, -3.4, 1.4), (2.6, 2.6, 1.6)), (N, (0.2, -4.0, 1.6), (2.4, 3.0, 1.9))])

def shot7():
    set_exterior("night")
    ch = chochol("Chochol", (0.8, 6.6, 0), alive=True)
    # part A - guests meet ghosts (wide), B - Dziennikarz vs Stanczyk, C - Dziad vs Szela
    dz = dziennikarz((-3.0, 5.0, 0), -1.3); st = stanczyk((-1.3, 5.1, 0), 1.3)
    dd = dziad((3.4, 5.2, 0), -1.2); sz = szela((5.1, 5.4, 0), 1.4)
    for c in (dz, st, dd, sz):
        idle(c, 1, N)
    fade(st, [(1, 0.75)]); fade(sz, [(1, 0.75)])
    a, b = V(0.43), V(0.76)
    # reactions: step back in fear
    locs(dz.root, [(a, (-3.0, 5.0, 0)), (a + 12, (-3.4, 4.9, 0))]); rotx(dz.armL, [(a, 0), (a + 8, 1.3)]); rotx(dz.armR, [(a, 0), (a + 8, 1.3)])
    rotx(st.armR, [(a, 0), (a + 10, 1.4)]); laugh(st, a + 10, b)
    locs(dd.root, [(b, (3.4, 5.2, 0)), (b + 12, (3.0, 5.1, 0))]); rotx(dd.armL, [(b, 0), (b + 8, 1.4)]); rotx(dd.armR, [(b, 0), (b + 8, 1.4)])
    rotx(sz.armR, [(b, 0), (b + 8, 1.5)]); rotx(sz.armL, [(b, 0), (b + 8, 1.5)])
    point((-2.2, 3.5, 3), 60, (0.6, 0.8, 1.0)); point((4.3, 3.8, 3), 80, (1.0, 0.3, 0.2))
    cam_cut([(1, a - 1, (0.6, -3.2, 3.0), (0.6, 5.0, 1.3), (0.6, -2.4, 2.8), (0.6, 5.0, 1.3)),
             (a, b - 1, (-2.2, 0.0, 1.9), (-2.2, 5.0, 1.5), (-2.2, 0.5, 1.9), (-2.2, 5.0, 1.5)),
             (b, N, (4.2, 0.2, 1.9), (4.2, 5.3, 1.5), (4.2, 0.6, 1.9), (4.2, 5.3, 1.5))])

def shot8():
    set_exterior("night")
    go = gospodarz((-0.7, 3.0, 0), -0.9); we = wernyhora((0.9, 3.1, 0), 0.9)
    for c in (go, we):
        idle(c, 1, N)
    point((0.1, 2.4, 2.6), 80, (0.85, 0.9, 1.0), 1.5)
    we_mat = [m for ob in bpy.data.objects if ob.name.startswith("Wernyhora_") and ob.type == "MESH" for m in ob.data.materials]
    hand_off = V(0.55)
    hw = golden_horn("horn_w", we.armR, (0, -0.25, -0.65)); hw.rotation_euler = (math.pi / 2, 0, 0)
    hg = golden_horn("horn_g", go.armR, (0, -0.25, -0.65)); hg.rotation_euler = (math.pi / 2, 0, 0)
    hide(hw, [(1, False), (hand_off, True)]); hide(hg, [(1, True), (hand_off, False)])
    rotx(we.armR, [(1, 0.2), (V(0.1), 1.2), (hand_off, 1.3), (hand_off + 10, 0.2)])
    rotx(go.armR, [(1, 0), (V(0.3), 0), (hand_off, 1.2), (hand_off + 14, 2.9), (N, 2.9)])
    nod_talk(we, V(0.0), V(0.5))
    glow = point((0, 2.3, 2.4), 0, (1.0, 0.8, 0.3), 0.3)
    glow.data.energy = 0; glow.data.keyframe_insert("energy", frame=1)
    glow.data.energy = 0; glow.data.keyframe_insert("energy", frame=V(0.1))
    glow.data.energy = 220; glow.data.keyframe_insert("energy", frame=hand_off + 14)
    cam([(1, (0.1, -2.6, 2.0), (0.1, 3.0, 2.0)), (N, (0.1, -1.6, 2.1), (0.1, 3.0, 2.3))])

def crowd_with_scythes(rows, cols, origin, spacing=(1.3, 1.6), sleepy=False, raise_at=None, jitter=True, lock_heads=False):
    cr = []
    for r in range(rows):
        for c in range(cols):
            x = origin[0] + (c - (cols - 1) / 2) * spacing[0] + (random.uniform(-0.25, 0.25) if jitter else 0)
            y = origin[1] + r * spacing[1] + (random.uniform(-0.2, 0.2) if jitter else 0)
            p = peasant(r * 10 + c, (x, y, 0), random.uniform(-0.15, 0.15), woman=(random.random() < 0.2), sleepy=sleepy)
            s = scythe(f"scythe_{r}_{c}", p.armR, (0, -0.05, -0.6))
            rotx(p.armR, [(1, 0.25)])
            if raise_at:
                f = raise_at + random.randint(0, 20)
                rotx(p.armR, [(f, 0.25), (f + 8, 0.9)])
            p.head_z_locked = lock_heads
            idle(p, 1, N)
            cr.append(p)
    return cr

def shot9():
    set_field("predawn")
    crowd_with_scythes(3, 6, (0, 4.0), raise_at=V(0.5))
    cam([(1, (0.0, -3.0, 0.6), (0, 6, 2.6)), (N, (0.0, -1.6, 1.0), (0, 6, 2.4))])

def shot10():
    set_exterior("night")
    go = gospodarz((-1.0, 3.6, 0), -1.3); idle(go, 1, N)
    h = horse("Kon", (1.2, 4.0, 0), -math.pi / 2)   # facing +X
    js = jasiek((0, 0, 0)); ride(js, h); idle(js, 1, N)
    hand = V(0.32)
    hg = golden_horn("horn_g", go.armR, (0, -0.25, -0.65)); hg.rotation_euler = (math.pi / 2, 0, 0)
    hj = golden_horn("horn_j", js.armL, (0, -0.25, -0.65)); hj.rotation_euler = (math.pi / 2, 0, 0)
    hide(hg, [(1, False), (hand, True)]); hide(hj, [(1, True), (hand, False)])
    rotx(go.armR, [(1, 0.6), (hand - 8, 1.4), (hand, 1.4), (hand + 10, 0.1)])
    rotz(js.root, [(1, math.pi / 2), (hand + 6, math.pi / 2), (hand + 12, 0)])
    rotx(js.armL, [(1, 0.2), (hand - 6, 1.3), (hand + 10, 2.6), (N, 2.6)])
    go_f = V(0.5)
    locs(h.root, [(1, (1.2, 4.0, 0)), (go_f, (1.2, 4.0, 0)), (N, (14, 6.0, 0))])
    gallop(h, go_f, N)
    cam([(1, (0.2, -0.8, 2.0), (0.3, 4.0, 1.9)), (go_f, (0.2, -0.8, 2.0), (0.5, 4.0, 1.9)), (N, (1.2, -0.8, 2.0), (6.0, 5.0, 1.9))])

def shot11():
    set_field("predawn")
    h = horse("Kon", (-6, 0, 0), -math.pi / 2)
    js = jasiek((0, 0, 0)); ride(js, h)
    hat = bpy.data.objects["Jasiek_hat"]
    feathers = [o for o in bpy.data.objects if o.name.startswith("Jasiek_fe")]
    hj = golden_horn("horn_j", js.armL, (0, -0.25, -0.65)); hj.rotation_euler = (math.pi / 2, 0, 0)
    gallop(h, 1, N)
    stop = V(0.62)
    locs(h.root, [(1, (-6, 0, 0)), (N, (8, 0, 0))])
    # hat flies off (detach: animate hat + feathers in world via an empty)
    hat_root = link(bpy.data.objects.new("hat_root", None))
    hat_root.parent = js.head
    for o in [hat] + feathers:
        o.parent = hat_root
    hf = V(0.18)
    locs(hat_root, [(1, (0, 0, 0)), (hf, (0, 0, 0)), (hf + 10, (0, 0.9, 0.6)), (hf + 24, (0, 2.4, -1.3)), (N, (0, 2.6, -2.6))])
    rotx(hat_root, [(hf, 0), (hf + 24, 1.8)])
    # Jasiek leans down, reaching back for the hat
    lean = V(0.36)
    roty(js.root, [(1, 0), (lean, 0), (lean + 10, 0.7), (stop + 6, 0.7), (N, 0.2)])
    rotx(js.armR, [(1, 0.2), (lean, 0.2), (lean + 10, -0.9)])
    # horn slips from the other hand and falls in slow motion
    drop = V(0.48)
    rotx(js.armL, [(1, 1.0), (drop - 4, 1.0), (drop + 6, 0.1)])
    hd = golden_horn("horn_drop", None, (0, 0, 0))
    hide(hj, [(1, False), (drop, True)]); hide(hd, [(1, True), (drop, False)])
    hx = -6 + 14 * (drop - 1) / (N - 1)
    land = drop + 40
    locs(hd, [(drop, (hx + 0.4, -0.7, 2.4)), (drop + 20, (hx + 0.9, -1.0, 1.4)), (land, (hx + 1.1, -1.2, 0.08)), (N, (hx + 1.1, -1.2, 0.08))])
    hd.rotation_euler = (0.3, 0, 0); hd.keyframe_insert("rotation_euler", frame=drop)
    hd.rotation_euler = (1.4, 0.8, 2.2); hd.keyframe_insert("rotation_euler", frame=land)
    # camera follows the rider, then stays with the horn in the grass
    cam([(1, (-6, -6.0, 2.0), (-6, 0, 1.9)), (drop, (hx, -6.0, 2.0), (hx, 0, 1.9)),
         (land, (hx + 1.0, -4.0, 0.9), (hx + 1.1, -1.2, 0.3)), (N, (hx + 1.0, -3.2, 0.6), (hx + 1.1, -1.2, 0.2))])

def shot12():
    set_field("dawn"); mist()
    cr = crowd_with_scythes(2, 6, (0, 3.0), lock_heads=True)
    for i, p in enumerate(cr):
        rotz(p.head, [(1, 0), (int(N * 0.3) + i * 3, 0.5 * (-1) ** i), (int(N * 0.7) + i * 2, -0.3 * (-1) ** i), (N, 0)])
    cam([(1, (0, -6.0, 1.6), (0, 3.5, 2.0)), (N, (0, -3.6, 1.6), (0, 3.5, 2.0))])

def shot13():
    set_field("dawn"); mist()
    ch = chochol("Chochol", (0, 3.0, 0), alive=True)
    fiddle("fiddle", ch.armL, (0, -0.15, -0.7))
    rotx(ch.armL, [(1, 1.2)]); f = 1; s = 1
    while f <= N:
        ch.arm.rotation_euler = (1.1, 0, 0.5 * s); ch.arm.keyframe_insert("rotation_euler", frame=f)
        ch.body.rotation_euler.y = 0.04 * s; ch.body.keyframe_insert("rotation_euler", frame=f)
        f += 12; s = -s
    cast = [peasant(i, (0, 0, 0), woman=(i % 3 == 0), sleepy=True) for i in range(7)] + [gospodarz((0, 0, 0), sleepy=True)]
    dance_circle(cast, (0, 3.0), 3.0, 1, N, speed=0.008, sway=True)
    sy = []
    for i in range(6):   # dropped scythes in the grass
        a = i / 6 * 2 * math.pi + 0.3
        s_ = scythe(f"ground_scythe{i}", None, (5 * math.cos(a), 3 + 5 * math.sin(a), 0.05))
        s_.rotation_euler = (math.pi / 2, 0, a)
    cam([(1, (-4.0, -4.0, 2.4), (0, 3.0, 1.5)), (N, (3.0, -4.6, 2.2), (0, 3.0, 1.5))])

def shot14():
    set_field("dawn"); mist()
    js = jasiek((0, 0, 0), 0.2); idle(js, 1, N)
    rotx(js.armR, [(1, 0.5)])
    rope_only("sznur", js.armR, (0, -0.05, -0.62))
    rotx(js.head, [(1, 0.35)])
    cast = [peasant(i, (0, 0, 0), sleepy=True) for i in range(6)]
    dance_circle(cast, (6, 26, 0), 3.0, 1, N, speed=0.008, sway=True)
    for c in cast:
        if c.tag:
            hide(c.tag, [(1, True)])
    cam([(1, (0.4, -2.0, 1.5), (0, 0, 1.2)), (N, (1.5, -9.0, 4.0), (1.0, 6.0, 1.0))])

def shot15():
    set_field("dawn"); mist(vertical=False)
    ch = chochol("Chochol", (0, 3.0, 0), alive=True)
    fiddle("fiddle", ch.armL, (0, -0.15, -0.7)); rotx(ch.armL, [(1, 1.2)])
    f = 1; s = 1
    while f <= N:
        ch.arm.rotation_euler = (1.1, 0, 0.5 * s); ch.arm.keyframe_insert("rotation_euler", frame=f); f += 12; s = -s
    inner = [peasant(i, (0, 0, 0), woman=(i % 3 == 0), sleepy=True) for i in range(8)]
    outer = [peasant(20 + i, (0, 0, 0), woman=(i % 4 == 0), sleepy=True) for i in range(12)] + [jasiek((0, 0, 0), sleepy=True)]
    dance_circle(inner, (0, 3.0), 3.0, 1, N, speed=0.008, sway=True)
    dance_circle(outer, (0, 3.0), 5.5, 1, N, speed=-0.006, sway=True)
    for c in inner + outer:
        if c.tag and c.name != "Jasiek":
            hide(c.tag, [(1, True)])
    cam([(1, (0, -6.0, 4.0), (0, 3.0, 1.0)), (N, (0, -8.0, 14.0), (0, 3.0, 0.0))])

globals()[f"shot{SHOT}"]()
finish_tags()

# ===================================================================== render
outdir = os.path.join(HERE, "renders", f"shot_{SHOT:02d}")
if PREVIEW or ONE_FRAME:
    f = ONE_FRAME or 1
    scn.frame_set(f)
    os.makedirs(os.path.join(HERE, "renders", "preview"), exist_ok=True)
    scn.render.filepath = os.path.join(HERE, "renders", "preview", f"shot_{SHOT:02d}_f{f:03d}.png")
    bpy.ops.render.render(write_still=True)
else:
    os.makedirs(outdir, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "blend", f"shot_{SHOT:02d}.blend")) if os.makedirs(os.path.join(HERE, "blend"), exist_ok=True) is None else None
    im = scn.render.image_settings
    im.file_format = "JPEG"; im.quality = 92
    scn.render.filepath = os.path.join(outdir, "f_")
    bpy.ops.render.render(animation=True)
print(f"SHOT_DONE {SHOT} frames={N}")
