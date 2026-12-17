"""'Hamlet wyjaśniony w Minecrafcie' - Elsinore (Kronborg-style castle with copper spires over the Øresund).
   New assets: castle exterior (sandstone wings, copper roofs and spires, ramparts with cannons over the sea),
   throne hall (checkered floor, carpet, thrones, Dannebrog banners, stained windows, chandeliers, feast tables, stage),
   the queen's chamber with the arras, a river with a weeping willow, a carrack at sea, a harbour pier.
   Violence is symbolic: flashes, green poison sparks, souls rising.
  & "E:\\blender.exe" --background --python hamlet_shots.py -- --shot 3 --frame 40
"""
import os
_k = open(os.path.join(KIT, "latarnie", "latarnie_shots.py"), encoding="utf-8").read()
exec(_k[:_k.rindex("# ===================================================================== shots")])

cam_data.clip_end = 6000
TAG_COL.update({"Hamlet": (0.4, 0.85, 1.0), "Klaudiusz": (1.0, 0.3, 0.3), "Gertruda": (0.95, 0.55, 1.0), "Ofelia": (1.0, 0.75, 0.85),
                "Poloniusz": (1.0, 0.85, 0.3), "Laertes": (0.5, 1.0, 0.6), "Horacy": (1.0, 0.65, 0.3), "Duch": (0.6, 0.9, 1.0),
                "Fortynbras": (0.5, 0.7, 1.0), "Aktor": (1.0, 0.9, 0.5), "Król": (0.6, 0.9, 1.0)})

_me_orig = mat_emit
def mat_emit(name, col, strength=1.0, alpha=1.0):
    m = _me_orig(name, col, strength, alpha)
    if alpha < 1.0:
        try:
            m.surface_render_method = "BLENDED"
        except (AttributeError, TypeError):
            pass
    return m
for _m in bpy.data.materials:
    if _m.name.startswith(("lampcone", "haze", "gfog", "tag_bg")):
        try:
            _m.surface_render_method = "BLENDED"
        except (AttributeError, TypeError):
            pass

# ===================================================================== light
def day_light(azim=-30, elev=42):
    sky((0.22, 0.42, 0.82), (0.74, 0.82, 0.92), None, 1.0)
    return sun(3.8, (1.0, 0.96, 0.9), elev, azim, angle=1.0)

def dusk_light(azim=-60, elev=8):
    sky((0.16, 0.2, 0.46), (1.0, 0.54, 0.32), None, 0.8)
    return sun(3.6, (1.0, 0.6, 0.36), elev, azim, angle=1.2)

def night_light():
    return night(0.3, glow=(0.05, 0.07, 0.12), top=(0.004, 0.006, 0.02))

def indoor_light(strength=0.35):
    sky((0.05, 0.05, 0.07), (0.09, 0.08, 0.08), None, strength)

GOLDT = (1.0, 0.82, 0.35); REDT = (1.0, 0.25, 0.22); GREENT = (0.45, 1.0, 0.35); BLUET = (0.55, 0.85, 1.0)

# ===================================================================== materials
def _brick(col, mortar, w=8, h=4):
    return lambda x, y: mortar if y % h == 0 or (x + (w // 2 if (y // h) % 2 else 0)) % w == 0 else \
        tuple(max(0, min(1, v * random.uniform(0.93, 1.06))) for v in col)
SANDW = mat_tex("sandw", 16, 16, None, 0.04, _brick(C(206, 192, 162), C(170, 156, 128)))
STONE = mat_tex("stoneg", 16, 16, None, 0.05, _brick(C(150, 148, 142), C(112, 110, 106)))
STONE_I = mat_tex("stonei", 16, 16, None, 0.05, _brick(C(126, 118, 108), C(92, 86, 80)))
COPPER = mat_tex("copper", 16, 16, None, 0.05, lambda x, y: C(76, 140, 116) if y % 4 == 0 else random.choice([C(102, 172, 146), C(96, 164, 140), C(112, 180, 152)]))
TRIMS = mat_flat("trims", C(228, 218, 190))
GLASS_N = mat_r("glassn", C(36, 44, 58), 0.15, 0.02)
WIN_L = mat_emit("winl", (1.0, 0.72, 0.4), 3.0)
STAINED = mat_layers("stained", 8, 16, lambda x, y: C(30, 30, 34) if x % 4 == 0 or y % 4 == 0 else C(120, 120, 140),
                     lambda x, y: (0, 0, 0) if x % 4 == 0 or y % 4 == 0 else random.choice([C(220, 40, 40), C(40, 90, 230), C(240, 200, 50), C(40, 170, 80), C(170, 60, 200)]), emit=2.6)
GRASS = mat_tex("grassh", 16, 16, None, 0.1, lambda x, y: random.choice([C(92, 140, 60), C(104, 150, 66), C(82, 128, 54), C(110, 156, 72)]))
COBBLE = mat_tex("cobble", 16, 16, None, 0.08, lambda x, y: C(96, 92, 88) if x % 4 == 0 or (y + (2 if (x // 4) % 2 else 0)) % 4 == 0 else random.choice([C(150, 146, 140), C(136, 132, 128), C(160, 156, 150)]))
SEA = mat_tex("sea", 16, 16, None, 0.05, lambda x, y: random.choice([C(40, 86, 130), C(46, 94, 140), C(36, 78, 122), C(70, 120, 160) if random.random() < 0.15 else C(40, 86, 130)]))
SEA_N = mat_tex("sean", 16, 16, None, 0.05, lambda x, y: random.choice([C(14, 24, 40), C(18, 30, 48), C(30, 46, 70) if random.random() < 0.15 else C(14, 24, 40)]))
ROCKG = mat_tex("rockg", 16, 16, None, 0.15, lambda x, y: random.choice([C(110, 106, 100), C(92, 90, 86), C(126, 122, 116)]))
CHECK = mat_tex("checker", 16, 16, None, 0.03, lambda x, y: C(232, 228, 216) if ((x // 8) + (y // 8)) % 2 else C(44, 40, 46))
CARPET = mat_tex("carpet", 8, 16, None, 0.03, lambda x, y: C(200, 160, 50) if x in (0, 7) else C(146, 22, 30))
PLANK = mat_tex("plank", 16, 16, None, 0.06, lambda x, y: C(110, 74, 44) if y % 4 == 0 else random.choice([C(150, 104, 64), C(140, 96, 58), C(158, 112, 70)]))
BEAM = mat_flat("beamw", C(70, 46, 30))
REDCLOTH = mat_flat("redcloth", C(170, 24, 32)); WHITECL = mat_flat("whitecl", C(240, 238, 232))
GOLDF = mat_r("goldf", C(220, 170, 60), 0.3, 0.03)
VELVET = mat_flat("velvet", C(130, 20, 34))
TAPESTRY = mat_tex("tapestry", 16, 16, None, 0.05, lambda x, y: C(170, 140, 60) if x in (0, 15) or y in (0, 15) else
                   (C(60, 110, 60) if (x - 8) ** 2 + (y - 6) ** 2 < 14 else (C(100, 66, 40) if 7 <= x <= 8 and y > 8 else
                    (C(150, 100, 60) if 3 <= x <= 5 and 10 <= y <= 12 else C(130, 30, 40)))))
SAIL = mat_tex("sail", 8, 8, C(236, 228, 206), 0.04)
HULL = mat_tex("hull", 16, 16, None, 0.05, lambda x, y: C(70, 46, 28) if y % 3 == 0 else random.choice([C(110, 74, 44), C(100, 66, 40)]))
WATER_R = mat_tex("river", 16, 16, None, 0.05, lambda x, y: random.choice([C(50, 96, 110), C(56, 104, 118), C(80, 130, 140) if random.random() < 0.15 else C(50, 96, 110)]))
LEAF = mat_tex("leafw", 8, 8, None, 0.12, lambda x, y: random.choice([C(96, 150, 70), C(80, 132, 60), C(110, 160, 80)]))
BARK2 = mat_flat("bark2", C(96, 76, 56))
POISON = mat_emit("poison", (0.35, 1.0, 0.2), 6.0)
BLOOD_SAFE = mat_emit("hitfx", (1.0, 0.85, 0.4), 6.0)

# ===================================================================== small generic helpers (from GKMC)
class Acc:
    def __init__(self):
        self.d = {}
    def box(self, mat, lo, hi, tile=None):
        self.d.setdefault(mat.name, (mat, []))[1].append({"lo": lo, "hi": hi, "tile": tile} if tile else (lo, hi))
    def flush(self, prefix):
        out = []
        for i, (m, bx) in enumerate(self.d.values()):
            for j in range(0, len(bx), 15000):
                out.append(mesh_obj(f"{prefix}{i}_{j}", bx[j:j + 15000], m))
        self.d = {}
        return out

def T(name, txt, loc, size, col, f0, f1=None, cam_xy=None):
    rz = face_rz(loc, cam_xy) if cam_xy else 0.0
    return ftext(name, txt, loc, size, col, f0, f1, rot=(math.pi / 2, 0, rz))

def flag_cloth(name, x, y, z, kind="dk", h=5.0, rz=0.0, w=2.4, fh=1.6):
    """pole + waving Dannebrog ('dk') or Norwegian ('no') flag; cloth extends along local +X"""
    mesh_obj(name + "_pole", [((x - 0.06, y - 0.06, z), (x + 0.06, y + 0.06, z + h)), ((x - 0.12, y - 0.12, z + h), (x + 0.12, y + 0.12, z + h + 0.2))], GOLDF)
    if kind == "dk":
        fn = lambda u, v: C(240, 240, 236) if u in (5, 6) or v in (3, 4) else C(196, 20, 36)
    else:
        fn = lambda u, v: C(30, 50, 140) if u in (5, 6) or v in (3, 4) else (C(240, 240, 236) if u in (4, 7) or v in (2, 5) else C(196, 20, 36))
    m = mat_tex(name + "_m", 16, 8, None, 0.0, fn)
    r = root_at(name + "_r", (x, y, z + h - fh / 2), rz)
    cl = mesh_obj(name + "_cloth", [((0, -0.03, -fh / 2), (w, 0.03, fh / 2))], m, r)
    for f in range(1, N + 12, 12):
        r.rotation_euler.z = rz + 0.12 * math.sin(f * 0.3); r.keyframe_insert("rotation_euler", index=2, frame=f)
    return r

def hit_fx(name, loc, f, col=(1.0, 0.85, 0.4), n=10, energy=900):
    m = mat_emit(name + "_m", col, 6)
    for i in range(n):
        p = mesh_obj(f"{name}{i}", [((-0.05, -0.05, -0.05), (0.05, 0.05, 0.05))], m, None, loc)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=f - 1)
        p.scale = (1.4,) * 3; p.keyframe_insert("scale", frame=f); p.keyframe_insert("location", frame=f)
        a = random.uniform(0, 2 * math.pi); e = random.uniform(-0.6, 1.0)
        p.location = (loc[0] + 0.8 * math.cos(a), loc[1] + 0.8 * math.sin(a), loc[2] + 0.8 * e)
        p.keyframe_insert("location", frame=f + 8)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f + 9)
    L = point(loc, 0, col, 0.3)
    energy_keys(L, [(1, 0), (f - 1, 0), (f, energy), (f + 6, 0)])

def collapse(c, f0, dur=10, back=True, z_end=0.27):
    """fall onto the back (head to local +Y) or the front"""
    r = c.root
    kx(r, f0, 0.0); kx(r, f0 + dur, -math.pi / 2 if back else math.pi / 2)
    klz(r, f0, r.location.z); klz(r, f0 + dur, r.location.z + z_end - 0.0)
    arm_fwd(c.armL, [(f0, 0.2), (f0 + dur, 2.6)]); arm_fwd(c.armR, [(f0, 0.2), (f0 + dur, 2.4)])

def soul_rise(maker, xyz, f0, tint=(0.75, 0.9, 1.0), name=None, rise=7.0, dur=70, alpha=0.5):
    g = maker()
    ghost_all(g, tint, alpha)
    if g.tag:
        hide(g.tag, [(1, True)])
    p = xyz
    locs(g.root, [(1, (p[0], p[1], p[2] - 50)), (f0 - 1, (p[0], p[1], p[2] - 50)), (f0, (p[0], p[1], p[2])), (f0 + dur, (p[0], p[1], p[2] + rise))])
    arm_fwd(g.armL, [(f0, 0.3), (f0 + 20, 2.6)]); arm_fwd(g.armR, [(f0, 0.3), (f0 + 20, 2.6)])
    sparkles((name or g.name) + "_sp", (p[0], p[1], p[2]), f0, n=24)
    L = point((p[0], p[1], p[2] + 1.5), 0, tint, 1.0)
    energy_keys(L, [(1, 0), (f0, 0), (f0 + 6, 160), (f0 + dur, 0)])
    return g

def memory_frame(name, loc, rz, f_in, s=1.0, col=(1.0, 0.8, 0.5)):
    r = holo_root(name, loc, rz, f_in, s)
    mesh_obj(name + "_frame", [((-1.6, -0.02, -0.2), (1.6, 0.02, -0.12)), ((-1.6, -0.02, 2.9), (1.6, 0.02, 2.98)), ((-1.6, -0.02, -0.2), (-1.52, 0.02, 2.98)),
                               ((1.52, -0.02, -0.2), (1.6, 0.02, 2.98))], mat_emit(name + "_fr", col, 2.5), r)
    mesh_obj(name + "_bg", [((-1.52, 0.05, -0.12), (1.52, 0.06, 2.9))], mat_emit(name + "_bgm", (0.25, 0.16, 0.08), 1.0, alpha=0.55), r)
    return r

def green_drops(name, loc, f0, f1, every=4, parent=None, fall=0.5):
    k = 0
    for f in range(f0, f1, every):
        d = mesh_obj(f"{name}{k}", [((-0.03, -0.03, -0.04), (0.03, 0.03, 0.04))], POISON, parent, loc)
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=f)
        d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=f + 1); d.keyframe_insert("location", frame=f)
        d.location.z -= fall; d.keyframe_insert("location", frame=f + 8)
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=f + 9)
        k += 1

def vial(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_vial", [((-0.05, -0.05, -0.8), (0.05, 0.05, -0.62), 0), ((-0.025, -0.025, -0.86), (0.025, 0.025, -0.8), 1)],
                    [POISON, mat_flat("cork", C(150, 110, 70))], a, (0, -0.1, 0))

def skull(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    w = mat_flat("bone", C(236, 230, 210)); k = mat_flat("skeye", C(20, 18, 18))
    return mesh_obj(c.name + "_skull", [((-0.13, -0.13, -0.98), (0.13, 0.13, -0.72), 0), ((-0.09, -0.12, -1.02), (0.09, 0.08, -0.96), 0),
                                        ((-0.1, -0.14, -0.88), (-0.03, -0.12, -0.81), 1), ((0.03, -0.14, -0.88), (0.1, -0.12, -0.81), 1),
                                        ((-0.02, -0.14, -0.93), (0.02, -0.12, -0.9), 1)], [w, k], a, (0, -0.12, 0))

def rapier(c, arm="R", poisoned=False, name=None):
    a = c.armR if arm == "R" else c.armL
    nm = name or (c.name + ("_psword" if poisoned else "_rapier"))
    b = [((-0.022, -1.05, -0.022), (0.022, -0.1, 0.022), 0), ((-0.14, -0.12, -0.03), (0.14, -0.08, 0.03), 1),
         ((-0.03, -0.08, -0.03), (0.03, 0.08, 0.03), 1), ((-0.06, -0.14, -0.06), (0.06, -0.1, 0.06), 1)]
    mats = [STEEL, GOLD]
    if poisoned:
        b.append(((-0.03, -1.07, -0.03), (0.03, -0.75, 0.03), 2)); mats.append(POISON)
    return mesh_obj(nm, b, mats, a, (0, -0.02, -0.62))

def letter_obj(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_letter", [((-0.18, -0.02, -0.14), (0.18, 0.0, 0.14), 0), ((-0.04, -0.03, -0.04), (0.04, -0.02, 0.04), 1)],
                    [PAPER, mat_flat("sealr", C(170, 20, 30))], a, (0, -0.2, -0.7))

def ruff(c):
    return mesh_obj(c.name + "_ruff", [((-0.3, -0.2, 0.72), (0.3, 0.2, 0.82))], WHITECL, c.body)

def cloud_over(c, f0, f1):
    """a little grey rain cloud above the head"""
    m = mat_flat("raincl", C(110, 112, 120))
    cl = mesh_obj(c.name + "_cloud", [((-0.5, -0.3, 2.6), (0.5, 0.3, 2.9)), ((-0.3, -0.25, 2.85), (0.35, 0.25, 3.05))], m, c.root)
    cl.scale = (0, 0, 0); cl.keyframe_insert("scale", frame=1); cl.keyframe_insert("scale", frame=f0); cl.scale = (1, 1, 1); cl.keyframe_insert("scale", frame=f0 + 6)
    dm = mat_flat("raindrop", C(120, 170, 255), emit=1.5)
    k = 0
    for f in range(f0 + 6, f1, 3):
        x = random.uniform(-0.4, 0.4)
        d = mesh_obj(f"{c.name}_rain{k}", [((-0.02, -0.02, -0.06), (0.02, 0.02, 0.06))], dm, c.root, (x, random.uniform(-0.2, 0.2), 2.6))
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=f); d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=f + 1)
        d.keyframe_insert("location", frame=f); d.location.z = 2.0; d.keyframe_insert("location", frame=f + 6)
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=f + 7)
        k += 1
    return cl

def jester_hat(c, f):
    r, y = mat_flat("jr", C(200, 40, 40)), mat_flat("jy", C(230, 190, 40))
    h = mesh_obj(c.name + "_jhat2", [((-0.27, -0.27, 0.44), (0.27, 0.27, 0.62), 0), ((-0.45, -0.08, 0.55), (-0.2, 0.08, 0.72), 0),
                                     ((-0.55, -0.06, 0.4), (-0.4, 0.06, 0.6), 1), ((0.2, -0.08, 0.55), (0.45, 0.08, 0.72), 1), ((0.4, -0.06, 0.4), (0.55, 0.06, 0.6), 0)], [r, y], c.head)
    h.scale = (0, 0, 0); h.keyframe_insert("scale", frame=1); pop(h, f, 4)
    return h

def nordic_helmet(c):
    return mesh_obj(c.name + "_nh", [((-0.28, -0.28, 0.3), (0.28, 0.28, 0.6)), ((-0.2, -0.2, 0.6), (0.2, 0.2, 0.7)), ((-0.03, -0.3, 0.05), (0.03, -0.27, 0.32))],
                    STEEL, c.head)

def fence_head(c, f0, f1):
    """fencing bounce + lunges are added separately"""
    idle(c, f0, f1, amp=0.03)

def lunge(c, f, arm_up=1.5, dist=0.6):
    r = c.root
    a = r.rotation_euler.z
    dx, dy = math.sin(a) * dist, -math.cos(a) * dist
    p = (r.location.x, r.location.y)
    locs(r, [(f, (p[0], p[1], r.location.z)), (f + 4, (p[0] + dx, p[1] + dy, r.location.z)), (f + 12, (p[0], p[1], r.location.z))])
    arm_fwd(c.armR, [(f, 1.0), (f + 4, arm_up), (f + 12, 1.1)])

# ===================================================================== outfits + cast
OUTFITS.update({
    "ham":   dict(main=C(30, 30, 36), sleeve=C(30, 30, 36), pants=C(24, 24, 28), boots=C(20, 18, 18)),
    "klaud": dict(main=C(156, 26, 36), sleeve=C(156, 26, 36), pants=C(70, 22, 30), boots=C(36, 24, 18)),
    "gert":  dict(main=C(112, 52, 146), sleeve=C(112, 52, 146), pants=C(112, 52, 146), boots=C(70, 50, 30)),
    "ofel":  dict(main=C(228, 236, 248), sleeve=C(228, 236, 248), pants=C(228, 236, 248), boots=C(200, 200, 214)),
    "polo":  dict(main=C(40, 36, 46), sleeve=C(40, 36, 46), pants=C(32, 32, 36), boots=C(20, 20, 20)),
    "laer":  dict(main=C(40, 112, 92), sleeve=C(40, 112, 92), pants=C(50, 50, 62), boots=C(80, 56, 36)),
    "hora":  dict(main=C(132, 98, 62), sleeve=C(132, 98, 62), pants=C(72, 62, 52), boots=C(62, 44, 30)),
    "plate": dict(main=C(160, 166, 176), sleeve=C(160, 166, 176), pants=C(140, 146, 156), boots=C(110, 114, 122)),
    "guard": dict(main=C(170, 24, 34), sleeve=C(70, 74, 84), pants=C(60, 60, 70), boots=C(40, 30, 24)),
    "norw":  dict(main=C(180, 24, 36), sleeve=C(130, 134, 144), pants=C(80, 80, 90), boots=C(50, 50, 56)),
    "act1":  dict(main=C(230, 190, 40), sleeve=C(200, 40, 40), pants=C(200, 40, 40), boots=C(60, 40, 30)),
    "act2":  dict(main=C(60, 160, 80), sleeve=C(130, 50, 160), pants=C(130, 50, 160), boots=C(60, 40, 30)),
    "act3":  dict(main=C(60, 100, 200), sleeve=C(240, 240, 240), pants=C(240, 240, 240), boots=C(60, 40, 30)),
    "court1": dict(main=C(60, 80, 140), sleeve=C(60, 80, 140), pants=C(50, 50, 60), boots=C(40, 30, 24)),
    "court2": dict(main=C(140, 90, 40), sleeve=C(140, 90, 40), pants=C(60, 50, 40), boots=C(40, 30, 24)),
    "court3": dict(main=C(80, 120, 70), sleeve=C(80, 120, 70), pants=C(50, 60, 50), boots=C(40, 30, 24)),
    "lady1": dict(main=C(200, 110, 140), sleeve=C(200, 110, 140), pants=C(200, 110, 140), boots=C(70, 50, 30)),
    "lady2": dict(main=C(90, 140, 190), sleeve=C(90, 140, 190), pants=C(90, 140, 190), boots=C(70, 50, 30)),
})
_HAM_OUT = {"ham", "klaud", "gert", "ofel", "polo", "laer", "hora", "plate", "guard", "norw", "act1", "act2", "act3", "court1", "court2", "court3", "lady1", "lady2"}
_bf_prev = body_front
def body_front(name, outfit):
    if outfit not in _HAM_OUT:
        return _bf_prev(name, outfit)
    m = OUTFITS[outfit]["main"]; dk = tuple(v * 0.7 for v in m); g = [[m] * 8 for _ in range(12)]
    if outfit == "ham":
        g[0] = [C(240, 240, 236)] * 8
        for y in range(1, 12):
            g[y][3] = C(60, 60, 70); g[y][4] = C(60, 60, 70)
            if y % 2:
                g[y][3] = C(200, 200, 210)
        g[8] = [C(70, 50, 30)] * 8; g[8][3] = g[8][4] = GOLD_C if False else C(200, 160, 50)
    elif outfit == "klaud":
        for y in range(12):
            for x in (3, 4):
                g[y][x] = C(245, 245, 240) if (x + y) % 3 else C(20, 20, 20)
        g[7] = [C(210, 170, 50)] * 8
        g[0] = [C(245, 245, 240)] * 8
    elif outfit == "gert":
        g[0] = [SKIN] * 2 + [m] * 4 + [SKIN] * 2
        g[1][2] = g[1][5] = C(220, 180, 60); g[2][3] = g[2][4] = C(220, 180, 60); g[3][3] = C(200, 40, 60)
        for y in range(6, 12):
            for x in range(8):
                if (x + y) % 4 == 0:
                    g[y][x] = C(220, 180, 60)
    elif outfit == "ofel":
        g[0] = [SKIN] * 2 + [m] * 4 + [SKIN] * 2
        g[6] = [C(120, 170, 230)] * 8
        for (x, y) in ((2, 3), (5, 3), (3, 9), (6, 10)):
            g[y][x] = C(240, 140, 170)
    elif outfit == "polo":
        for y in range(1, 7):
            g[y][1 + (y - 1) // 2] = C(220, 180, 60); g[y][6 - (y - 1) // 2] = C(220, 180, 60)
        g[0] = [C(236, 236, 236)] * 8
    elif outfit == "laer":
        for i in range(8):
            g[1 + i][i] = C(90, 60, 36); g[1 + i][7 - i] = C(90, 60, 36)
        g[9] = [C(90, 60, 36)] * 8
    elif outfit == "hora":
        g[8] = [C(70, 46, 28)] * 8; g[8][4] = C(200, 160, 50)
        g[0] = [C(230, 220, 200)] * 8
    elif outfit in ("plate", "norw"):
        for y in range(12):
            for x in range(8):
                if x in (0, 7) or y in (0, 5, 11):
                    g[y][x] = dk
        if outfit == "norw":
            for y in range(12):
                for x in range(1, 7):
                    g[y][x] = C(180, 24, 36)
            for y in range(12):
                g[y][3] = g[y][4] = C(240, 240, 236)
            for x in range(1, 7):
                g[4][x] = g[5][x] = C(240, 240, 236)
            for y in range(12):
                g[y][3] = C(30, 50, 140) if y != 4 else g[y][3]
            for x in range(1, 7):
                g[4][x] = C(30, 50, 140)
    elif outfit == "guard":
        for y in range(12):
            g[y][0] = g[y][7] = C(120, 124, 134)
        for y in range(12):
            g[y][3] = g[y][4] = C(240, 240, 236)
        for x in range(1, 7):
            g[4][x] = C(240, 240, 236)
    elif outfit.startswith("act"):
        for y in range(12):
            for x in range(8):
                if (x // 2 + y // 2) % 2:
                    g[y][x] = OUTFITS[outfit]["sleeve"]
    else:
        g[0] = [C(240, 240, 236)] * 8
        g[8] = [dk] * 8
    return image(name + "_bodyF", g)

HAIR_D = C(36, 26, 20)
def hamlet(pos=(0, 0, 0), name="Hamlet", tag="Hamlet"):
    c = make_char(name, "ham", pos, 0, hair=HAIR_D, eye=C(60, 90, 140), tag=tag)
    ruff(c); rapier(c)
    hide(bpy.data.objects[name + "_rapier"], [(1, True)])
    return c

def claudius(pos=(0, 0, 0), name="Klaudiusz", tag="Klaudiusz"):
    c = make_char(name, "klaud", pos, 0, hair=C(40, 30, 26), eye=C(80, 60, 40), beard=C(40, 30, 26), tag=tag, tag_z=2.75)
    crown(c); cape(c, C(120, 16, 28))
    mesh_obj(name + "_ermine", [((-0.3, 0.12, 0.62), (0.3, 0.22, 0.78))], mat_tex("ermine", 8, 4, None, 0.0, lambda x, y: C(20, 20, 20) if (x + y) % 4 == 0 else C(245, 245, 240)), c.body)
    return c

def gertrude(pos=(0, 0, 0), name="Gertruda", tag="Gertruda"):
    c = make_char(name, "gert", pos, 0, hair=C(196, 150, 80), eye=C(70, 110, 160), long_hair=True, tag=tag, tag_z=2.75)
    long_skirt(c, C(112, 52, 146)); crown(c, small=True)
    return c

def ophelia(pos=(0, 0, 0), name="Ofelia", tag="Ofelia", wreath=True):
    c = make_char(name, "ofel", pos, 0, hair=C(226, 196, 120), eye=C(70, 130, 190), long_hair=True, tag=tag, hat="wreath" if wreath else None, tag_z=2.85)
    long_skirt(c, C(228, 236, 248))
    mesh_obj(name + "_hairback", [((-0.27, 0.2, -0.6), (0.27, 0.3, 0.5))], mat_flat(name + "_hb", C(226, 196, 120)), c.head)
    return c

def polonius(pos=(0, 0, 0), name="Poloniusz", tag="Poloniusz"):
    c = make_char(name, "polo", pos, 0, hair=C(200, 200, 200), eye=C(90, 90, 100), beard=C(200, 200, 200), bald=True, tag=tag)
    mesh_obj(name + "_cap", [((-0.27, -0.27, 0.46), (0.27, 0.27, 0.6))], mat_flat("polocap", C(30, 28, 34)), c.head)
    mesh_obj(name + "_robe", [((-0.3, -0.16, 0.05), (0.3, 0.16, 0.8))], mat_flat("polorobe", C(40, 36, 46)), c.root)
    return c

def laertes(pos=(0, 0, 0), name="Laertes", tag="Laertes"):
    c = make_char(name, "laer", pos, 0, hair=C(140, 96, 56), eye=C(70, 120, 80), tag=tag)
    return c

def horatio(pos=(0, 0, 0), name="Horacy", tag="Horacy"):
    c = make_char(name, "hora", pos, 0, hair=C(210, 170, 100), eye=C(80, 110, 150), tag=tag)
    return c

def old_king(pos=(0, 0, 0), name="StaryKrol", tag="Duch", ghost=True):
    c = make_char(name, "plate", pos, 0, hair=C(236, 236, 236), eye=C(120, 160, 220), beard=C(240, 240, 240), tag=tag, tag_z=2.8)
    crown(c); cape(c, C(40, 60, 130))
    if ghost:
        ghost_all(c, (0.6, 0.85, 1.0), 0.5)
    return c

def fortinbras(pos=(0, 0, 0), name="Fortynbras", tag="Fortynbras"):
    c = make_char(name, "norw", pos, 0, hair=C(210, 160, 90), eye=C(80, 130, 190), beard=C(200, 150, 80), tag=tag, tag_z=2.8)
    nordic_helmet(c); cape(c, C(30, 50, 140))
    return c

def soldier(i, kind="guard", pos=(0, 0, 0)):
    c = make_char(f"Straz{kind}{i}", kind, pos, 0, hair=C(80, 60, 40), eye=C(70, 90, 120), tag=None)
    nordic_helmet(c)
    mesh_obj(c.name + "_halb", [((-0.03, -0.03, -1.3), (0.03, 0.03, 1.4), 0), ((-0.02, -0.2, 1.1), (0.02, 0.05, 1.45), 1)], [WOOD, STEEL], c.armR, (0, -0.05, -0.62))
    return c

def courtier(i, pos=(0, 0, 0)):
    rnd = random.Random(i * 31)
    lady = rnd.random() < 0.45
    o = rnd.choice(["lady1", "lady2"]) if lady else rnd.choice(["court1", "court2", "court3"])
    c = make_char(f"Dworzanin{i}", o, pos, 0, hair=rnd.choice([C(80, 52, 30), C(40, 30, 24), C(200, 160, 90), C(150, 100, 50)]),
                  eye=C(70, 90, 120), long_hair=lady, beard=None if lady or rnd.random() < 0.5 else C(80, 60, 40), tag=None)
    if lady:
        long_skirt(c, OUTFITS[o]["main"])
    else:
        ruff(c)
    return c

def actor(i, pos=(0, 0, 0)):
    c = make_char(f"Aktor{i}", ["act1", "act2", "act3"][i % 3], pos, 0, hair=C(150, 100, 50), eye=C(70, 90, 120), hat="jester" if i == 0 else None,
                  tag="Aktor" if i < 1 else None)
    return c

def talk(c, f0, f1):
    nod_talk(c, f0, f1)

# ===================================================================== castle exterior
def castle(mode="day", far=True):
    """Kronborg-like square castle (outer +-30, courtyard +-18), ramparts ring (+-44..+-52, top z=7), sea north of y=58"""
    night = mode == "night"
    a = Acc()
    a.box(GRASS, (-700, -700, -0.6), (700, 57, -0.02), 4.0)
    mesh_obj("sea", [{"lo": (-6000, 56, -1.2), "hi": (6000, 6000, -0.75), "tile": 6.0}], SEA_N if night else SEA)
    mesh_obj("farland", [((-6000, -6000, -1.2), (6000, -700, -0.6))], mat_flat("farland", C(70, 100, 50) if not night else C(14, 20, 14)))
    rnd = random.Random(5)
    for x in np.arange(-120, 120, 3.0):
        h = rnd.uniform(0.4, 1.6)
        a.box(ROCKG, (x, 55.0 + rnd.uniform(-0.5, 0.5), -1.2), (x + rnd.uniform(2.5, 4.0), 58.5 + rnd.uniform(0, 2.5), h - 0.8))
    # ramparts: square ring with corner bastions
    for (x0, y0, x1, y1) in ((-52, 44, 52, 52), (-52, -52, 52, -44), (-52, -52, -44, 52), (44, -52, 52, 52)):
        a.box(STONE, (x0, y0, 0), (x1, y1, 6.6), 2.0)
        a.box(GRASS, (x0, y0, 6.6), (x1, y1, 7.0), 2.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * 52, sy * 52
            for i in range(5):
                r = 8 - i * 1.6
                a.box(STONE, (cx - r, cy - r, 0), (cx + r, cy + r, 6.6), 2.0)
            a.box(GRASS, (cx - 8, cy - 8, 6.6), (cx + 8, cy + 8, 7.0), 2.0)
    # parapet with merlons on the outer edges
    for x in np.arange(-51, 51, 2.0):
        a.box(STONE, (x, 51.2, 7.0), (x + 1.1, 52.0, 8.3), 2.0)
        a.box(STONE, (x, -52.0, 7.0), (x + 1.1, -51.2, 8.3), 2.0)
    a.box(STONE, (-52, 51.2, 7.0), (52, 52.0, 7.6), 2.0)
    for y in np.arange(-51, 51, 2.0):
        a.box(STONE, (-52, y, 7.0), (-51.2, y + 1.1, 8.3), 2.0)
        a.box(STONE, (51.2, y, 7.0), (52, y + 1.1, 8.3), 2.0)
    # cannons on the north rampart
    for x in (-36, -24, 24, 36):
        a.box(WOOD, (x - 0.7, 49.2, 7.0), (x + 0.7, 50.6, 7.6))
        a.box(mat_flat("cannon", C(30, 30, 32)), (x - 0.25, 49.0, 7.5), (x + 0.25, 52.6, 8.0))
        for wx in (x - 0.8, x + 0.7):
            a.box(WOOD, (wx, 49.3, 7.0), (wx + 0.12, 50.1, 7.8))
    # ramps from the courtyard level up onto the north rampart
    for i in range(14):
        a.box(STONE, (-3 + 0, 30 + i, 0), (3, 31 + i, (i + 1) * 0.5), 2.0)
    a.box(COBBLE, (-44, -44, -0.04), (44, 44, 0.03), 2.0)
    # main castle wings
    H = 15.0
    wings = [(-30, 18, 30, 30, "x"), (-30, -30, 30, -18, "x"), (-30, -18, -18, 18, "y"), (18, -18, 30, 18, "y")]
    for (x0, y0, x1, y1, ax) in wings:
        a.box(SANDW, (x0, y0, 0), (x1, y1, H), 2.0)
        a.box(TRIMS, (x0 - 0.2, y0 - 0.2, H - 0.6), (x1 + 0.2, y1 + 0.2, H), 2.0)
        a.box(TRIMS, (x0 - 0.15, y0 - 0.15, 5.0), (x1 + 0.15, y1 + 0.15, 5.3), 2.0)
        for i in range(6):
            ins = 0.4 - 0.0 + i * 1.05
            if ax == "x":
                a.box(COPPER, (x0 - 0.4, y0 - 0.4 + ins, H + i * 1.1), (x1 + 0.4, y1 + 0.4 - ins, H + (i + 1) * 1.1), 2.0)
            else:
                a.box(COPPER, (x0 - 0.4 + ins, y0 - 0.4, H + i * 1.1), (x1 + 0.4 - ins, y1 + 0.4, H + (i + 1) * 1.1), 2.0)
    # dormers on the copper roofs
    for x in np.arange(-24, 25, 8):
        for yb, yf in ((18.4, 17.6), (-18.4, -17.6), (29.6, 30.4), (-29.6, -30.4)):
            s = 1 if yf > yb else -1
            a.box(SANDW, (x - 0.9, min(yb, yb + s * 2.0), H), (x + 0.9, max(yb, yb + s * 2.0), H + 2.4))
            a.box(COPPER, (x - 1.1, min(yb, yb + s * 2.2), H + 2.4), (x + 1.1, max(yb, yb + s * 2.2), H + 3.0))
    # windows all round (outer + courtyard facades)
    lit = lambda: night and rnd.random() < 0.55
    def wrow(axis, fixed, a0, a1, out):
        for t in np.arange(a0 + 2.5, a1 - 1.5, 4.0):
            for z in (2.0, 6.6, 10.6):
                m = WIN_L if lit() else GLASS_N
                if axis == "x":
                    y = fixed + out * 0.06
                    a.box(TRIMS, (t - 0.85, min(fixed, y + out * 0.08), z - 0.2), (t + 0.85, max(fixed, y + out * 0.08), z + 2.6))
                    a.box(m, (t - 0.6, min(fixed, y + out * 0.12), z), (t + 0.6, max(fixed, y + out * 0.12), z + 2.3))
                else:
                    x = fixed + out * 0.06
                    a.box(TRIMS, (min(fixed, x + out * 0.08), t - 0.85, z - 0.2), (max(fixed, x + out * 0.08), t + 0.85, z + 2.6))
                    a.box(m, (min(fixed, x + out * 0.12), t - 0.6, z), (max(fixed, x + out * 0.12), t + 0.6, z + 2.3))
    wrow("x", 30, -24, 24, 1); wrow("x", -30, -24, 24, -1); wrow("y", -30, -24, 24, -1); wrow("y", 30, -24, 24, 1)
    wrow("x", 18, -18, 18, -1); wrow("x", -18, -18, 18, 1); wrow("y", -18, -18, 18, 1); wrow("y", 18, -18, 18, -1)
    # corner towers with stepped copper spires
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * 30, sy * 30
            tall = (sx, sy) == (-1, 1)
            th = 30.0 if tall else 22.0
            a.box(SANDW, (cx - 5.5, cy - 5.5, 0), (cx + 5.5, cy + 5.5, th), 2.0)
            a.box(TRIMS, (cx - 5.8, cy - 5.8, th - 0.6), (cx + 5.8, cy + 5.8, th), 2.0)
            for z in np.arange(3, th - 2, 4.5):
                for (wx, wy) in ((cx, cy - 5.6 * sy * -1), (cx, cy + 5.6 * sy)):
                    pass
            for z in np.arange(3.0, th - 3, 4.5):
                for d in (-1, 1):
                    m = WIN_L if lit() else GLASS_N
                    a.box(m, (cx - 0.6, cy + d * 5.62 - 0.05, z), (cx + 0.6, cy + d * 5.62 + 0.05, z + 2.2))
                    a.box(m, (cx + d * 5.62 - 0.05, cy - 0.6, z), (cx + d * 5.62 + 0.05, cy + 0.6, z + 2.2))
            z = th
            for r, hh, mat in ((5.0, 2.0, COPPER), (4.0, 2.2, COPPER), (2.4, 2.6, SANDW), (2.0, 1.6, COPPER), (1.4, 2.0, COPPER), (0.8, 2.6, COPPER), (0.4, 3.0, COPPER),
                               (0.12, 4.0 if tall else 2.5, GOLDF)):
                a.box(mat, (cx - r, cy - r, z), (cx + r, cy + r, z + hh), 2.0); z += hh
            a.box(GOLDF, (cx - 0.35, cy - 0.35, z), (cx + 0.35, cy + 0.35, z + 0.7))
    # gatehouse with arch
    a.box(SANDW, (-6, -33, 0), (6, -27, 19), 2.0)
    a.box(TRIMS, (-6.3, -33.3, 18.4), (6.3, -26.7, 19), 2.0)
    a.box(mat_flat("gatedark", C(20, 16, 14)), (-2.2, -33.06, 0), (2.2, -32.95, 6.0))
    a.box(TRIMS, (-2.7, -33.2, 6.0), (2.7, -33.0, 6.6))
    a.box(GOLDF, (-1.0, -33.2, 8.0), (1.0, -33.05, 10.0))
    for i in range(4):
        a.box(COPPER, (-6.4 + i * 1.3, -33.4 + i * 1.3, 19 + i * 1.4), (6.4 - i * 1.3, -26.6 - i * 1.3, 19 + (i + 1) * 1.4), 2.0)
    a.box(mat_flat("gatedark", C(20, 16, 14)), (-2.6, -52.1, 0), (2.6, -51.9, 5.0))
    # trees on the land outside
    for i in range(60):
        x, y = rnd.uniform(-200, 200), rnd.uniform(-220, -62)
        if abs(x) < 30 and y > -120:
            continue
        h = rnd.uniform(5, 9)
        a.box(BARK2, (x - 0.3, y - 0.3, 0), (x + 0.3, y + 0.3, h * 0.6))
        a.box(LEAF, (x - 2.4, y - 2.4, h * 0.5), (x + 2.4, y + 2.4, h), 1.0)
        a.box(LEAF, (x - 1.6, y - 1.6, h), (x + 1.6, y + 1.6, h + 1.2), 1.0)
    a.flush("cs_")
    flag_cloth("dkflag", 0, -30, 26.6, "dk", h=6.0, rz=0.0, w=3.6, fh=2.4)
    if far:
        # Swedish coast across the strait + haze
        mesh_obj("coast", [{"lo": (-6000, 2600, -1.0), "hi": (6000, 3200, 40), "tile": 30}], mat_flat("coastm", C(60, 80, 60) if not night else C(10, 14, 16)))
        haze(900, 2500, -6000, 6000, col=(0.7, 0.75, 0.85) if mode == "day" else ((0.9, 0.6, 0.45) if mode == "dusk" else (0.03, 0.04, 0.07)), n=4, a0=0.03, zmax=400, name="sea_haze")
    if night:
        for i, x in enumerate((-40, -16, 16, 40)):
            mesh_obj(f"rlamp{i}", [((x - 0.15, 51.3, 8.3), (x + 0.15, 51.6, 8.9))], WIN_L)
            point((x, 50.6, 9.0), 120, (1.0, 0.6, 0.3), 0.4)

def moon_disc(loc=(-120, 900, 160), r=40):
    rows = []
    for i in range(16):
        z0 = -r + i * 2 * r / 16; zm = z0 + r / 16
        hw = math.sqrt(max(0.0, r * r - zm * zm))
        rows.append(((-hw, -1, z0), (hw, 1, z0 + 2 * r / 16)))
    mesh_obj("moondisc", rows, mat_emit("moonm2", (0.95, 0.95, 1.0), 6.0), None, loc)

def sun_disc(loc, r=60, col=(1.0, 0.6, 0.3), strength=10.0):
    rows = []
    for i in range(20):
        z0 = -r + i * 2 * r / 20; zm = z0 + r / 20
        hw = math.sqrt(max(0.0, r * r - zm * zm))
        rows.append(((-hw, -1, z0), (hw, 1, z0 + 2 * r / 20)))
    mesh_obj("sundisc", rows, mat_emit("sundm", col, strength), None, loc)

# ===================================================================== throne hall (x +-12, y -20..20, h 11)
def hall(mode="day", tables=True, stage=False, bier=False, wedding=False):
    a = Acc()
    a.box(CHECK, (-12, -20, -0.1), (12, 20, 0.0), 4.0)
    a.box(CARPET, (-1.5, -20, 0.0), (1.5, 14.5, 0.02), 3.0)
    # walls + ceiling + beams
    a.box(STONE_I, (-13, -21, 0), (-12, 21, 11), 2.0); a.box(STONE_I, (12, -21, 0), (13, 21, 11), 2.0)
    a.box(STONE_I, (-13, 20, 0), (13, 21, 11), 2.0); a.box(STONE_I, (-13, -21, 0), (13, -20, 11), 2.0)
    a.box(PLANK, (-13, -21, 11), (13, 21, 11.4), 2.0)
    for y in np.arange(-18, 20, 4.0):
        a.box(BEAM, (-12, y - 0.3, 10.4), (12, y + 0.3, 11))
    # dais, thrones
    for i in range(3):
        a.box(STONE_I, (-6, 14.5 + i * 0.4, 0), (6, 20, 0.2 * (i + 1)), 2.0)
    a.box(VELVET, (-5.5, 15.8, 0.6), (5.5, 20, 0.62))
    for sx, big in ((-1.4, True), (1.4, False)):
        h = 3.2 if big else 2.7
        a.box(GOLDF, (sx - 0.75, 17.0, 0.6), (sx + 0.75, 17.9, 1.3))
        a.box(VELVET, (sx - 0.6, 16.95, 1.3), (sx + 0.6, 17.85, 1.36))
        a.box(GOLDF, (sx - 0.75, 17.7, 1.3), (sx + 0.75, 18.0, 0.6 + h))
        a.box(VELVET, (sx - 0.55, 17.65, 1.4), (sx + 0.55, 17.7, 0.6 + h - 0.25))
        a.box(GOLDF, (sx - 0.8, 17.0, 1.3), (sx - 0.65, 17.9, 1.8)); a.box(GOLDF, (sx + 0.65, 17.0, 1.3), (sx + 0.8, 17.9, 1.8))
        a.box(GOLDF, (sx - 0.2, 17.75, 0.6 + h), (sx + 0.2, 17.95, 0.6 + h + 0.35))
    # columns
    for sx in (-8.5, 8.5):
        for y in np.arange(-16, 14, 6.0):
            a.box(STONE_I, (sx - 0.6, y - 0.6, 0), (sx + 0.6, y + 0.6, 10.4), 1.0)
            a.box(TRIMS, (sx - 0.8, y - 0.8, 0), (sx + 0.8, y + 0.8, 0.4))
            a.box(TRIMS, (sx - 0.8, y - 0.8, 10.0), (sx + 0.8, y + 0.8, 10.4))
    # stained windows + Dannebrog banners + sconces
    for sx in (-1, 1):
        x = sx * 12
        for y in np.arange(-15, 13, 6.0):
            a.box(STAINED, (min(x, x - sx * 0.08), y - 1.0, 4.0), (max(x, x - sx * 0.08), y + 1.0, 9.0), 2.0)
            a.box(TRIMS, (min(x, x - sx * 0.12), y - 1.2, 3.8), (max(x, x - sx * 0.12), y + 1.2, 4.0))
        for y in np.arange(-12, 13, 6.0):
            a.box(mat_tex("dkban", 8, 16, None, 0.0, lambda u, v: C(240, 240, 236) if u in (3, 4) or v in (6, 7) else C(196, 20, 36)),
                  (min(x, x - sx * 0.1), y - 0.8, 3.0), (max(x, x - sx * 0.1), y + 0.8, 8.0), 5.0)
            a.box(GOLDF, (min(x, x - sx * 0.3), y - 0.12, 2.6), (max(x, x - sx * 0.3), y + 0.12, 2.9))
            a.box(FIRE_Y, (min(x, x - sx * 0.3) + (0.05 if sx > 0 else 0.1), y - 0.1, 2.9), (max(x, x - sx * 0.3) - (0.1 if sx > 0 else 0.05), y + 0.1, 3.15))
            point((x - sx * 0.8, y, 3.2), 140, (1.0, 0.6, 0.3), 0.3)
    a.box(mat_tex("dkbig", 16, 16, None, 0.0, lambda u, v: C(240, 240, 236) if u in (6, 7) or v in (7, 8) else C(196, 20, 36)),
          (-4, 19.9, 3.5), (4, 20.0, 10.0), 8.0)
    a.box(GOLDF, (-4.2, 19.85, 10.0), (4.2, 20.0, 10.3))
    if tables:
        for sx in (-1, 1):
            x = sx * 5.2
            a.box(WOOD, (x - 0.8, -14, 0.9), (x + 0.8, 8, 1.0))
            a.box(WHITECL, (x - 0.85, -14.05, 1.0), (x + 0.85, 8.05, 1.02))
            for y in np.arange(-13, 8, 4.0):
                a.box(WOOD, (x - 0.7, y, 0), (x - 0.55, y + 0.15, 0.9)); a.box(WOOD, (x + 0.55, y, 0), (x + 0.7, y + 0.15, 0.9))
            for bx in (x - 1.5, x + 1.5):
                a.box(WOOD, (bx - 0.3, -14, 0.45), (bx + 0.3, 8, 0.55))
            for y in np.arange(-13, 8, 1.6):
                a.box(GOLDF, (x - 0.1 + 0.4 * sx * 0, y - 0.08, 1.02), (x + 0.1, y + 0.08, 1.2))
                a.box(mat_flat("food", C(200, 140, 60)), (x - 0.3, y + 0.4, 1.02), (x + 0.0, y + 0.7, 1.12))
            for y in np.arange(-12, 8, 5.0):
                a.box(mat_flat("roast", C(150, 80, 40)), (x - 0.3, y, 1.02), (x + 0.3, y + 0.8, 1.3))
                a.box(CANDLE, (x - 0.05, y + 2.0, 1.02), (x + 0.05, y + 2.1, 1.4))
    if stage:
        a.box(PLANK, (-4, 3, 0), (4, 7, 0.8), 1.0)
        for sx in (-4.2, 3.8):
            a.box(VELVET, (sx, 6.6, 0.8), (sx + 0.4, 7.0, 4.6))
        a.box(VELVET, (-4.2, 6.6, 4.2), (4.2, 7.0, 4.8))
        a.box(GOLDF, (-4.2, 6.55, 4.6), (4.2, 6.6, 4.8))
        a.box(WOOD, (-1.0, 4.6, 0.8), (1.0, 5.4, 1.3))
        for x in (-3.5, -2, 2, 3.5):
            a.box(CANDLE, (x - 0.06, 3.1, 0.8), (x + 0.06, 3.22, 1.05))
            point((x, 2.7, 1.3), 40, (1, 0.7, 0.4), 0.2)
    if bier:
        a.box(STONE_I, (-1.6, 9.0, 0), (1.6, 11.6, 0.9), 1.0)
        a.box(VELVET, (-1.7, 8.9, 0.9), (1.7, 11.7, 1.0))
        for (x, y) in ((-2.2, 8.6), (2.2, 8.6), (-2.2, 12.0), (2.2, 12.0)):
            a.box(GOLDF, (x - 0.12, y - 0.12, 0), (x + 0.12, y + 0.12, 1.6))
            a.box(CANDLE, (x - 0.08, y - 0.08, 1.6), (x + 0.08, y + 0.08, 1.9))
            a.box(FIRE_Y, (x - 0.04, y - 0.04, 1.9), (x + 0.04, y + 0.04, 2.05))
            point((x, y, 2.3), 60, (1.0, 0.65, 0.35), 0.2)
    a.flush("hall_")
    for y in (-10, 0, 10):
        chandelier(0, y, 7.6)
    point((0, -4, 9.5), 900, (1.0, 0.82, 0.62), 6.0)
    point((0, 12, 9.5), 600, (1.0, 0.82, 0.62), 6.0)
    if wedding:
        for i in range(5):
            a2 = (-11.5, -14 + i * 7, 9.0); b2 = (11.5, -11 + i * 7, 9.0)
            garland(f"wg{i}", a2, b2, sag=1.4, n=24, mat=[REDCLOTH, WHITECL, GOLDF][i % 3], size=0.12)

def seat_throne(c, sx):
    c.root.location = (sx, 17.35, 0.6 + 0.1)
    c.root.rotation_euler.z = 0.0; c.facing = 0.0
    seated(c)
    c.root.location.z = 0.62

# ===================================================================== queen's chamber (x +-7, y -6..6, h 5)
def chamber(arras=True):
    a = Acc()
    a.box(PLANK, (-7, -6, -0.1), (7, 6, 0.0), 2.0)
    a.box(mat_tex("rug", 16, 8, None, 0.03, lambda x, y: C(200, 160, 60) if x in (0, 15) or y in (0, 7) else (C(40, 60, 120) if (x + y) % 3 == 0 else C(150, 30, 40))),
          (-3, -2.5, 0.0), (3, 2.0, 0.02), 6.0)
    for (lo, hi) in (((-8, -7, 0), (-7, 7, 5.5)), ((7, -7, 0), (8, 7, 5.5)), ((-8, 6, 0), (8, 7, 5.5)), ((-8, -7, 0), (8, -6, 5.5)), ((-8, -7, 5.5), (8, 7, 5.9))):
        a.box(STONE_I, lo, hi, 2.0)
    # door in the south wall
    a.box(mat_flat("doorc", C(90, 58, 34)), (-4.6, -6.05, 0), (-3.0, -5.95, 2.8))
    # bed with canopy (east)
    a.box(WOOD, (3.4, 0.5, 0), (6.6, 5.6, 0.6)); a.box(WHITECL, (3.5, 0.6, 0.6), (6.5, 5.5, 0.8)); a.box(VELVET, (3.5, 0.6, 0.8), (6.5, 3.6, 0.9))
    a.box(WHITECL, (3.7, 4.6, 0.8), (6.3, 5.4, 1.05))
    for (x, y) in ((3.4, 0.5), (6.5, 0.5), (3.4, 5.5), (6.5, 5.5)):
        a.box(WOOD, (x, y, 0), (x + 0.12, y + 0.12, 3.6))
    a.box(VELVET, (3.3, 0.4, 3.6), (6.7, 5.7, 3.8))
    a.box(VELVET, (3.3, 5.6, 0.8), (6.7, 5.7, 3.6))
    # fireplace (north wall, west half)
    a.box(STONE, (-3.5, 5.2, 0), (-0.5, 6, 2.6)); a.box(mat_flat("fpdark", C(16, 12, 10)), (-2.8, 5.15, 0), (-1.2, 5.6, 1.5))
    a.box(FIRE_O, (-2.5, 5.3, 0.05), (-1.5, 5.6, 0.5)); a.box(FIRE_Y, (-2.3, 5.3, 0.3), (-1.7, 5.55, 0.8))
    a.box(STONE, (-3.8, 5.0, 2.6), (-0.2, 6, 2.9))
    point((-2.0, 4.2, 1.0), 260, (1.0, 0.55, 0.25), 0.6)
    # window with moonlight (south wall east)
    a.box(STAINED, (2.0, -6.06, 2.0), (4.0, -5.95, 4.4))
    # chair + candles + mirror
    a.box(WOOD, (-0.6, -0.4, 0), (0.6, 0.6, 0.5)); a.box(WOOD, (-0.6, 0.5, 0.5), (0.6, 0.65, 1.5))
    a.box(WOOD, (1.6, -1.5, 0.0), (2.6, -0.5, 0.8))
    for x in (1.8, 2.3):
        a.box(CANDLE, (x - 0.05, -1.05, 0.8), (x + 0.05, -0.95, 1.1)); a.box(FIRE_Y, (x - 0.03, -1.03, 1.1), (x + 0.03, -0.97, 1.2))
    point((2.0, -1.0, 1.6), 90, (1.0, 0.7, 0.4), 0.3)
    point((0, -1, 4.6), 220, (1.0, 0.8, 0.6), 2.5)
    a.flush("ch_")
    if arras:
        arr = root_at("arras", (-5.6, 0.0, 0.0))
        mesh_obj("arras_cl", [{"lo": (-0.06, -3.2, 0.05), "hi": (0.06, 3.2, 4.8), "tile": 3.2}], TAPESTRY, arr)
        mesh_obj("arras_rod", [((-0.1, -3.4, 4.8), (0.1, 3.4, 4.95))], GOLDF, arr)
        return arr

# ===================================================================== river with willow
def river_scene():
    a = Acc()
    a.box(GRASS, (-200, -200, -0.6), (200, 1.3, -0.02), 3.0)
    a.box(GRASS, (-200, 12.7, -0.6), (200, 200, -0.02), 3.0)
    a.box(WATER_R, (-200, 2, -0.5), (200, 12, -0.25), 4.0)
    a.box(mat_tex("mud", 8, 8, C(110, 86, 60), 0.1), (-200, 1.3, -0.55), (200, 2.0, -0.05), 2.0)
    a.box(mat_tex("mud", 8, 8, C(110, 86, 60), 0.1), (-200, 12, -0.55), (200, 12.7, -0.05), 2.0)
    rnd = random.Random(9)
    # weeping willow at (-3, 1)
    wx, wy = -3.0, 0.6
    a.box(BARK2, (wx - 0.5, wy - 0.5, 0), (wx + 0.5, wy + 0.5, 5.0))
    a.box(BARK2, (wx - 0.2, wy, 3.0), (wx + 0.2, wy + 3.2, 3.4))
    a.box(LEAF, (wx - 3.2, wy - 3.2, 5.0), (wx + 3.2, wy + 3.2, 6.6), 1.0)
    for i in range(26):
        ang = i / 26 * 2 * math.pi
        x, y = wx + 3.0 * math.cos(ang), wy + 3.0 * math.sin(ang)
        a.box(LEAF, (x - 0.25, y - 0.25, rnd.uniform(1.4, 2.8)), (x + 0.25, y + 0.25, 5.2), 1.0)
    for i in range(80):
        x, y = rnd.uniform(-40, 40), rnd.choice([rnd.uniform(-30, 0.5), rnd.uniform(13, 40)])
        a.box(mat_flat("reed", C(90, 130, 60)), (x - 0.04, y - 0.04, 0), (x + 0.04, y + 0.04, rnd.uniform(0.6, 1.4)))
    fl = [mat_flat(f"rfl{i}", c) for i, c in enumerate([C(240, 240, 240), C(240, 200, 60), C(220, 80, 120), C(150, 110, 220)])]
    for i in range(120):
        x, y = rnd.uniform(-25, 25), rnd.uniform(-20, 1.0)
        a.box(fl[i % 4], (x - 0.08, y - 0.08, 0), (x + 0.08, y + 0.08, 0.2))
    for i in range(40):
        x, y = rnd.uniform(-30, 40), rnd.uniform(-60, -20)
        h = rnd.uniform(5, 9)
        a.box(BARK2, (x - 0.3, y - 0.3, 0), (x + 0.3, y + 0.3, h * 0.6))
        a.box(LEAF, (x - 2.2, y - 2.2, h * 0.5), (x + 2.2, y + 2.2, h), 1.0)
    for i in range(40):
        x, y = rnd.uniform(-60, 60), rnd.uniform(20, 70)
        h = rnd.uniform(5, 9)
        a.box(BARK2, (x - 0.3, y - 0.3, 0), (x + 0.3, y + 0.3, h * 0.6))
        a.box(LEAF, (x - 2.2, y - 2.2, h * 0.5), (x + 2.2, y + 2.2, h), 1.0)
    a.flush("rv_")
    return fl

# ===================================================================== carrack (front = local -Y)
def carrack(name, loc, rz=0.0, sails=True):
    r = root_at(name, loc, rz)
    b = []
    for i in range(6):
        w = 2.2 - abs(i - 2.5) * 0.25
        y0 = -7 + i * 2.3
        b.append(((-w, y0, 0.0), (w, y0 + 2.3, 2.2)))
    b += [((-2.0, 4.0, 2.2), (2.0, 7.0, 4.0)), ((-1.6, -7.6, 1.6), (1.6, -5.4, 3.0)), ((-0.15, -9.5, 2.0), (0.15, -7.4, 2.3))]
    mesh_obj(name + "_hull", b, HULL, r)
    mesh_obj(name + "_deck", [{"lo": (-1.9, -6.0, 2.2), "hi": (1.9, 4.0, 2.25), "tile": 1.0}], PLANK, r)
    mesh_obj(name + "_rail", [((-2.1, -6.0, 2.2), (-1.95, 4.0, 2.8)), ((1.95, -6.0, 2.2), (2.1, 4.0, 2.8))], WOOD, r)
    mesh_obj(name + "_masts", [((-0.15, -2.15, 2.2), (0.15, -1.85, 13.0)), ((-0.12, 2.35, 4.0), (0.12, 2.65, 10.0))], WOOD, r)
    if sails:
        mesh_obj(name + "_sails", [{"lo": (-2.8, -2.3, 5.0), "hi": (2.8, -2.2, 9.0), "tile": 5.6}, {"lo": (-2.0, -2.3, 9.6), "hi": (2.0, -2.2, 12.2), "tile": 4.0},
                                   {"lo": (-1.6, 2.2, 5.2), "hi": (1.6, 2.3, 9.0), "tile": 3.2}], SAIL, r)
    mesh_obj(name + "_lant", [((-0.15, 7.0, 4.0), (0.15, 7.3, 4.5))], WIN_L, r)
    fl = flag_cloth(name + "_fl", 0, 0, 0, "dk", h=1.6, w=1.4, fh=0.9)
    for o in bpy.data.objects:
        if o.name.startswith(name + "_fl") and o.parent is None:
            o.parent = r
            o.location.y += -2.0; o.location.z += 13.0
    return r

# ===================================================================== shots
def shot1():   # title: Elsinore at dusk over the sea
    dusk_light(-150, 7)
    castle("dusk")
    sun_disc((-1800, 2600, 160), 90)
    carrack("ship1", (90, 140, -0.9), 0.4)
    cam([(1, (80.0, -150.0, 70.0), (-10.0, 10.0, 14.0)), (N, (64.0, -132.0, 62.0), (-10.0, 10.0, 14.0))], lens=26)

def shot2():   # Denmark, Elsinore castle
    dusk_light(-150, 7)
    castle("dusk")
    sun_disc((-1800, 2600, 160), 90)
    g = [soldier(i, "guard", (-3.5 + i * 7.0, -55.0, 0.0)) for i in range(2)]
    for s in g:
        place(s, (s.root.location.x, s.root.location.y), (s.root.location.x, -80))
    T("dania", "DANIA", (0, -52.2, 13.5), 3.0, GOLDT, 8, None, (0, -92))
    cam([(1, (0.0, -84.0, 3.0), (0.0, -30.0, 16.0)), (N, (0.0, -76.0, 5.0), (0.0, -30.0, 17.0))], lens=24)

def shot3():   # the king suddenly dies
    indoor_light()
    hall("day", tables=False, bier=True)
    k = old_king((0, 10.3, 1.0), name="KrolMartwy", tag=None, ghost=False)
    k.root.rotation_euler.x = -math.pi / 2; k.root.location = (0, 9.4, 1.13)
    mesh_obj("pillowc", [((-0.6, 11.0, 1.0), (0.6, 11.6, 1.25))], WHITECL)
    hm = hamlet((-1.3, 7.4, 0.0)); place(hm, (-1.3, 7.4), (0, 10.3)); kneel(hm, 1); bow_head(hm, 1) if False else kx(hm.head, 1, 0.4)
    gt = gertrude((1.4, 7.2, 0.0)); place(gt, (1.4, 7.2), (0, 10.3)); kx(gt.head, 1, 0.3); idle(gt, 1, N)
    tears(gt, 4, N)
    mourn = [courtier(i, (x, y, 0)) for i, (x, y) in enumerate(((-4, 6), (4, 6), (-3, 4.5), (3, 4.5)))]
    for c in mourn:
        place(c, (c.root.location.x, c.root.location.y), (0, 10.3)); kx(c.head, 1, 0.3)
    soul_rise(lambda: old_king((0, 0, 0), name="KrolDusza", tag=None, ghost=False), (0, 10.3, 1.0), 14, rise=5.0, dur=40)
    cam([(1, (0.0, 1.0, 3.6), (0.0, 10.0, 1.4)), (N, (0.0, 2.2, 3.4), (0.0, 10.0, 1.6))], lens=24)

def shot4():   # Claudius becomes king and quickly marries the widow Gertrude
    indoor_light()
    hall("day", tables=True, wedding=True)
    cl = claudius((-0.9, 16.0, 0.62)); gt = gertrude((0.9, 16.0, 0.62))
    place(cl, (-0.9, 16.0), (0, 0)); place(gt, (0.9, 16.0), (0, 0))
    cr = bpy.data.objects["Klaudiusz_crown"]
    cr.scale = (0, 0, 0); cr.keyframe_insert("scale", frame=1); pop(cr, 14, 5)
    hold = mesh_obj("crown_fly", [((-0.27, -0.27, 0), (0.27, 0.27, 0.1))] + [((x - 0.05, y - 0.05, 0.1), (x + 0.05, y + 0.05, 0.3)) for x in (-0.22, 0, 0.22) for y in (-0.22, 0.22)],
                    GOLD, None, (-0.9, 16.0, 4.8))
    locs(hold, [(1, (-0.9, 16.0, 4.8)), (13, (-0.9, 16.0, 3.2))]); hide(hold, [(1, False), (14, True)])
    sparkles("crsp", (-0.9, 15.0, 2.0), 14, n=20, col=C(255, 220, 120))
    T("krol4", "NOWY KRÓL", (0, 15.0, 4.4), 0.55, GOLDT, 16, int(N * 0.5), (0, 6.0))
    fw = int(N * 0.5)
    face(cl, fw, (0.9, 16.0), turn=5); face(gt, fw, (-0.9, 16.0), turn=5)
    hearts_rise("hr4", (0, 15.0, 2.4), fw + 6, n=8)
    T("slub4", "ŚLUB!", (0, 15.0, 4.4), 0.7, (1.0, 0.5, 0.7), fw + 4, None, (0, 6.0))
    wide_sparkles("conf4", (-4, 4, 10, 15, 0.5, 6), fw + 2, n=60, col=C(255, 230, 160))
    guests = []
    for i, (x, y) in enumerate(((-3.2, 11.5), (3.2, 11.5), (-4.4, 9.8), (4.4, 9.8), (-2.2, 9.0), (2.2, 9.0))):
        c = courtier(i, (x, y, 0)); place(c, (x, y), (0, 15)); guests.append(c)
        arm_fwd(c.armL, [(fw, 0.0), (fw + 6, 2.8), (fw + 14, 2.4)]); arm_fwd(c.armR, [(fw, 0.0), (fw + 6, 2.8), (fw + 14, 2.4)])
    cuts([(0, (0.0, 7.6, 2.6), (0.0, 15.0, 2.3), (0.0, 8.4, 2.6), (0.0, 15.0, 2.4)),
          (0.5, (2.6, 9.0, 2.2), (0.0, 15.0, 2.0), (1.8, 10.2, 2.2), (0.0, 15.0, 2.1))])

def shot5():   # young prince Hamlet is devastated and disgusted by the haste
    k1 = PF(1)
    indoor_light()
    hall("day", tables=True, wedding=True)
    cl = claudius((-0.6, 16.0, 0.62)); gt = gertrude((0.6, 16.0, 0.62))
    place(cl, (-0.6, 16.0), (0.6, 16.0)); place(gt, (0.6, 16.0), (-0.6, 16.0))
    hearts_rise("hr5", (0, 15.0, 2.4), 1, n=10)
    for i, (x, y) in enumerate(((-3.2, 11.5), (3.2, 11.5), (-4.4, 9.8), (2.2, 9.0))):
        c = courtier(i, (x, y, 0)); place(c, (x, y), (0, 15)); laugh(c, 1, N)
    hm = hamlet((3.0, 3.0, 0.0)); place(hm, (3.0, 3.0), (0, 15.0)); idle(hm, 1, N)
    cross_arms(hm, 1)
    cloud_over(hm, 8, N)
    T("szybko", "TAK SZYBKO?!", (3.0, 3.0, 3.3), 0.36, BLUET, 12, k1 - 2, (1.2, -3.4))
    face(hm, k1, (4.0, -3.0), turn=4)
    tears(hm, k1 + 4, N)
    kx(hm.head, k1 + 6, 0.3)
    cuts([(0, (1.2, -3.4, 2.4), (1.6, 10.0, 1.9), (1.3, -2.6, 2.3), (1.6, 10.0, 1.9)),
          (1, (1.8, 0.4, 1.8), (3.0, 3.0, 1.75), (1.9, 0.7, 1.8), (3.0, 3.0, 1.75))])

def rampart_night(ghost_x=2.0):
    night_light()
    castle("night")
    ground_fog(0, 48, 30, z=7.3, a=0.05, col=(0.5, 0.6, 0.75))

def shot6():   # at night the father's ghost appears on the walls
    rampart_night()
    hm = hamlet((-1.6, 46.4, 7.0)); hr = horatio((-3.0, 46.0, 7.0))
    for c in (hm, hr):
        c.root.location.z = 7.0
    move(hm, [(1, (-1.6, 45.0)), (26, (-1.6, 46.6))], period=14); move(hr, [(1, (-3.0, 44.6)), (26, (-3.0, 46.2))], period=14)
    t1, L1 = torch_obj(hr, "R"); flicker(L1, 1, N, 90); arm_fwd(hr.armR, [(1, 1.0)])
    gh = old_king((3.0, 49.4, 7.0)); gh.root.location.z = 7.0; place(gh, (3.0, 49.4), (-2.0, 46.4))
    locs(gh.root, [(1, (3.0, 49.4, 2.0)), (30, (3.0, 49.4, 2.0)), (44, (3.0, 49.4, 7.2))])
    gL = point((3.0, 48.4, 9.0), 0, (0.6, 0.8, 1.0), 1.0); energy_keys(gL, [(1, 0), (30, 0), (44, 400)])
    wide_sparkles("sp6", (1.5, 4.5, 48.5, 50.5, 7.2, 10.5), 32, n=30, col=C(200, 225, 255))
    face(hm, 44, (3.0, 49.4), turn=4); face(hr, 46, (3.0, 49.4), turn=4)
    exclaim(hm, 46, "!", (1.0, 0.9, 0.3), 3.2); exclaim(hr, 49, "!", (1.0, 0.9, 0.3), 3.2)
    T("duch6", "DUCH!", (3.0, 49.4, 10.6), 0.6, BLUET, 50, None, (-2.0, 41.0))
    cam([(1, (-3.2, 41.2, 9.4), (0.6, 48.4, 8.4)), (N, (-2.2, 41.8, 9.0), (0.6, 48.4, 8.6))], lens=24)

def garden_holo(name, loc, rz, f_in, k1, s=0.9):
    """sepia memory: the old king asleep on a garden bench, Claudius pours poison into his ear"""
    r = memory_frame(name, loc, rz, f_in, s)
    mesh_obj(name + "_bench", [((-1.0, -0.4, 0.0), (0.6, 0.0, 0.45))], mat_emit(name + "_bm", (0.7, 0.5, 0.3), 1.0), r)
    mesh_obj(name + "_tree", [((0.9, 0.0, 0.0), (1.1, 0.1, 1.6)), ((0.5, 0.0, 1.5), (1.5, 0.1, 2.5))], mat_emit(name + "_tm", (0.6, 0.55, 0.3), 1.0), r)
    kg = old_king((0, 0, 0), name=name + "_kg", tag=None, ghost=False)
    kg.root.parent = r; kg.root.location = (-0.2, -0.2, 0.62); kg.root.rotation_euler = (0, math.pi / 2, 0); kg.root.scale = (0.5, 0.5, 0.5)
    ghost_all(kg, (1.0, 0.78, 0.5), 0.85)
    cl = claudius((0, 0, 0), name=name + "_cl", tag=None)
    cl.root.parent = r; cl.root.location = (0.95, -0.25, 0.0); cl.root.scale = (0.5, 0.5, 0.5); cl.root.rotation_euler.z = 1.2
    ghost_all(cl, (1.0, 0.78, 0.5), 0.85)
    v = vial(cl, "R")
    arm_fwd(cl.armR, [(f_in, 0.3), (k1 - 6, 1.4)])
    zz = text3d(name + "_zz", "Zzz", (-0.6, -0.3, 1.2), 0.18, mat_emit(name + "_zm", (1.0, 0.9, 0.7), 2.0), parent=r)
    return r, v

def shot7():   # he says Claudius murdered him, pouring poison into his ear while he slept
    k1 = PF(1)
    rampart_night()
    hm = hamlet((-1.2, 46.8, 7.0)); hm.root.location.z = 7.0; place(hm, (-1.2, 46.8), (2.4, 49.0))
    gh = old_king((2.4, 49.0, 7.2)); gh.root.location.z = 7.2; place(gh, (2.4, 49.0), (-1.2, 46.8)); talk(gh, 1, N)
    point((2.4, 48.0, 9.2), 400, (0.6, 0.8, 1.0), 1.0)
    point_at(gh, 8, (-3.0, 47.0))
    camxy = (-0.6, 41.4)
    r, v = garden_holo("mem7", (-3.4, 47.6, 7.6), face_rz((-3.4, 47.6), camxy), 6, k1)
    green_drops("gd7", (0.42, -0.32, 0.78), k1, N, 3, parent=r, fall=0.25)
    T("trucizna7", "TRUCIZNA!", (-3.4, 47.4, 10.6), 0.5, GREENT, k1 + 4, None, camxy)
    cuts([(0, (camxy[0], camxy[1], 9.2), (-0.6, 48.0, 8.7), (camxy[0] + 0.6, camxy[1] + 0.8, 9.0), (-0.6, 48.0, 8.8)),
          (1, (-2.8, 42.6, 9.0), (-3.3, 47.6, 9.0), (-2.8, 43.0, 9.0), (-3.3, 47.6, 9.0))])

def shot8():   # he demands revenge
    rampart_night()
    gh = old_king((2.4, 49.0, 7.2)); gh.root.location.z = 7.2; place(gh, (2.4, 49.0), (0.6, 44.0))
    red_eyes(gh, 4)
    point_at(gh, 2, (0.6, 44.0))
    point((2.4, 47.4, 9.0), 500, (1.0, 0.3, 0.3), 1.0)
    T("zemsta8", "ZEMSTA!", (2.4, 48.6, 10.7), 0.75, REDT, 6, None, (1.2, 44.4))
    cam([(1, (1.2, 44.4, 8.7), (2.4, 49.0, 9.0)), (N, (1.5, 45.4, 8.8), (2.4, 49.0, 9.1))], lens=24)
    shake(6, 20, 0.05)

def shot9():   # Hamlet swears to do it, but decides to feign madness
    k1 = PF(1)
    rampart_night()
    hm = hamlet((0.0, 47.2, 7.0)); hm.root.location.z = 7.0; place(hm, (0.0, 47.2), (0.0, 42.0))
    hr = horatio((-2.2, 46.2, 7.0)); hr.root.location.z = 7.0; place(hr, (-2.2, 46.2), (0.0, 47.2))
    rs = bpy.data.objects["Hamlet_rapier"]; hide(rs, [(1, False)])
    arm_fwd(hm.armR, [(4, 0.0), (14, 3.0)])
    kneel(hm, 4)
    sparkles("sw9", (0.4, 46.6, 9.4), 16, n=20, col=C(255, 230, 160))
    T("przys9", "PRZYSIĘGAM!", (0.0, 47.2, 11.0), 0.5, GOLDT, 18, k1 - 2, (0.0, 41.6))
    # madness: up again, jester hat, dizzy stars, silly dance
    klz(hm.root, k1 - 2, hm.root.location.z - 0.5); kx(hm.legL, k1 - 2, 1.5); kx(hm.legR, k1 - 2, 1.5)
    klz(hm.root, k1 + 2, 7.0); kx(hm.legL, k1 + 2, 0.0); kx(hm.legR, k1 + 2, 0.0)
    hide(rs, [(k1, True)])
    jester_hat(hm, k1 + 2)
    dz = dizzy((0.0, 47.2, 9.6), k1 + 4, N, name="dz9")
    for f in range(k1 + 4, N, 8):
        kz(hm.head, f, 0.4 if (f // 8) % 2 else -0.4); kx(hm.head, f, -0.2)
        arm_fwd(hm.armL, [(f, 2.8 if (f // 8) % 2 else 0.8)]); arm_fwd(hm.armR, [(f, 0.8 if (f // 8) % 2 else 2.8)])
    exclaim(hr, k1 + 10, "?", (1.0, 0.9, 0.3), 3.2)
    T("szal9", "UDAWANE SZALEŃSTWO", (0.0, 47.2, 10.8), 0.28, (1.0, 0.5, 0.9), k1 + 6, None, (0.0, 41.6))
    cuts([(0, (0.0, 41.6, 8.4), (0.0, 47.2, 8.8), (0.0, 42.6, 8.3), (0.0, 47.2, 8.9)),
          (1, (0.6, 41.8, 8.8), (-0.4, 47.0, 9.0), (0.4, 42.4, 8.7), (-0.4, 47.0, 9.0))])

def shot10():  # the court thinks Hamlet went mad from love for Ophelia, daughter of Polonius, the king's adviser
    k1, k2, k3 = PF(1), PF(2), PF(3)
    indoor_light()
    hall("day", tables=True)
    cl, gt = claudius(), gertrude()
    seat_throne(cl, -1.4); seat_throne(gt, 1.4)
    po = polonius((3.0, 13.2, 0.0)); place(po, (3.0, 13.2), (-1.4, 17.3)); talk(po, 1, N)
    of = ophelia((-2.6, 6.0, 0.0)); place(of, (-2.6, 6.0), (2.2, 4.0)); idle(of, 1, N)
    hm = hamlet((2.2, 4.0, 0.0)); place(hm, (2.2, 4.0), (-2.6, 6.0)); jester_hat(hm, 1)
    for f in range(1, N, 10):
        kz(hm.head, f, 0.35 if (f // 10) % 2 else -0.35)
    whisper = []
    for i, (x, y) in enumerate(((-5.0, 9.0), (-4.2, 10.4), (5.0, 9.4), (4.4, 10.8))):
        c = courtier(i + 10, (x, y, 0)); place(c, (x, y), (2.2, 4.0)); talk(c, 1, N); whisper.append(c)
        exclaim(c, 6 + i * 4, "?", (1.0, 0.9, 0.3), 2.9)
    camxy = (0.0, -3.0)
    hr = holo_root("love10", (0.0, 5.0, 3.4), face_rz((0, 5.0), camxy), k1, 1.0)
    for j, (x, z) in enumerate(((-0.5, 0.0), (0.5, 0.0))):
        mesh_obj(f"love10_h{j}", [((x - 0.35, -0.05, z - 0.1), (x + 0.35, 0.05, z + 0.4)), ((x - 0.2, -0.05, z - 0.4), (x + 0.2, 0.05, z - 0.1))], HEART, hr)
    T("milosc10", "Z MIŁOŚCI?", (0.0, 5.0, 4.4), 0.42, (1.0, 0.55, 0.75), k1 + 2, None, camxy)
    tq = text3d("love10_q", "?", (0, -0.06, 0.9), 0.4, mat_emit("q10", GOLDT, 2.0), parent=hr)
    cuts([(0, (0.0, -3.0, 3.6), (0.0, 8.0, 1.8), (0.0, -2.0, 3.5), (0.0, 8.0, 1.9)),
          (1, (0.0, -1.6, 2.6), (0.0, 5.0, 2.6), (0.0, -1.0, 2.6), (0.0, 5.0, 2.7)),
          (2, (-1.0, 2.6, 1.8), (-2.6, 6.0, 1.75), (-1.2, 3.0, 1.8), (-2.6, 6.0, 1.75)),
          (3, (2.4, 9.6, 2.0), (2.0, 15.0, 1.9), (2.2, 10.2, 2.0), (2.0, 15.0, 1.9))])

def shot11():  # Hamlet pushes Ophelia away and keeps hesitating
    indoor_light()
    hall("day", tables=True)
    hm = hamlet((0.6, 2.0, 0.0)); of = ophelia((-0.6, 2.6, 0.0))
    place(hm, (0.6, 2.0), (-0.6, 2.6)); place(of, (-0.6, 2.6), (0.6, 2.0))
    arm_fwd(of.armR, [(1, 0.6), (8, 1.4)])
    arm_fwd(hm.armL, [(10, 0.0), (15, 1.6), (24, 0.2)]); arm_fwd(hm.armR, [(10, 0.0), (15, 1.6), (24, 0.2)])
    p = of.root.location
    locs(of.root, [(15, (p.x, p.y, 0.0)), (24, (p.x - 1.0, p.y + 0.5, 0.0))])
    kx(of.root, 15, 0.0); kx(of.root, 20, -0.25); kx(of.root, 28, 0.0)
    hb = heart_obj("of_heart", of.root, (0, -0.3, 2.9), HEART); hb.scale = (0, 0, 0); pop(hb, 16, 3, 0.7)
    hb2 = mesh_obj("of_crack", [((-0.02, -0.33, 2.6), (0.02, -0.32, 3.2))], mat_flat("crackc", C(20, 20, 20)), of.root)
    hide(hb2, [(1, True), (24, False)])
    tears(of, 24, N)
    face(hm, 30, (3.0, -3.0), turn=6)
    for f in range(40, N, 10):
        kz(hm.head, f, 0.6 if (f // 10) % 2 else -0.6)
    T("waha11", "?", (0.6, 2.0, 3.2), 0.9, GOLDT, 40, None, (3.4, -2.6))
    cam([(1, (3.4, -2.6, 2.1), (0.0, 2.3, 1.6)), (N, (2.9, -2.0, 2.0), (0.0, 2.3, 1.6))], lens=24)

def shot12():  # he ponders life and death in the famous 'To be or not to be' monologue
    k1, k2 = PF(1), PF(2)
    dusk_light(-160, 5)
    castle("dusk", far=True)
    sun_disc((-600, 2600, 120), 90)
    hm = hamlet((0.0, 48.6, 7.0)); hm.root.location.z = 7.0; place(hm, (0.0, 48.6), (-3.0, 43.0))
    sk = skull(hm, "R"); arm_fwd(hm.armR, [(1, 1.3)]); ky(hm.armR, 1, -0.2)
    kx(hm.head, 1, 0.15)
    for f in range(1, N, 30):
        kz(hm.head, f, 0.2); kz(hm.head, f + 15, -0.2)
    camxy = (-3.2, 43.2)
    T("byc", "BYĆ", (-1.6, 48.6, 10.2), 0.7, GOLDT, 10, None, camxy)
    T("albo", "ALBO", (0.0, 48.6, 11.0), 0.36, (1, 1, 1), k1, None, camxy)
    T("niebyc", "NIE BYĆ", (1.8, 48.6, 10.2), 0.7, (0.7, 0.75, 1.0), k1 + 4, None, camxy)
    T("pyt", "?", (0.0, 48.6, 12.0), 1.0, (1, 1, 1), k2 + 2, None, camxy)
    wide_sparkles("sp12", (-2, 2, 47, 50, 8, 11), k2, n=20, col=C(255, 220, 170))
    cuts([(0, (camxy[0], camxy[1], 8.9), (0.0, 48.6, 9.0), (camxy[0] + 0.8, camxy[1] + 1.2, 8.9), (0.0, 48.6, 9.0)),
          (2, (-1.6, 45.4, 8.6), (0.2, 48.6, 8.7), (-1.4, 45.8, 8.6), (0.2, 48.6, 8.7))])

def shot13():  # he has actors stage a play about a murder that looks exactly like his father's death
    k1, k2, k3, k4 = PF(1), PF(2), PF(3), PF(4)
    indoor_light()
    hall("day", tables=False, stage=True)
    cl, gt = claudius(), gertrude()
    seat_throne(cl, -1.4); seat_throne(gt, 1.4)
    acts = [actor(i) for i in range(3)]
    # seg0: Hamlet instructing actors beside the stage
    hm = hamlet((5.6, 4.2, 0.0)); place(hm, (5.6, 4.2), (7.4, 5.4)); talk(hm, 1, k1)
    for i, a in enumerate(acts):
        place(a, (7.6 + i * 0.4, 5.0 + i * 1.0), (5.6, 4.2))
    point_at(hm, 10, (7.6, 5.0))
    T("plan13", "PUŁAPKA NA KRÓLA", (6.6, 4.6, 3.3), 0.3, GOLDT, 12, k1 - 2, (4.4, -0.6))
    # from k1: actors on stage; Hamlet watches from beside the king
    a_king, a_vill, a_q = acts
    for a, p, look in ((a_king, (-0.6, 5.0), (0, 4.0)), (a_vill, (2.6, 4.8), (-0.6, 5.0)), (a_q, (-2.8, 4.6), (-0.6, 5.0))):
        locs(a.root, [(k1 - 1, (a.root.location.x, a.root.location.y, 0.0)), (k1, (p[0], p[1], 0.8))])
        face(a, k1, look)
    # the actor-king lies down on the bench, the villain creeps up and pours
    kx(a_king.root, k1, 0.0); kx(a_king.root, k1 + 1, -math.pi / 2); klz(a_king.root, k1 + 1, 1.45)
    mesh_obj("crown_act", [((-0.27, -0.27, 0.46), (0.27, 0.27, 0.66))], GOLD, a_king.head)
    vial(a_vill, "R")
    move(a_vill, [(k2, (2.6, 4.8)), (k2 + 24, (0.5, 4.9))], period=18)
    arm_fwd(a_vill.armR, [(k2 + 24, 0.2), (k2 + 32, 1.4)])
    green_drops("gd13", (0.25, 4.95, 1.9), k2 + 32, k3, 4)
    T("zzz13", "Zzz", (-0.6, 5.0, 2.4), 0.3, (1, 1, 1), k1 + 4, k2 + 30, (6.0, 9.0))
    locs(hm.root, [(k1 - 1, (5.6, 4.2, 0.0)), (k1, (4.0, 16.4, 0.62))]); face(hm, k1, (-1.4, 17.3))
    for i, (x, y) in enumerate(((-4.0, 10.0), (4.0, 10.0), (-5.0, 12.0), (5.0, 12.0), (-3.0, 12.4))):
        c = courtier(i + 20, (x, y, 0)); place(c, (x, y), (0, 5.0))
    exclaim(cl, k4 + 4, "!?", REDT, 3.0)
    tears(cl, k4, N)
    cuts([(0, (4.4, -0.6, 2.2), (6.6, 4.8, 1.6), (4.6, 0.0, 2.2), (6.6, 4.8, 1.6)),
          (1, (9.6, -2.4, 5.4), (0.0, 9.0, 1.2), (9.0, -1.6, 5.2), (0.0, 9.0, 1.2)),
          (2, (4.6, 2.0, 2.4), (0.8, 5.0, 1.6), (4.2, 2.4, 2.4), (0.8, 5.0, 1.6)),
          (3, (1.2, 12.4, 2.4), (-1.4, 17.4, 1.8), (1.0, 12.9, 2.4), (-1.4, 17.4, 1.8)),
          (4, (-1.0, 14.8, 2.1), (-1.4, 17.3, 2.0), (-1.1, 15.2, 2.1), (-1.4, 17.3, 2.0))])

def shot14():  # Claudius can't stand it and runs out
    indoor_light()
    hall("day", tables=False, stage=True)
    cl, gt = claudius(), gertrude()
    seat_throne(cl, -1.4); seat_throne(gt, 1.4)
    klz(cl.root, 4, 0.68); kx(cl.legL, 4, -1.5); kx(cl.legR, 4, -1.5)
    klz(cl.root, 9, 0.6); kx(cl.legL, 9, 0.0); kx(cl.legR, 9, 0.0)
    exclaim(cl, 3, "!", REDT, 3.0)
    arm_fwd(cl.armL, [(6, 0.0), (10, 2.6)]); arm_fwd(cl.armR, [(6, 0.0), (10, 2.6)])
    cl.root.location.z = 0.6
    move(cl, [(10, (-1.4, 16.4)), (20, (-1.4, 14.0)), (N, (-1.4, -2.0))], period=8, swing=0.8)
    klz(cl.root, 20, 0.0)
    T("stop14", "DOŚĆ!", (-1.4, 15.0, 3.8), 0.6, REDT, 8, None, (2.6, 6.0))
    hm = hamlet((4.0, 16.4, 0.62)); place(hm, (4.0, 16.4), (-1.4, 17.3))
    face(hm, 14, (-1.4, 8.0), turn=6)
    for i, (x, y) in enumerate(((-4.0, 10.0), (4.0, 10.0), (-5.0, 12.0), (5.0, 12.0))):
        c = courtier(i + 20, (x, y, 0)); place(c, (x, y), (-1.4, 14.0)); exclaim(c, 12 + i * 3, "!", (1.0, 0.9, 0.3), 2.9)
    cam([(1, (3.6, -3.0, 2.6), (-1.0, 15.0, 1.8)), (N, (3.6, -4.0, 2.4), (-1.3, 2.0, 1.5))], lens=24)

def shot15():  # Hamlet now knows he's guilty
    indoor_light()
    hall("day", tables=False, stage=True)
    hm = hamlet((0.0, 10.0, 0.0)); place(hm, (0.0, 10.0), (0.0, 6.0))
    point_at(hm, 6, (-3.0, 4.0))
    gh = old_king((1.6, 11.4, 0.2)); gh.root.location.z = 0.2; place(gh, (1.6, 11.4), (0.0, 6.0))
    nod_talk(gh, 10, N)
    point((1.6, 10.4, 2.8), 200, (0.6, 0.8, 1.0), 1.0)
    st = T("winny15", "WINNY!", (0.0, 9.2, 3.1), 0.5, REDT, 10, None, (0.0, 6.0))
    st.scale = (0, 0, 0); st.keyframe_insert("scale", frame=1); st.keyframe_insert("scale", frame=10)
    st.scale = (1.6, 1.6, 1.6); st.keyframe_insert("scale", frame=12); st.scale = (1, 1, 1); st.keyframe_insert("scale", frame=16)
    cam([(1, (0.0, 5.2, 2.0), (0.2, 10.0, 2.1)), (N, (0.0, 5.7, 2.0), (0.2, 10.0, 2.1))], lens=24)
    shake(10, 20, 0.04)

def shot16():  # Hamlet goes to his mother to talk in private
    indoor_light(0.25)
    arr = chamber()
    gt = gertrude((1.0, 1.6, 0.0)); place(gt, (1.0, 1.6), (-3.8, -5.0)); idle(gt, 1, N)
    po = polonius((-3.6, 2.2, 0.0)); move(po, [(1, (-3.6, 2.2)), (22, (-6.2, 1.0))], period=16)
    hide(po.root, [(1, False), (24, True)])
    hm = hamlet((-3.8, -6.6, 0.0))
    move(hm, [(20, (-3.8, -6.6)), (60, (-1.2, -0.4))], period=16)
    face(hm, 66, (1.0, 1.6), turn=5)
    talk(hm, 70, N); talk(gt, 74, N)
    T("sam16", "ROZMOWA W CZTERY OCZY", (0.0, 0.6, 3.6), 0.26, GOLDT, 64, None, (-0.6, -5.2))
    cam([(1, (2.4, -5.2, 2.6), (-2.2, 0.4, 1.4)), (N, (1.6, -4.6, 2.4), (-0.4, 0.8, 1.6))], lens=24)

def shot17():  # behind the arras he hears someone eavesdropping and stabs him, thinking it's the king
    k1 = PF(1)
    indoor_light(0.25)
    arr = chamber()
    gt = gertrude((0.6, 1.8, 0.0)); place(gt, (0.6, 1.8), (-1.4, 0.0)); idle(gt, 1, N)
    hm = hamlet((-1.4, 0.0, 0.0)); place(hm, (-1.4, 0.0), (0.6, 1.8)); talk(hm, 1, 30)
    cl_bulge = mesh_obj("bulge", [((-5.7, -0.4, 0.4), (-5.4, 0.4, 2.0))], TAPESTRY)
    for f in range(20, k1, 6):
        cl_bulge.scale = (1.0, 1.0, 1.0); cl_bulge.keyframe_insert("scale", frame=f)
        cl_bulge.location.x = -0.25 if (f // 6) % 2 else 0.0; cl_bulge.keyframe_insert("location", frame=f)
    T("q17", "?", (-5.4, 0.0, 3.4), 0.7, GOLDT, 24, k1, (1.6, -4.6))
    exclaim(hm, 30, "!", (1.0, 0.9, 0.3), 3.2)
    face(hm, 34, (-5.6, 0.0), turn=5)
    rs = bpy.data.objects["Hamlet_rapier"]; hide(rs, [(1, True), (36, False)])
    T("krol17", "KRÓL?!", (-3.0, 0.0, 3.4), 0.5, REDT, k1 - 14, None, (1.6, -4.6))
    move(hm, [(k1 - 12, (-1.4, 0.0)), (k1, (-4.4, 0.0))], period=8)
    arm_fwd(hm.armR, [(k1, 0.6), (k1 + 4, 1.6), (k1 + 20, 1.6)])
    hit_fx("hit17", (-5.6, 0.0, 1.5), k1 + 4)
    gt_ex = exclaim(gt, k1 + 6, "!", REDT, 3.0)
    arm_fwd(gt.armL, [(k1 + 6, 0.0), (k1 + 12, 2.4)]); arm_fwd(gt.armR, [(k1 + 6, 0.0), (k1 + 12, 2.4)])
    cuts([(0, (1.6, -4.6, 2.4), (-2.4, 0.6, 1.6), (1.2, -4.2, 2.4), (-2.4, 0.6, 1.6)),
          (1, (-3.4, -3.6, 1.9), (-5.2, 0.0, 1.5), (-3.6, -3.2, 1.9), (-5.2, 0.0, 1.5))])

def shot18():  # it was Polonius
    indoor_light(0.25)
    arr = chamber()
    locs(arr, [(1, (-5.6, 0.0, 0.0)), (8, (-5.6, 0.0, 0.0)), (14, (-5.6, -5.6, 0.0))])
    po = polonius((-6.2, 0.0, 0.0)); po.root.rotation_euler.z = math.pi / 2; po.root.rotation_euler.x = -math.pi / 2; po.root.location = (-4.8, 0.2, 0.27)
    if po.tag:
        hide(po.tag, [(1, True)])
    hm = hamlet((-3.2, 1.9, 0.0)); place(hm, (-3.2, 1.9), (-4.8, 0.2))
    hide(bpy.data.objects["Hamlet_rapier"], [(1, False)])
    exclaim(hm, 12, "?!", (1.0, 0.9, 0.3), 3.2)
    T("polo18", "POLONIUSZ", (-4.8, 0.2, 2.4), 0.36, GOLDT, 12, None, (-2.4, -2.6))
    soul_rise(lambda: polonius((0, 0, 0), name="PoloDusza", tag=None), (-4.8, 0.2, 0.3), 16, rise=4.0, dur=30)
    cam([(1, (-2.8, -2.8, 2.3), (-4.0, 0.6, 0.9)), (N, (-2.9, -2.4, 2.3), (-4.0, 0.6, 0.9))], lens=24)

def harbour():
    castle("dusk")
    a = Acc()
    a.box(PLANK, (36, 56, 0.2), (40, 80, 0.5), 1.0)
    for y in np.arange(57, 80, 3.0):
        for x in (36.2, 39.6):
            a.box(WOOD, (x, y, -1.5), (x + 0.25, y + 0.25, 0.9))
    a.flush("pier_")

def shot19():  # Claudius sends Hamlet to England with an order to have him killed there
    dusk_light(-150, 6)
    harbour()
    sun_disc((-1800, 2600, 160), 90)
    sh = carrack("ship19", (44.6, 72.0, -0.9), 0.0)
    cl = claudius((38.0, 66.0, 0.5)); cl.root.location.z = 0.5; place(cl, (38.0, 66.0), (38.0, 68.2))
    co = courtier(40, (38.2, 68.2, 0.5)); co.root.location.z = 0.5; place(co, (38.2, 68.2), (38.0, 66.0))
    lt = letter_obj(cl, "R"); arm_fwd(cl.armR, [(6, 0.0), (14, 1.4)])
    lt2 = letter_obj(co, "R"); hide(lt2, [(1, True), (20, False)]); hide(lt, [(1, False), (20, True)]); arm_fwd(co.armR, [(14, 0.2), (20, 1.0), (30, 0.3)])
    hm = hamlet((37.2, 60.0, 0.5)); hm.root.location.z = 0.5
    move(hm, [(1, (37.2, 60.0)), (int(N * 0.5), (38.8, 71.0))], period=16)
    g1 = soldier(0, "guard", (36.6, 59.0, 0.5)); g1.root.location.z = 0.5
    move(g1, [(1, (36.6, 59.0)), (int(N * 0.5), (37.6, 69.6))], period=16)
    fc = int(N * 0.55)
    hr = holo_root("rozkaz19", (38.6, 67.6, 4.4), face_rz((38.6, 67.6), (35.0, 63.6)), fc - 2, 1.0)
    mesh_obj("rz_paper", [((-1.0, -0.02, -0.7), (1.0, 0.02, 0.7))], mat_emit("rzp", (0.95, 0.9, 0.78), 1.2), hr)
    mesh_obj("rz_seal", [((-0.2, -0.05, -0.62), (0.2, -0.03, -0.3))], mat_emit("rzs", (0.8, 0.1, 0.1), 2.0), hr)
    ui_text("rz_t1", "ROZKAZ:", 0, 0.38, 0.17, mat_emit("rzink", (0.15, 0.1, 0.1), 1.0), hr)
    ui_text("rz_t2", "ZABIĆ HAMLETA", 0, 0.0, 0.2, mat_emit("rzred", (0.8, 0.05, 0.05), 2.0), hr)
    cuts([(0, (31.4, 58.0, 4.2), (39.0, 68.0, 1.6), (32.0, 59.0, 4.0), (39.0, 68.0, 1.6)),
          (0.55, (35.0, 63.6, 3.8), (38.6, 67.6, 4.2), (35.4, 64.0, 3.8), (38.6, 67.6, 4.2))])

def shot20():  # Hamlet discovers the plot and returns to Denmark
    night_light()
    mesh_obj("sea20", [{"lo": (-6000, -6000, -1.2), "hi": (6000, 6000, -0.75), "tile": 6.0}], SEA_N)
    moon_disc((-300, 1400, 260), 60)
    sh = carrack("ship20", (0, 0, -0.9), 0.0)
    rz = sh.rotation_euler.z
    for f in range(1, N + 1, 8):
        sh.rotation_euler.y = 0.04 * math.sin(f * 0.2); sh.keyframe_insert("rotation_euler", index=1, frame=f)
    kz(sh, 30, 0.0); kz(sh, N, 0.9)
    hm = hamlet((0, 0, 0)); hm.root.parent = sh; hm.root.location = (0.4, 0.6, 2.25); hm.root.rotation_euler.z = 0.3
    lt = letter_obj(hm, "R"); arm_fwd(hm.armR, [(1, 1.3)])
    L = point((0, 0, 0), 450, (1.0, 0.7, 0.4), 0.3); L.parent = sh; L.location = (1.2, -1.4, 4.2)
    exclaim(hm, 14, "!", REDT, 3.2)
    T("spisek20", "SPISEK!", (0.4, 1.0, 6.2), 0.6, REDT, 16, 40, (3.4, -6.0))
    T("powrot20", "← DANIA", (-2.0, -4.0, 8.0), 0.8, GOLDT, 40, None, (3.4, -6.0))
    cam([(1, (2.4, -3.4, 3.9), (0.4, 0.6, 3.2)), (N, (4.4, -7.0, 5.0), (0.0, 0.0, 3.8))], lens=24)

def shot21():  # Ophelia truly loses her mind after her father's death and drowns in the river
    fc = int(N * 0.5)
    day_light(-40, 30)
    fl = river_scene()
    of = ophelia((0.0, -1.0, 0.0)); place(of, (0.0, -1.0), (0.0, -6.0))
    for f in range(1, fc, 10):
        kz(of.root, f, 0.6 if (f // 10) % 2 else -0.6)
    piv = root_at("of_fl_piv", (0.0, -1.0, 2.5))
    for i in range(6):
        a = i / 6 * 2 * math.pi
        mesh_obj(f"offl{i}", [((-0.08, -0.08, -0.08), (0.08, 0.08, 0.08))], fl[i % 4], piv, (0.6 * math.cos(a), 0.6 * math.sin(a), 0))
    rotz(piv, [(1, 0), (fc, 9.0)]); hide(piv, [(1, False), (fc, True)])
    T("of21", "LA LA LA?", (0.0, -1.0, 3.4), 0.36, (1.0, 0.75, 0.85), 4, fc, (2.4, -6.0))
    # in the river, among flowers, sinking gently
    locs(of.root, [(fc - 1, (0.0, -1.0, 0.0)), (fc, (0.0, 6.0, -0.2)), (N - 10, (0.0, 6.0, -0.2)), (N, (0.0, 6.0, -1.6))])
    kx(of.root, fc - 1, 0.0); kx(of.root, fc, -math.pi / 2); kz(of.root, fc, 0.0)
    if of.tag:
        hide(of.tag, [(1, False), (fc, True)])
    for i in range(16):
        x, y = random.uniform(-1.4, 1.4), random.uniform(4.6, 7.4)
        f = mesh_obj(f"rfl_w{i}", [((x - 0.1, y - 0.1, -0.27), (x + 0.1, y + 0.1, -0.18))], fl[i % 4])
        hide(f, [(1, True), (fc, False)])
    sparkles("of21sp", (0.0, 6.0, 0.0), N - 30, n=20, col=C(220, 235, 255))
    cuts([(0, (2.4, -6.0, 2.0), (0.0, -1.0, 1.6), (2.0, -5.2, 2.0), (0.0, -1.0, 1.6)),
          (0.5, (3.0, 1.4, 4.0), (0.0, 6.0, -0.2), (2.6, 2.0, 3.6), (0.0, 6.0, -0.2))])

def shot22():  # her brother Laertes wants to avenge his father and sister
    k1 = PF(1)
    day_light(-30, 25)
    castle("day")
    la = laertes((0.0, -60.0, 0.0)); move(la, [(1, (0.0, -60.0)), (k1, (0.0, -68.0))], period=14)
    rapier(la); arm_fwd(la.armR, [(k1, 0.2), (k1 + 6, 2.9)])
    red_eyes(la, k1)
    for i in range(4):
        c = make_char(f"Tlum{i}", ["court1", "court2", "court3", "court1"][i], (0, 0, 0), 0, hair=C(80, 52, 30), eye=C(70, 90, 120), tag=None)
        p0 = (-2.4 + i * 1.6, -56.0 + (i % 2)); p1 = (-2.4 + i * 1.6, -64.0 + (i % 2))
        c.root.location = (p0[0], p0[1], 0)
        move(c, [(1, p0), (k1, p1)], period=14)
        if i % 2 == 0:
            t, L = torch_obj(c, "R"); arm_fwd(c.armR, [(k1, 0.4), (k1 + 6, 2.6)])
    T("zem22", "ZEMSTA!", (0.0, -68.6, 3.6), 0.7, REDT, k1 + 4, None, (0.0, -78.0))
    cam([(1, (0.0, -79.0, 1.8), (0.0, -62.0, 3.0)), (N, (0.0, -77.0, 1.7), (0.0, -64.0, 3.0))], lens=24)

def shot23():  # Claudius persuades him to a duel with Hamlet with a poisoned sword
    indoor_light(0.25)
    hall("night", tables=True)
    cl = claudius((-0.8, 13.0, 0.0)); la = laertes((0.8, 13.0, 0.0))
    place(cl, (-0.8, 13.0), (0.8, 13.0)); place(la, (0.8, 13.0), (-0.8, 13.0))
    talk(cl, 1, 40)
    ps = rapier(cl, "R", poisoned=True); arm_fwd(cl.armR, [(30, 0.0), (40, 1.4)])
    green_drops("gd23", (0.0, 12.0, 1.0), 44, N, 5)
    pL = point((0.0, 12.6, 1.6), 0, (0.4, 1.0, 0.3), 0.3); energy_keys(pL, [(1, 0), (40, 0), (46, 120)])
    T("zat23", "ZATRUTY MIECZ", (0.0, 13.0, 3.4), 0.36, GREENT, 46, None, (3.4, 8.6))
    nod_talk(la, 50, N)
    cam([(1, (3.4, 8.6, 2.2), (0.0, 13.0, 1.7)), (N, (2.6, 9.4, 2.0), (0.0, 13.0, 1.5))], lens=24)

def shot24():  # just in case he also prepares poisoned wine
    indoor_light(0.25)
    hall("night", tables=True)
    cl = claudius((3.8, 2.0, 0.0)); place(cl, (3.8, 2.0), (5.2, 2.0))
    gb = mesh_obj("goblet24", [((5.1, 1.9, 1.02), (5.3, 2.1, 1.1)), ((5.17, 1.97, 1.1), (5.23, 2.03, 1.24)), ((5.06, 1.86, 1.24), (5.34, 2.14, 1.44))], GOLDF)
    wine = mesh_obj("wine24", [((5.08, 1.88, 1.4), (5.32, 2.12, 1.43))], mat_flat("winec2", C(150, 20, 40)))
    vial(cl, "R"); arm_fwd(cl.armR, [(8, 0.0), (18, 1.25)])
    green_drops("gd24", (5.2, 2.0, 1.85), 22, 60, 3)
    glow = mesh_obj("wine24g", [((5.07, 1.87, 1.42), (5.33, 2.13, 1.46))], POISON)
    hide(glow, [(1, True), (40, False)])
    gL = point((5.2, 2.0, 1.8), 0, (0.4, 1.0, 0.3), 0.3); energy_keys(gL, [(1, 0), (40, 0), (46, 160)])
    laugh(cl, 50, N)
    T("wino24", "ZATRUTE WINO", (5.2, 2.0, 2.6), 0.3, GREENT, 44, None, (6.6, -1.4))
    cam([(1, (7.2, -2.4, 2.4), (4.5, 2.0, 1.6)), (N, (6.9, -1.8, 2.2), (4.7, 2.0, 1.5))], lens=24)

def duel_setup(gert_alive=True):
    indoor_light(0.3)
    hall("day", tables=True)
    cl, gt = claudius(), gertrude()
    seat_throne(cl, -1.4)
    if gert_alive:
        seat_throne(gt, 1.4)
    hm = hamlet((-1.0, 4.0, 0.0)); la = laertes((1.0, 4.0, 0.0))
    place(hm, (-1.0, 4.0), (1.0, 4.0)); place(la, (1.0, 4.0), (-1.0, 4.0))
    hs = bpy.data.objects["Hamlet_rapier"]; hide(hs, [(1, False)])
    ls = rapier(la, "R", poisoned=True)
    arm_fwd(hm.armR, [(1, 1.1)]); arm_fwd(la.armR, [(1, 1.1)])
    ho = horatio((-4.0, 1.6, 0.0)); place(ho, (-4.0, 1.6), (0.0, 4.0))
    for i, (x, y) in enumerate(((4.0, 1.4), (3.4, 7.6), (-3.6, 7.8))):
        c = courtier(i + 30, (x, y, 0)); place(c, (x, y), (0.0, 4.0))
    return cl, gt, hm, la, hs, ls, ho

def shot25():  # during the duel Gertrude drinks the poisoned wine and dies
    cl, gt, hm, la, hs, ls, ho = duel_setup()
    for f in range(4, N, 22):
        lunge(hm, f); lunge(la, f + 11)
    gb = goblet(gt, "R"); arm_fwd(gt.armR, [(10, 0.4), (24, 2.2), (40, 2.2)])
    kx(gt.head, 24, -0.3)
    gL = point((1.4, 17.0, 2.4), 0, (0.4, 1.0, 0.3), 0.4); energy_keys(gL, [(1, 0), (30, 0), (36, 200)])
    exclaim(gt, 40, "!", GREENT, 3.0)
    klz(gt.root, 50, 0.68); kx(gt.root, 50, 0.0); kx(gt.root, 60, 0.9)
    hide(gb, [(1, False), (52, True)])
    exclaim(hm, 58, "!", REDT, 3.2); face(hm, 56, (1.4, 17.3), turn=4)
    soul_rise(lambda: gertrude((0, 0, 0), name="GertDusza", tag=None), (1.4, 17.0, 1.0), 66, rise=5, dur=40)
    cuts([(0, (-4.6, 0.6, 2.4), (0.0, 6.0, 1.6), (-4.2, 1.0, 2.4), (0.0, 6.0, 1.6)),
          (0.28, (1.6, 12.6, 2.4), (1.4, 17.3, 1.8), (1.6, 13.2, 2.4), (1.4, 17.3, 1.8))])

def shot26():  # Laertes wounds Hamlet with the poisoned blade, the swords get swapped and Hamlet wounds Laertes
    k1, k2, k3 = PF(1), PF(2), PF(3)
    cl, gt, hm, la, hs, ls, ho = duel_setup(gert_alive=False)
    lunge(la, 10)
    hit_fx("hit26a", (-0.6, 4.0, 1.5), 14, col=(0.4, 1.0, 0.3))
    kx(hm.root, 14, 0.0); kx(hm.root, 17, 0.2); kx(hm.root, 24, 0.0)
    exclaim(hm, 16, "!", GREENT, 3.2)
    # swords fly up and swap
    hs2 = rapier(hm, "R", poisoned=True, name="Hamlet_psword")
    ls2 = rapier(la, "R", poisoned=False, name="Laertes_rapier2")
    hide(hs2, [(1, True), (k1 + 16, False)]); hide(ls2, [(1, True), (k1 + 16, False)])
    hide(hs, [(1, False), (k1, True)]); hide(ls, [(1, False), (k1, True)])
    for nm, p0, p1, pois in (("fly_a", (-0.6, 3.4, 1.0), (0.6, 3.4, 1.0), False), ("fly_b", (0.6, 3.4, 1.0), (-0.6, 3.4, 1.0), True)):
        b = [((-0.022, -0.5, -0.022), (0.022, 0.45, 0.022), 0), ((-0.14, 0.4, -0.03), (0.14, 0.44, 0.03), 1)]
        mats = [STEEL, GOLD]
        if pois:
            b.append(((-0.03, -0.52, -0.03), (0.03, -0.2, 0.03), 2)); mats.append(POISON)
        o = mesh_obj(nm, b, mats, None, p0)
        hide(o, [(1, True), (k1, False), (k1 + 16, True)])
        locs(o, [(k1, p0), (k1 + 8, ((p0[0] + p1[0]) / 2, p0[1], 3.0)), (k1 + 16, p1)])
        o.rotation_euler.x = 0; o.keyframe_insert("rotation_euler", index=0, frame=k1)
        o.rotation_euler.x = 4 * math.pi; o.keyframe_insert("rotation_euler", index=0, frame=k1 + 16)
    T("zam26", "ZAMIANA!", (0.0, 4.0, 3.6), 0.5, GOLDT, k1 + 4, k2, (0.0, -1.0))
    lunge(hm, k2 + 4)
    hit_fx("hit26b", (0.6, 4.0, 1.5), k2 + 8, col=(0.4, 1.0, 0.3))
    kx(la.root, k2 + 8, 0.0); kx(la.root, k2 + 11, 0.2); kx(la.root, k2 + 18, 0.0)
    exclaim(la, k2 + 10, "!", GREENT, 3.2)
    for c in (hm, la):
        kx(c.head, k3, 0.0); kx(c.head, k3 + 10, 0.35)
    cuts([(0, (3.4, 1.2, 2.2), (0.0, 4.0, 1.5), (3.0, 1.6, 2.1), (0.0, 4.0, 1.5)),
          (1, (0.0, -0.6, 2.4), (0.0, 4.0, 2.2), (0.0, -0.2, 2.4), (0.0, 4.0, 2.2)),
          (2, (-3.4, 1.4, 2.1), (0.2, 4.0, 1.5), (-3.0, 1.8, 2.1), (0.2, 4.0, 1.5)),
          (3, (2.8, 0.2, 2.6), (0.0, 4.2, 1.5), (2.6, 0.6, 2.5), (0.0, 4.2, 1.5))])

def shot27():  # the dying Laertes confesses the truth
    indoor_light(0.3)
    hall("day", tables=True)
    cl = claudius(); seat_throne(cl, -1.4)
    la = laertes((1.2, 4.2, 0.0)); place(la, (1.2, 4.2), (-1.4, 17.3)); kneel(la, 1)
    point_at(la, 6, (-1.4, 17.3))
    hm = hamlet((-1.0, 3.6, 0.0)); place(hm, (-1.0, 3.6), (1.2, 4.2))
    hide(bpy.data.objects["Hamlet_rapier"], [(1, True)])
    hs = rapier(hm, "R", poisoned=True, name="Hamlet_ps27"); arm_fwd(hm.armR, [(1, 0.6)])
    face(hm, 20, (-1.4, 17.3), turn=6)
    T("wina27", "TO WINA KRÓLA!", (0.2, 4.2, 3.4), 0.42, REDT, 12, None, (3.6, 0.4))
    exclaim(cl, 30, "!", REDT, 3.0)
    cam([(1, (3.6, 0.4, 2.0), (0.0, 6.0, 1.4)), (N, (3.2, 0.8, 2.0), (-0.4, 8.0, 1.6))], lens=24)

def shot28():  # Hamlet finally kills Claudius, then dies himself in the arms of his friend Horatio
    k1 = PF(1)
    indoor_light(0.3)
    hall("day", tables=True)
    cl = claudius((-1.4, 16.0, 0.62)); place(cl, (-1.4, 16.0), (-1.4, 10.0))
    hm = hamlet((-1.4, 9.0, 0.0)); hide(bpy.data.objects["Hamlet_rapier"], [(1, True)])
    hs = rapier(hm, "R", poisoned=True, name="Hamlet_ps28")
    move(hm, [(1, (-1.4, 9.0)), (16, (-1.4, 14.0))], period=8)
    lunge(hm, 22, dist=0.6)
    hit_fx("hit28", (-1.4, 15.4, 2.0), 26)
    exclaim(cl, 24, "!", REDT, 3.0)
    collapse(cl, 28, 12)
    crn = bpy.data.objects["Klaudiusz_crown"]; hide(crn, [(1, False), (30, True)])
    cr2 = mesh_obj("crown_roll", [((-0.27, -0.27, 0), (0.27, 0.27, 0.1))] + [((x - 0.05, y - 0.05, 0.1), (x + 0.05, y + 0.05, 0.3)) for x in (-0.22, 0, 0.22) for y in (-0.22, 0.22)], GOLD, None, (-1.4, 15.6, 2.0))
    hide(cr2, [(1, True), (30, False)]); locs(cr2, [(30, (-1.4, 15.6, 2.0)), (44, (0.8, 13.0, 0.0))]); kx(cr2, 30, 0.0); kx(cr2, 44, 1.4)
    soul_rise(lambda: claudius((0, 0, 0), name="KlauDusza", tag=None), (-1.4, 16.0, 0.9), 44, tint=(0.8, 0.4, 0.4), rise=5, dur=40)
    # part 2: Hamlet dies in Horatio's arms (on the floor in front of the dais)
    ho = horatio((0.6, 10.8, 0.0)); place(ho, (0.6, 10.8), (-0.6, 10.8))
    hide(ho.root, [(1, True), (k1 - 2, False)])
    kneel(ho, k1 - 2)
    locs(hm.root, [(k1 - 3, (-1.4, 14.0, 0.0)), (k1 - 2, (-0.4, 10.8, 0.45))])
    hm.root.rotation_euler.z = 0; kz(hm.root, k1 - 2, math.pi / 2); kx(hm.root, k1 - 3, 0.0); kx(hm.root, k1 - 2, -1.25)
    hide(hs, [(1, False), (k1 - 2, True)])
    arm_fwd(ho.armL, [(k1 - 2, 1.2)]); arm_fwd(ho.armR, [(k1 - 2, 1.2)])
    tears(ho, k1 + 6, N)
    soul_rise(lambda: hamlet((0, 0, 0), name="HamDusza", tag=None), (-0.6, 10.8, 0.5), k1 + 26, rise=6, dur=60)
    T("rip28", "ODPOCZYWAJ, KSIĄŻĘ", (0.0, 10.8, 3.6), 0.3, (1, 1, 1), k1 + 30, None, (2.6, 6.8))
    cuts([(0, (2.6, 9.4, 2.4), (-1.4, 14.6, 1.8), (2.2, 10.0, 2.4), (-1.4, 14.6, 1.6)),
          (1, (2.6, 6.8, 2.4), (0.0, 10.8, 0.9), (2.2, 7.4, 2.3), (0.0, 10.8, 1.0))])

def shot29():  # the Norwegian prince Fortinbras enters the castle and takes the throne of Denmark
    k1 = PF(1)
    indoor_light(0.3)
    hall("day", tables=True)
    fo = fortinbras((0.0, -19.0, 0.0))
    move(fo, [(1, (0.0, -19.0)), (k1, (0.0, 11.0))], period=16)
    sol = []
    for i in range(8):
        x = -2.4 + (i % 4) * 1.6; y = -23.0 - (i // 4) * 2.0
        s = soldier(i, "norw", (x, y, 0)); move(s, [(1, (x, y)), (k1, (x, y + 26.0))], period=16); sol.append(s)
    flag_cloth("noflag1", -3.6, -24.0, 0.0, "no", h=4.6, w=1.8, fh=1.2)
    for o in [o for o in bpy.data.objects if o.name.startswith("noflag1") and o.parent is None]:
        o.keyframe_insert("location", frame=1); o.location.y += 26.0; o.keyframe_insert("location", frame=k1)
    crown_floor = mesh_obj("crown29", [((-0.27, -0.27, 0), (0.27, 0.27, 0.1))] + [((x - 0.05, y - 0.05, 0.1), (x + 0.05, y + 0.05, 0.3)) for x in (-0.22, 0, 0.22) for y in (-0.22, 0.22)], GOLD, None, (0.8, 13.0, 0.0))
    hide(crown_floor, [(1, False), (k1 + 8, True)])
    crown(fo); cf = bpy.data.objects["Fortynbras_crown"]; cf.scale = (0, 0, 0); cf.keyframe_insert("scale", frame=1); pop(cf, k1 + 10, 5)
    hide(bpy.data.objects["Fortynbras_nh"], [(1, False), (k1 + 8, True)])
    move(fo, [(k1 + 12, (0.0, 11.0)), (k1 + 40, (-1.4, 16.6))], period=14)
    klz(fo.root, k1 + 30, 0.0); klz(fo.root, k1 + 40, 0.6)
    fo.facing = fo.root.rotation_euler.z
    kz(fo.root, k1 + 44, 0.0); klz(fo.root, k1 + 50, 0.68)
    kx(fo.legL, k1 + 50, -1.5); kx(fo.legR, k1 + 50, -1.5); ky(fo.root, k1 + 50, 0.0)
    locs(fo.root, [(k1 + 44, (-1.4, 16.6, 0.6)), (k1 + 50, (-1.4, 17.35, 0.68))])
    sparkles("sp29", (-1.4, 17.3, 1.0), k1 + 10, n=24, col=C(255, 220, 120))
    T("nowy29", "NOWY KRÓL DANII", (-1.4, 17.0, 4.6), 0.4, (0.6, 0.75, 1.0), k1 + 14, None, (0.0, 4.0))
    cuts([(0, (0.0, 14.0, 2.6), (0.0, -10.0, 1.8), (0.0, 13.0, 2.4), (0.0, -4.0, 1.8)),
          (1, (0.0, 4.0, 2.8), (-0.6, 15.0, 2.0), (0.0, 6.0, 2.6), (-1.2, 16.0, 2.0))])

def shot30():  # revenge and hesitation destroy everyone: the guilty and the innocent
    k1 = PF(1)
    dusk_light(-160, 4)
    castle("dusk")
    sun_disc((-600, 2600, 100), 100)
    makers = [lambda: old_king((0, 0, 0), name="G_krol", tag="Król", ghost=False), lambda: polonius((0, 0, 0), name="G_polo"),
              lambda: ophelia((0, 0, 0), name="G_ofel"), lambda: gertrude((0, 0, 0), name="G_gert"),
              lambda: laertes((0, 0, 0), name="G_laer"), lambda: claudius((0, 0, 0), name="G_klau"), lambda: hamlet((0, 0, 0), name="G_ham")]
    for i, mk in enumerate(makers):
        c = mk()
        x = -6.0 + i * 2.0
        c.root.location = (x, 48.6, 7.0); place(c, (x, 48.6), (x * 0.3, 40.0))
        ghost_all(c, (0.85, 0.9, 1.0), 0.55)
        idle(c, 1, N, amp=0.03)
    camxy = (0.0, 40.6)
    T("zem30", "ZEMSTA + WAHANIE", (0.0, 48.6, 12.2), 0.5, REDT, 10, None, camxy)
    T("wszy30", "= WSZYSCY PRZEGRALI", (0.0, 48.6, 11.4), 0.42, (1, 1, 1), 30, None, camxy)
    T("winni30", "WINNI I NIEWINNI", (0.0, 48.6, 10.6), 0.42, GOLDT, k1, None, camxy)
    wide_sparkles("sp30", (-7, 7, 47, 50, 7.5, 11), 1, n=50, col=C(255, 230, 200))
    cuts([(0, (camxy[0], camxy[1], 9.2), (0.0, 48.6, 9.6), (camxy[0], camxy[1] + 1.0, 9.2), (0.0, 48.6, 9.6)),
          (1, (0.0, 30.0, 14.0), (0.0, 60.0, 10.0), (60.0, -90.0, 80.0), (-20.0, 20.0, 14.0))])

globals()[f"shot{SHOT}"]()
finish_tags()
if "--probe" in argv:
    scn.frame_set(ONE_FRAME or 1)
    cp = CAM.matrix_world.translation
    print("PROBE cam", tuple(round(v, 2) for v in cp))
    dg = bpy.context.evaluated_depsgraph_get()
    hit = scn.ray_cast(dg, cp, (AIM.matrix_world.translation - cp).normalized())
    print("PROBE hit", hit[0], hit[4].name if hit[4] else None, tuple(round(v, 2) for v in hit[1]))
    raise SystemExit
if PREVIEW or ONE_FRAME:
    f = ONE_FRAME or 1
    scn.frame_set(f)
    os.makedirs(os.path.join(HERE, "renders", "preview"), exist_ok=True)
    scn.render.filepath = os.path.join(HERE, "renders", "preview", f"shot_{SHOT:02d}_f{f:03d}.png")
    bpy.ops.render.render(write_still=True)
else:
    outdir = os.path.join(HERE, "renders", f"shot_{SHOT:02d}")
    os.makedirs(outdir, exist_ok=True)
    im = scn.render.image_settings
    im.file_format = "JPEG"; im.quality = 92
    scn.render.filepath = os.path.join(outdir, "f_")
    bpy.ops.render.render(animation=True)
print(f"SHOT_DONE {SHOT} frames={N}")
