"""'Przedwiośnie' (Żeromski) in Minecraft style - v2 "grand" edition:
   big Baku on the Caspian, the glass city, steppe train, border village, Castle Square, 1920 battlefield,
   the Nawłoć estate and the march on a detailed Belweder.
  & "E:\\blender.exe" --background --python przed_shots.py -- --shot 3 --frame 40     (one frame, half res)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction. Violence and deaths are symbolic (fire, smoke, ghosts).
"""
import os
_d = open(os.path.join(KIT, "dzuma3", "dzuma3_shots.py"), encoding="utf-8").read()
exec(_d[:_d.rindex("# ===================================================================== shots")])
TAG_COL.update({"Cezary": (0.3, 0.9, 1.0), "Ojciec": (0.95, 0.8, 0.5), "Matka": (1.0, 0.7, 0.85), "Gajowiec": (0.55, 0.75, 1.0),
                "Hipolit": (1.0, 0.85, 0.3), "Karusia": (1.0, 1.0, 0.7), "Laura": (0.85, 0.5, 1.0), "Wanda": (1.0, 0.4, 0.4),
                "Lulek": (1.0, 0.3, 0.25), "Barwicki": (0.8, 0.8, 0.8)})

OUTFITS.update({
    "worker":  dict(main=C(70, 66, 60), sleeve=C(70, 66, 60), pants=C(50, 50, 56), boots=C(30, 24, 20)),
    "khaki":   dict(main=C(120, 120, 80), sleeve=C(120, 120, 80), pants=C(100, 100, 66), boots=C(40, 30, 24)),
    "greatcoat": dict(main=C(112, 100, 76), sleeve=C(112, 100, 76), pants=C(90, 84, 62), boots=C(40, 30, 24)),
    "whitedress": dict(main=C(245, 245, 240), sleeve=C(245, 245, 240), pants=C(245, 245, 240), boots=C(200, 190, 180)),
    "lauragown": dict(main=C(120, 40, 110), sleeve=C(120, 40, 110), pants=C(120, 40, 110), boots=C(30, 20, 30)),
    "wandadress": dict(main=C(40, 40, 50), sleeve=C(40, 40, 50), pants=C(40, 40, 50), boots=C(20, 20, 20)),
})
MUD = mat_tex("mud", 16, 16, None, 0.15, lambda x, y: C(92, 70, 48) if random.random() > 0.25 else C(70, 52, 36))
ROADMUD = mat_tex("roadmud", 16, 16, None, 0.15, lambda x, y: C(112, 88, 62) if random.random() > 0.3 else C(84, 64, 44))
PUDDLE = mat_flat("puddle", C(60, 70, 80), 0.02)
RUBBLE = mat_tex("rubble", 8, 8, None, 0.2, lambda x, y: C(190, 160, 120) if random.random() > 0.35 else C(120, 100, 80))
IRONB = mat_flat("ironb", C(40, 38, 40))
REDF = mat_flat("redflag", C(200, 24, 24))
PLF = mat_tex("plflag", 8, 8, None, 0.0, lambda x, y: C(245, 245, 245) if y < 4 else C(210, 30, 40))
BARRIER = mat_tex("barrier", 16, 2, None, 0.0, lambda x, y: C(245, 245, 245) if (x // 4) % 2 else C(210, 30, 40))
BARRIERV = mat_tex("barrierv", 2, 16, None, 0.0, lambda x, y: C(245, 245, 245) if (y // 4) % 2 else C(210, 30, 40))
GLASSB = mat_emit("glassb", (0.65, 0.9, 1.0), 1.2, alpha=0.4)
GLASSEDGE = mat_flat("glassedge", C(240, 250, 255), emit=1.5)
FIRE_Y = mat_emit("fire_y", (1.0, 0.62, 0.12), 3.0)
FIRE_O = mat_emit("fire_o", (1.0, 0.42, 0.06), 3.0)
SMOKE = mat_emit("smoke", (0.25, 0.24, 0.24), 0.3, alpha=0.75)
POISON = mat_flat("poison", C(80, 255, 80), emit=3)
HEARTR = mat_flat("heartr", C(220, 30, 50), emit=1.5)
WATER = mat_tex("water", 16, 16, None, 0.08, lambda x, y: C(40, 96, 150) if random.random() > 0.15 else C(90, 150, 200), emit=0.15)
ROOFFLAT = mat_flat("roofflat", C(196, 176, 136))
SANDST = mat_tex("sandst2", 16, 16, None, 0.06, lambda x, y: C(196, 164, 116) if y % 4 == 0 else C(220, 192, 146))
HILLSAND = mat_tex("hillsand", 16, 16, None, 0.12, lambda x, y: C(176, 150, 106) if random.random() > 0.25 else C(150, 126, 86))
DOME = mat_flat("dome", C(40, 150, 160), 0.08)
TANK = mat_flat("tank", C(176, 176, 166))
COPPERD = mat_flat("copperd", C(70, 120, 104), 0.08)
GRANITE = mat_flat("granite", C(176, 132, 120))
BRONZE = mat_flat("bronze", C(96, 84, 52))
STONEW = mat_flat("stonew", C(220, 214, 200))
WHEAT = mat_tex("wheat", 16, 16, None, 0.12, lambda x, y: C(222, 192, 92) if x % 4 else C(170, 140, 60))
GREENF = mat_tex("greenf", 16, 16, None, 0.12, lambda x, y: C(110, 160, 60) if x % 4 else C(80, 120, 40))
MUDGRASS = mat_tex("mudgrass", 16, 16, None, 0.1, lambda x, y: random.choice([C(92, 122, 60), C(104, 82, 58), C(82, 106, 52)]))
STEPPE = mat_tex("steppe", 16, 16, None, 0.1, lambda x, y: C(170, 160, 100) if random.random() > 0.3 else C(140, 130, 80))
CLEANSLAB = mat_tex("cleanslab", 16, 16, None, 0.03, lambda x, y: C(200, 205, 210) if x % 8 == 0 or y % 8 == 0 else C(240, 242, 245))
RUG = mat_tex("rug", 16, 16, None, 0.04, lambda x, y: C(210, 168, 70) if x in (0, 1, 14, 15) or y in (0, 1, 14, 15) or (x + y) % 6 == 0 else C(150, 30, 40))
SANDBAG = mat_flat("sandbag", C(176, 158, 116), 0.1)
SNOW = mat_flat("snow", C(244, 246, 250))
FELT = mat_flat("felt", C(226, 214, 190))
FOUNT = mat_emit("fountw", (0.6, 0.9, 1.0), 2.0, alpha=0.7)

def facade_mat(name, base, win, frame=None):
    """16x16 facade texture with two window columns and two floors - use with tile=6 (one floor = 3 m)"""
    def fn(x, y):
        if 2 <= x % 8 <= 5 and 1 <= y % 8 <= 5:
            if frame and (x % 8 in (2, 5) or y % 8 in (1, 5)):
                return frame
            return win
        return base
    return mat_tex(name, 16, 16, None, 0.04, fn)
SANDFAC = facade_mat("sandfac", C(214, 186, 140), C(64, 74, 96))
CASTLEF = facade_mat("castlef", C(200, 104, 70), C(56, 66, 86), C(240, 230, 210))
BELF = facade_mat("belf", C(246, 241, 228), C(60, 72, 96), C(255, 255, 250))
TENF = [facade_mat(f"tenf{i}", c, C(255, 200, 120), C(240, 236, 226)) for i, c in enumerate(
    [C(232, 200, 120), C(214, 150, 120), C(170, 196, 200), C(226, 214, 170), C(196, 120, 96)])]

# ===================================================================== helpers
def ftext(name, txt, loc, size, col, f0=1, f1=None, rot=(math.pi / 2, 0, 0)):
    t = text3d(name, txt, loc, size, mat_emit(name + "m", col, 1.8), rot=rot)
    t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=1); t.keyframe_insert("scale", frame=f0)
    t.scale = (1, 1, 1); t.keyframe_insert("scale", frame=f0 + 4)
    if f1:
        t.keyframe_insert("scale", frame=f1 - 1); t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=f1)
    return t
FACE_NX = (math.pi / 2, 0, -math.pi / 2)     # text readable from -x
FACE_PX = (math.pi / 2, 0, math.pi / 2)      # text readable from +x
def face_rot(text_xy, cam_xy):
    """text rotation readable from cam_xy"""
    return (math.pi / 2, 0, math.atan2(cam_xy[0] - text_xy[0], -(cam_xy[1] - text_xy[1])))

def hide_objs(*names):
    for n in names:
        if n in bpy.data.objects:
            hide(bpy.data.objects[n], [(1, True)])
def no_shop_sign():
    hide_objs("shopsign", "signbg")

def jump_joy(c, f0, f1):
    arm_fwd(c.armL, [(f0, 0), (f0 + 6, 2.8)]); arm_fwd(c.armR, [(f0, 0), (f0 + 6, 2.8)])
    f = f0 + 6
    while f < f1:
        klz(c.root, f, 0.0); klz(c.root, f + 5, 0.25); f += 10
    klz(c.root, f, 0.0)

def shake_head(c, f0, f1, step=5, amp=0.35):
    f, s = f0, 1
    while f < f1:
        kz(c.head, f, amp * s); f += step; s = -s
    kz(c.head, f1, 0)

def fire(name, x, y, z=0.0, n=4, s=1.0, energy=200):
    fl = [mesh_obj(f"{name}_fl{i}", [((-0.18 * s, -0.18 * s, 0), (0.18 * s, 0.18 * s, 0.5 * s))], random.choice([FIRE_O, FIRE_Y]), None,
                   (x + random.uniform(-0.3, 0.3) * s, y + random.uniform(-0.3, 0.3) * s, z)) for i in range(n)]
    for p in fl:
        for f in range(1, N + 1, 4):
            k = random.uniform(0.6, 1.3); p.scale = (k, k, k * random.uniform(0.8, 1.7)); p.keyframe_insert("scale", frame=f)
    L = point((x, y, z + 0.8 * s), energy, (1, 0.5, 0.2), 0.5)
    for f in range(1, N + 1, 3):
        L.data.energy = energy * random.uniform(0.7, 1.3); L.data.keyframe_insert("energy", frame=f)
    return L

def smoke_column(name, x, y, z, f0=1, every=8, size=1.0, rise=5.0, life=60):
    k = 0
    for f in range(f0 - life, N, every):
        p = mesh_obj(f"{name}{k}", [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], SMOKE, None, (x, y, z))
        s = size * random.uniform(0.7, 1.2)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=max(1, f))
        p.location = (x + random.uniform(-0.3, 0.3), y, z); p.keyframe_insert("location", frame=max(1, f))
        p.scale = (s, s, s); p.keyframe_insert("scale", frame=max(2, f + 8))
        p.location = (x + random.uniform(-1.2, 1.2) * size, y + random.uniform(-0.5, 0.5), z + rise); p.keyframe_insert("location", frame=f + life)
        p.scale = (s * 2.2,) * 3; p.keyframe_insert("scale", frame=f + life - 4); p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f + life)
        k += 1

def flash(name, loc, f0, size=0.4):
    p = mesh_obj(name, [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], FIRE_Y, None, loc)
    p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=max(1, f0 - 1))
    p.scale = (size,) * 3; p.keyframe_insert("scale", frame=f0); p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f0 + 3)
    L = point(loc, 0, (1, 0.7, 0.35), 0.3)
    L.data.keyframe_insert("energy", frame=max(1, f0 - 1)); L.data.energy = 700 * size; L.data.keyframe_insert("energy", frame=f0)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=f0 + 4)

def wide_sparkles(name, area, f0, n=40, col=C(220, 250, 255)):
    m = mat_flat(name + "_m", col, emit=5)
    for i in range(n):
        x, y, z = random.uniform(area[0], area[1]), random.uniform(area[2], area[3]), random.uniform(area[4], area[5])
        p = mesh_obj(f"{name}{i}", [((-0.12, -0.12, -0.12), (0.12, 0.12, 0.12))], m, None, (x, y, z))
        fs = f0 + random.randint(0, 30)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs)
        p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=fs + 4); p.keyframe_insert("location", frame=fs + 4)
        p.location.z += 3.0; p.keyframe_insert("location", frame=fs + 50)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=fs + 50)

def flag(x, y, h=4.0, mat=None, name="flag", rot=0.0, z0=0.0):
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z0); root.rotation_euler.z = rot
    mesh_obj(name + "_pole", [((-0.05, -0.05, 0), (0.05, 0.05, h))], WOOD, root)
    mesh_obj(name + "_cloth", [((0.05, -0.02, h - 1.0), (1.5, 0.02, h - 0.05))], mat or REDF, root)
    return root

def carried_flag(c, mat=None):
    mesh_obj(c.name + "_fpole", [((-0.035, -0.035, -0.9), (0.035, 0.035, 2.4))], WOOD, c.armR, (0, -0.1, -0.62))
    return mesh_obj(c.name + "_fcloth", [((0.04, -0.02, 1.5), (1.2, 0.02, 2.35))], mat or REDF, c.armR, (0, -0.1, -0.62))

def rifle(c):
    return mesh_obj(c.name + "_rifle", [((-0.035, -0.035, -1.2), (0.035, 0.035, 0.0), 0), ((-0.06, -0.07, -0.2), (0.06, 0.07, 0.3), 1)],
                    [IRONB, WOOD], c.armR, (0, -0.16, -0.62))

def armband_red(c):
    mesh_obj(c.name + "_redband", [((-0.13, -0.13, -0.2), (0.13, 0.13, -0.08))], REDF, c.armL)

def octo(cx, cy, r, z0, z1):
    """rough round tower / tank out of three boxes"""
    return [((cx - r, cy - r * 0.42, z0), (cx + r, cy + r * 0.42, z1)), ((cx - r * 0.42, cy - r, z0), (cx + r * 0.42, cy + r, z1)),
            ((cx - r * 0.75, cy - r * 0.75, z0), (cx + r * 0.75, cy + r * 0.75, z1))]

def derrick(x, y, h=12.0, name="derrick", z0=0.0):
    b = []
    lv = 8
    for k in range(lv):
        za = z0 + k * h / lv; zb = z0 + (k + 1) * h / lv
        w0 = 1.6 * (1 - k / lv) + 0.3; w1 = 1.6 * (1 - (k + 1) / lv) + 0.3
        w = (w0 + w1) / 2
        for sx in (-1, 1):
            for sy in (-1, 1):
                b.append(((x + sx * w - 0.08, y + sy * w - 0.08, za), (x + sx * w + 0.08, y + sy * w + 0.08, zb)))
        b += [((x - w0, y - w0, za), (x + w0, y - w0 + 0.1, za + 0.1)), ((x - w0, y + w0 - 0.1, za), (x + w0, y + w0, za + 0.1)),
              ((x - w0, y - w0, za), (x - w0 + 0.1, y + w0, za + 0.1)), ((x + w0 - 0.1, y - w0, za), (x + w0, y + w0, za + 0.1))]
    b.append(((x - 0.5, y - 0.5, z0 + h), (x + 0.5, y + 0.5, z0 + h + 0.4)))
    mesh_obj(name, b, IRONB)

def glass_bulk(towers, name="gc"):
    """towers: (x, y, w, d, h, gold_crown) -> one glass mesh, one edge mesh, one crown mesh"""
    g, e, cr = [], [], []
    for (x, y, w, d, h, gold) in towers:
        g.append(((x - w / 2, y - d / 2, 0), (x + w / 2, y + d / 2, h)))
        for sx in (-1, 1):
            for sy in (-1, 1):
                e.append(((x + sx * w / 2 - 0.1, y + sy * d / 2 - 0.1, 0), (x + sx * w / 2 + 0.1, y + sy * d / 2 + 0.1, h)))
        for z in np.arange(3.0, h, 3.0):
            e.append(((x - w / 2 - 0.04, y - d / 2 - 0.04, z), (x + w / 2 + 0.04, y + d / 2 + 0.04, z + 0.1)))
        e.append(((x - w / 2 - 0.1, y - d / 2 - 0.1, h), (x + w / 2 + 0.1, y + d / 2 + 0.1, h + 0.3)))
        if gold:
            cr += [((x - w / 2 + 0.6, y - d / 2 + 0.6, h + 0.3), (x + w / 2 - 0.6, y + d / 2 - 0.6, h + 1.4)),
                   ((x - 0.15, y - 0.15, h + 1.4), (x + 0.15, y + 0.15, h + 4.5))]
    mesh_obj(name + "_g", g, GLASSB); mesh_obj(name + "_e", e, GLASSEDGE)
    if cr:
        mesh_obj(name + "_crown", cr, GOLD)

def glass_tower(x, y, w, d, h, name="gt"):
    mesh_obj(name + "_g", [((x - w / 2, y - d / 2, 0), (x + w / 2, y + d / 2, h))], GLASSB)
    e = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            e.append(((x + sx * w / 2 - 0.08, y + sy * d / 2 - 0.08, 0), (x + sx * w / 2 + 0.08, y + sy * d / 2 + 0.08, h)))
    for z in np.arange(0, h + 0.01, 1.5):
        e += [((x - w / 2, y - d / 2 - 0.05, z), (x + w / 2, y - d / 2 + 0.05, z + 0.08)), ((x - w / 2 - 0.05, y - d / 2, z), (x - w / 2 + 0.05, y + d / 2, z + 0.08)),
              ((x + w / 2 - 0.05, y - d / 2, z), (x + w / 2 + 0.05, y + d / 2, z + 0.08))]
    mesh_obj(name + "_e", e, GLASSEDGE)

def rubble(x, y, s=1.0, name="rub"):
    pts = [(x + random.uniform(-1.2, 1.2) * s, y + random.uniform(-0.8, 0.8) * s) for _ in range(9)]
    mesh_obj(name, [((px, py, 0), (px + random.uniform(0.3, 0.8) * s, py + random.uniform(0.3, 0.8) * s, random.uniform(0.2, 0.9) * s)) for px, py in pts], RUBBLE)

def hut(x, y, face="-y", broken=False, name="hut", w=5.0, d=4.0):
    """small peasant hut, front (door) towards `face`"""
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, 0)
    root.rotation_euler.z = {"-y": 0.0, "+x": math.pi / 2, "-x": -math.pi / 2, "+y": math.pi}[face]
    mesh_obj(name + "_w", [{"lo": (-w / 2, -d / 2, 0), "hi": (w / 2, d / 2, 2.6), "tile": 1}], LOG, root)
    roof = []
    for i in range(6):
        if broken and i in (2, 3):
            roof.append({"lo": (-w / 2 - 0.5 + i * 0.1, -d / 2 - 0.5 + i * 0.42, 2.6 + i * 0.42), "hi": (0.2, d / 2 + 0.5 - i * 0.42, 3.02 + i * 0.42), "tile": 1})
            continue
        roof.append({"lo": (-w / 2 - 0.5 + i * 0.1, -d / 2 - 0.5 + i * 0.42, 2.6 + i * 0.42), "hi": (w / 2 + 0.5 - i * 0.1, d / 2 + 0.5 - i * 0.42, 3.02 + i * 0.42), "tile": 1})
    mesh_obj(name + "_r", roof, THATCH, root)
    det = [((-0.5, -d / 2 - 0.05, 0), (0.5, -d / 2 + 0.01, 1.9), 0), ((1.0, -d / 2 - 0.05, 1.0), (1.9, -d / 2 + 0.01, 1.8), 1)]
    if broken:
        det += [((0.9, -d / 2 - 0.1, 1.2), (2.0, -d / 2 - 0.05, 1.32), 2), ((0.9, -d / 2 - 0.1, 1.5), (2.0, -d / 2 - 0.05, 1.62), 2)]
    mesh_obj(name + "_d", det, [mat_flat("hutdoor", C(70, 46, 28)), GLASS_DARK, PLANK], root)
    return root

def bare_tree(x, y, h=5, name="bare"):
    b = [((x - 0.25, y - 0.25, 0), (x + 0.25, y + 0.25, h))]
    for k, (dx, dy, z) in enumerate(((1, 0, 0.55), (-1, 0.3, 0.7), (0.2, 1, 0.8), (-0.3, -1, 0.62))):
        zz = h * z
        b.append(((x + min(0, dx * 1.4) - 0.1, y + min(0, dy * 1.4) - 0.1, zz), (x + max(0, dx * 1.4) + 0.1, y + max(0, dy * 1.4) + 0.1, zz + 0.2)))
        b.append(((x + dx * 1.4 - 0.1, y + dy * 1.4 - 0.1, zz), (x + dx * 1.4 + 0.1, y + dy * 1.4 + 0.1, zz + 1.0)))
    mesh_obj(name, b, BARK)

def ship(x, y, name="ship"):
    mesh_obj(name, [((x - 8, y - 2, -0.5), (x + 8, y + 2, 2.0), 0), ((x - 9.5, y - 1.3, 0.2), (x - 8, y + 1.3, 2.0), 0), ((x + 8, y - 1.6, 0.0), (x + 9, y + 1.6, 2.0), 0),
                    ((x - 5, y - 1.5, 2.0), (x + 4, y + 1.5, 3.6), 1), ((x - 2.5, y - 0.6, 3.6), (x - 1.3, y + 0.6, 7), 2), ((x + 0.8, y - 0.6, 3.6), (x + 2.0, y + 0.6, 7), 2),
                    ((x - 2.52, y - 0.62, 6.0), (x - 1.28, y + 0.62, 6.5), 3), ((x + 0.78, y - 0.62, 6.0), (x + 2.02, y + 0.62, 6.5), 3)],
             [mat_flat("hull", C(40, 40, 46)), WHITE, BLACK, RED])

def cannon(x, y, face_y=1, name="cannon"):
    s = face_y
    mesh_obj(name, [((x - 0.75, y - 0.6, 0.0), (x - 0.55, y + 0.6, 1.1), 0), ((x + 0.55, y - 0.6, 0), (x + 0.75, y + 0.6, 1.1), 0),
                    ((x - 0.55, y - 0.5, 0.45), (x + 0.55, y + 0.5, 0.9), 0),
                    ((x - 0.2, min(y, y + s * 2.2), 0.75), (x + 0.2, max(y, y + s * 2.2), 1.15), 1),
                    ((x - 0.1, min(y - s * 1.6, y), 0.0), (x + 0.1, max(y - s * 1.6, y), 0.5), 0)], [WOOD, IRONB])
    return (x, y + s * 2.4, 0.95)

def broken_heart(name, loc, f0):
    cx, cy, cz = loc
    halves = []
    for i, sx in enumerate((-1, 1)):
        h = mesh_obj(f"{name}{i}", [((0 if sx > 0 else -0.3, -0.05, -0.2), (0.3 if sx > 0 else 0, 0.05, 0.2)), ((0.0 if sx > 0 else -0.2, -0.05, 0.2), (0.2 if sx > 0 else 0, 0.05, 0.32))],
                     HEARTR, None, (cx, cy, cz))
        h.scale = (0, 0, 0); h.keyframe_insert("scale", frame=1); h.keyframe_insert("scale", frame=f0)
        h.scale = (1, 1, 1); h.keyframe_insert("scale", frame=f0 + 5)
        h.keyframe_insert("location", frame=f0 + 12); h.keyframe_insert("rotation_euler", frame=f0 + 12)
        h.location = (cx + sx * 0.5, cy, cz - 1.6); h.rotation_euler.y = sx * 0.9
        h.keyframe_insert("location", frame=f0 + 40); h.keyframe_insert("rotation_euler", frame=f0 + 40)
        halves.append(h)
    return halves

def stack_blocks(x, y, f0, step, n, name="blk"):
    mats = [mat_flat("bkg", C(96, 160, 64)), mat_flat("bkb", C(170, 80, 60)), mat_flat("bks", C(150, 150, 150))]
    for i in range(n):
        s = 0.4
        b = mesh_obj(f"{name}{i}", [((-s / 2, -s / 2, 0), (s / 2, s / 2, s))], mats[i % 3], None, (x + (i % 3) * s, y, (i // 3) * s))
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); f = f0 + i * step; b.keyframe_insert("scale", frame=f)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=f + 4)

def ghost_swap(c, cg, f, f_end, alpha=0.6):
    """c is hidden at f and replaced by its glowing ghost copy cg that fades away by f_end"""
    mx = ghost_all(cg, (0.8, 0.9, 1.0), alpha)
    fade(mx, [(1, alpha), (f, alpha), (f_end, 0.0)])
    hide(c.root, [(1, False), (f, True)])
    hide(cg.root, [(1, True), (f, False)])
    if cg.tag:
        hide(cg.tag, [(1, True)])

# ===================================================================== grand sets
def mudland(ox=0, mode="dawn"):
    light_preset(mode)
    ground("mudg", MUD, 70, ox, 0, -0.01)
    mesh_obj("puddles", [((ox + x - 0.8, y - 0.5, -0.005), (ox + x + 0.8, y + 0.5, 0.01)) for x, y in ((-2, -1), (1.5, 0.4), (3.5, -2), (-4, 2))], PUDDLE)

def baku_city(ox=0, mode="dusk", fires=False):
    """Baku on the Caspian: street for close-ups, a city of flat-roofed blocks, Maiden Tower, mosque, port, oil hills"""
    oran_street(ox, 0, mode=mode, length=40)
    hide_objs("poster", "kwar")
    ground("bakuwide", SANDY, 170, ox, 30, -0.03)
    random.seed(11)
    keep = [(ox - 26, -26, 8), (ox + 26, 26, 11)]
    blocks, roofs, tops = [], [], []
    for bx in range(-90, 91, 9):
        for by in range(-30, 50, 8):
            if abs(bx) <= 44 and -15 <= by <= 14:
                continue
            x0, y0 = ox + bx + random.uniform(-0.6, 0.6), by
            if any((x0 + 3 - kx_) ** 2 + (y0 + 3 - ky_) ** 2 < r * r for kx_, ky_, r in keep):
                continue
            w, d = random.uniform(5.5, 8.0), random.uniform(5.0, 7.0)
            h = random.choice([3, 6, 6, 9, 9, 12])
            blocks.append({"lo": (x0, y0, 0), "hi": (x0 + w, y0 + d, h), "tile": 6})
            roofs.append(((x0 - 0.1, y0 - 0.1, h), (x0 + w + 0.1, y0 + d + 0.1, h + 0.35)))
            if random.random() < 0.3:
                roofs.append(((x0 + 1, y0 + 1, h + 0.35), (x0 + 2.2, y0 + 2.2, h + 1.4)))
            tops.append((x0 + w / 2, y0 + d / 2, h + 0.35))
    mesh_obj("baku_blocks", blocks, SANDFAC); mesh_obj("baku_roofs", roofs, ROOFFLAT)
    # the Caspian, promenade with palms, port and a steamship
    mesh_obj("sea", [{"lo": (ox - 320, -320, -0.3), "hi": (ox + 320, -34, 0.05), "tile": 3}], WATER)
    mesh_obj("promenade", [{"lo": (ox - 170, -34, 0), "hi": (ox + 170, -31, 0.2), "tile": 1}], SLAB)
    for x in range(-80, 81, 11):
        palm(ox + x, -32.5, random.randint(4, 6))
    mesh_obj("pier", [((ox + 30, -52, 0.0), (ox + 33, -34, 0.6))], WOOD)
    ship(ox + 43, -47)
    # Maiden Tower and a mosque with a turquoise dome
    mt = octo(ox - 26, -26, 3.2, 0, 17) + octo(ox - 26, -26, 3.4, 17, 17.6) + [((ox - 23.6, -27, 0), (ox - 21.2, -25, 15))]
    mesh_obj("maiden", [{"lo": a, "hi": b, "tile": 1} for a, b in mt], SANDST)
    mx, my = ox + 26, 26
    mos = [((mx - 5, my - 5, 0), (mx + 5, my + 5, 7)), ((mx + 7, my - 0.8, 0), (mx + 8.6, my + 0.8, 20)),
           ((mx + 6.6, my - 1.2, 15), (mx + 9.0, my + 1.2, 15.6)), ((mx + 7.3, my - 0.5, 20), (mx + 8.3, my + 0.5, 22.5))]
    mesh_obj("mosque", [{"lo": a, "hi": b, "tile": 1} for a, b in mos], SANDST)
    mesh_obj("dome", [((mx - 4 + k * 0.7, my - 4 + k * 0.7, 7 + k * 0.9), (mx + 4 - k * 0.7, my + 4 - k * 0.7, 7.9 + k * 0.9)) for k in range(6)], DOME)
    # oil hills with a forest of derricks and white tanks
    mesh_obj("oilhills", [{"lo": (ox - 170, 58 + i * 9, 0), "hi": (ox + 170, 200, 2.0 + i * 2.6), "tile": 1} for i in range(6)], HILLSAND)
    for i in range(30):
        tx, ty = ox + random.uniform(-85, 85), random.uniform(60, 106)
        step = min(5, int((ty - 58) // 9))
        derrick(tx, ty, random.uniform(9, 14), name=f"dhill{i}", z0=2.0 + step * 2.6)
    tanks = []
    for i in range(7):
        tanks += octo(ox - 60 + i * 18 + random.uniform(-2, 2), 53, 2.4, 0, 4.0)
    mesh_obj("tanks", tanks, TANK)
    if fires:
        random.shuffle(tops)
        for i, (x, y, z) in enumerate(tops[:12]):
            fire(f"cityfire{i}", x, y, z, n=8, s=5.0, energy=1500)
            if i < 6:
                smoke_column(f"citysmoke{i}", x, y, z + 2, every=10, size=3.0, rise=16, life=70)
        point((ox, 15, 30), 14000, (1, 0.35, 0.15), 30)
    random.seed()

def rich_room(ox):
    room(ox, 0, 10, 8, 4.2, WALLPAPER, PARQUET, back_window=True, lights=True)
    chandelier(ox, 0.8, 3.6)
    mesh_obj("rug", [((ox - 2.8, -1.6, 0.0), (ox + 2.8, 2.8, 0.03))], RUG)
    mesh_obj("piano", [((ox - 4.6, 2.6, 0), (ox - 2.6, 3.9, 1.0), 0), ((ox - 4.6, 3.7, 1.0), (ox - 2.6, 3.9, 1.8), 0), ((ox - 4.55, 2.6, 0.95), (ox - 2.65, 2.9, 1.0), 1)],
             [BLACK, WHITE])
    for i, x in enumerate((ox - 1.6, ox + 1.6)):
        mesh_obj(f"paint{i}", [((x - 0.7, 3.92, 2.0), (x + 0.7, 3.98, 3.2), 0), ((x - 0.55, 3.9, 2.12), (x + 0.55, 3.92, 3.08), 1)],
                 [GILT, mat_flat(f"paintc{i}", [C(60, 90, 130), C(150, 110, 60)][i])])
    for x in (ox - 4.3, ox + 4.3):
        mesh_obj("pot", [((x - 0.3, -3.3, 0), (x + 0.3, -2.7, 0.6), 0), ((x - 0.5, -3.5, 0.6), (x + 0.5, -2.5, 1.6), 1)], [mat_flat("potc", C(160, 80, 50)), LEAF])
    mesh_obj("rtable", [((ox + 1.6, 1.8, 0.8), (ox + 3.2, 2.8, 0.9)), ((ox + 2.3, 2.2, 0), (ox + 2.5, 2.4, 0.8))], WOOD)
    coins_pile(ox + 2.4, 2.3, 0.9, n=30, r=0.5)
    mesh_obj("rcandles", [((ox + 1.7, 1.9, 0.9), (ox + 1.8, 2.0, 1.25)), ((ox + 3.0, 2.6, 0.9), (ox + 3.1, 2.7, 1.25))], CANDLE)

def front_line(ox):
    mudland(ox, mode="night")
    ground("frontwide", MUDGRASS, 120, ox, 20, -0.02)
    mesh_obj("trench", [((ox - 34, 1.6, 0), (ox + 34, 3.2, 0.9))], MUD)
    mesh_obj("sandbags", [((ox + x, 1.4, 0.9), (ox + x + 0.9, 1.9, 1.25)) for x in np.arange(-34, 34, 1.0)], SANDBAG)
    mesh_obj("wire", [((ox + x - 0.05, 4.0, 0), (ox + x + 0.05, 4.1, 1.0)) for x in range(-30, 31, 2)] + [((ox - 30, 4.0, 0.7), (ox + 30, 4.05, 0.75))], IRONB)
    for i in range(10):
        rubble(ox + random.uniform(-25, 25), random.uniform(8, 30), 1.2, name=f"crat{i}")
    for i in range(3):
        bare_tree(ox + random.uniform(-20, 20), random.uniform(14, 30), 5, name=f"deadtree{i}")

def labour_camp(bx):
    ground("campg", MUD, 70, bx, 0, -0.01)
    barr, roofs = [], []
    for (x0, y0) in ((bx - 16, 8), (bx + 4, 9), (bx - 6, 17)):
        barr.append({"lo": (x0, y0, 0), "hi": (x0 + 10, y0 + 4, 2.6), "tile": 1})
        roofs += [{"lo": (x0 - 0.3 + 0.2 * k, y0 - 0.3 + 0.5 * k, 2.6 + 0.35 * k), "hi": (x0 + 10.3 - 0.2 * k, y0 + 4.3 - 0.5 * k, 2.95 + 0.35 * k), "tile": 1} for k in range(4)]
    mesh_obj("barracks", barr, PLANK); mesh_obj("barroofs", roofs, mat_flat("tarroof", C(50, 50, 54)))
    tw = [((bx + 11 + sx, 2 + sy, 0), (bx + 11.2 + sx, 2.2 + sy, 6)) for sx in (0, 2) for sy in (0, 2)]
    tw += [((bx + 10.8, 1.8, 6), (bx + 13.4, 4.4, 6.2)), ((bx + 10.6, 1.6, 7.6), (bx + 13.6, 4.6, 7.9))]
    mesh_obj("watchtower", tw, WOOD)
    mesh_obj("campfence", [((bx + x - 0.06, 24, 0), (bx + x + 0.06, 24.12, 2.2)) for x in range(-22, 23, 3)] + [((bx - 22, 24, 1.5), (bx + 22, 24.05, 1.56)), ((bx - 22, 24, 0.9), (bx + 22, 24.05, 0.96))], IRONB)
    mesh_obj("sackpile", [((bx - 9 + i * 0.6, 3.6 + (i % 3) * 0.5, (i // 6) * 0.4), (bx - 8.5 + i * 0.6, 4.1 + (i % 3) * 0.5, 0.4 + (i // 6) * 0.4)) for i in range(12)], mat_flat("sack", C(170, 150, 110)))
    mesh_obj("campcart", [((bx + 5, 3.4, 0.5), (bx + 8, 4.8, 1.2), 0)] + [((x - 0.4, y, 0.0), (x + 0.4, y + 0.1, 0.8), 1) for x in (bx + 5.6, bx + 7.4) for y in (3.3, 4.8)], [WOOD, BLACK])
    for (x, y) in ((bx - 3, 6), (bx + 9, 7)):
        mesh_obj("firebarrel", [((x - 0.3, y - 0.3, 0), (x + 0.3, y + 0.3, 0.8))], IRONB)
        fire(f"bar{x}", x, y, 0.8, n=3, s=0.6, energy=120)
    point((bx + 12, 3, 8.5), 400, (1, 0.9, 0.7), 1); point((bx - 2, -6, 12), 3500, (0.6, 0.7, 1.0), 10)

def glass_city_grand(gx):
    ground("glassground", CLEANSLAB, 150, gx, 40, -0.01)
    random.seed(7)
    towers = []
    for x in (-42, -33, -24, -15, 15, 24, 33, 42):
        for y in range(-4, 110, 11):
            if abs(x) == 15 and 22 <= y <= 38:
                continue
            h = random.uniform(10, 18) + abs(x) * 0.35 + y * 0.14
            towers.append((gx + x + random.uniform(-1, 1), y + random.uniform(-1, 1), random.uniform(5, 7), random.uniform(5, 7), h, random.random() < 0.35))
    for k in range(5):
        towers.append((gx - 18 + k * 9, 124, 7, 7, 42 + (k % 2) * 12, True))
    glass_bulk(towers)
    mesh_obj("boulevard", [{"lo": (gx - 6, -30, 0), "hi": (gx + 6, 135, 0.04), "tile": 1}], mat_tex("boul", 16, 16, None, 0.02, lambda x, y: C(255, 252, 240) if (x // 8 + y // 8) % 2 else C(226, 232, 236)))
    pts = [(int(gx + sx * 8), y, 4) for sx in (-1, 1) for y in range(-24, 130, 7) if not 24 <= y <= 36]
    forest(pts)
    fx, fy = gx, 30
    mesh_obj("basin", [((fx - 4.5, fy - 4.5, 0), (fx + 4.5, fy - 4.0, 0.6)), ((fx - 4.5, fy + 4.0, 0), (fx + 4.5, fy + 4.5, 0.6)),
                       ((fx - 4.5, fy - 4.5, 0), (fx - 4.0, fy + 4.5, 0.6)), ((fx + 4.0, fy - 4.5, 0), (fx + 4.5, fy + 4.5, 0.6)),
                       ((fx - 0.6, fy - 0.6, 0), (fx + 0.6, fy + 0.6, 2.0))], WHITE)
    mesh_obj("pool", [((fx - 4.0, fy - 4.0, 0), (fx + 4.0, fy + 4.0, 0.4))], WATER)
    jet = mesh_obj("jet", [((-0.35, -0.35, 0), (0.35, 0.35, 4.0))], FOUNT, None, (fx, fy, 2.0))
    for f in range(1, N + 1, 6):
        jet.scale = (1, 1, random.uniform(0.85, 1.15)); jet.keyframe_insert("scale", frame=f)
    point((gx, 30, 30), 9000, (0.85, 0.95, 1.0), 30); point((gx, 80, 40), 9000, (1.0, 0.9, 0.8), 30)
    random.seed()

def compartment(ox, oy):
    mesh_obj("cfloor", [{"lo": (ox - 2, oy - 2, -0.3), "hi": (ox + 2, oy + 2, 0), "tile": 1}], PLANK)
    mesh_obj("cwalls", [{"lo": (ox - 2.2, oy + 2, 0), "hi": (ox + 2.2, oy + 2.2, 3.2), "tile": 1},
                        {"lo": (ox - 2.2, oy - 2, 0), "hi": (ox - 2, oy + 2, 3.2), "tile": 1},
                        {"lo": (ox - 2.2, oy - 2.2, 3.0), "hi": (ox + 2.2, oy + 2.2, 3.3), "tile": 1}], PLANK)
    mesh_obj("cwin", [((ox + 2, oy - 2, 0), (ox + 2.2, oy + 2, 1.1)), ((ox + 2, oy - 2, 2.5), (ox + 2.2, oy + 2, 3.2)),
                      ((ox + 2, oy - 2, 1.1), (ox + 2.2, oy - 0.8, 2.5)), ((ox + 2, oy + 0.8, 1.1), (ox + 2.2, oy + 2, 2.5))], PLANK)
    mesh_obj("benches", [((ox - 2, oy - 1.9, 0), (ox + 2, oy - 1.1, 0.55)), ((ox - 2, oy - 2, 0.55), (ox + 2, oy - 1.8, 1.6)),
                         ((ox - 2, oy + 1.1, 0), (ox + 2, oy + 1.9, 0.55)), ((ox - 2, oy + 1.8, 0.55), (ox + 2, oy + 2, 1.6))], RED)
    point((ox, oy, 2.8), 90, (1, 0.8, 0.6), 0.8)
    pts = [(int(ox + 10 + random.uniform(0, 10)), int(oy + random.uniform(-30, 30)), random.randint(4, 6)) for _ in range(30)]
    bt, bl = [], []
    for (x, y, h) in pts:
        tree(bt, bl, x, y, h)
    tr = link(bpy.data.objects.new("passing", None))
    for o in (mesh_obj("ptr", [{"lo": a, "hi": b, "tile": 1} for a, b in bt], BARK), mesh_obj("plv", [{"lo": a, "hi": b, "tile": 1} for a, b in bl], LEAF)):
        o.parent = tr
    locs(tr, [(1, (0, 20, 0)), (N, (0, -20, 0))])
    ground("cgrass", GRASS, 60, ox + 30, oy, -0.6)

def steppe_grand():
    light_preset("dusk")
    ground("steppe", STEPPE, 260, 0, 60, -0.01)
    tracks(0, 260)
    poles = []
    for x in range(-150, 151, 12):
        poles += [((x - 0.1, -4.1, 0), (x + 0.1, -3.9, 6)), ((x - 0.1, -4.7, 5.4), (x + 0.1, -3.3, 5.55))]
    poles += [((-150, -4.62, 5.56), (150, -4.56, 5.62)), ((-150, -3.44, 5.56), (150, -3.38, 5.62))]
    mesh_obj("telegraph", poles, WOOD)
    rock, snow = [], []
    for (mx, my, r, h) in ((-90, 130, 42, 34), (-25, 155, 52, 46), (45, 138, 40, 32), (110, 152, 46, 40), (-160, 160, 40, 30), (170, 140, 36, 28)):
        for k in range(8):
            rr = r * (1 - k / 8); z0 = k * h / 8
            (snow if k >= 6 else rock).append({"lo": (mx - rr, my - rr * 0.6, z0), "hi": (mx + rr, my + rr * 0.6, z0 + h / 8), "tile": 2})
    mesh_obj("mountains", rock, ROCK); mesh_obj("snowcaps", snow, SNOW)
    yur = []
    for (x, y) in ((-46, 26), (-38, 32), (-52, 36)):
        yur += octo(x, y, 2.0, 0, 2.0) + octo(x, y, 1.3, 2.0, 2.7)
    mesh_obj("yurts", yur, FELT)
    tall_grass(400, (-70, 70, -20, 30))

def border_village(ox=0):
    light_preset("dawn")
    ground("mudg", MUD, 120, ox, 20, -0.01)
    mist()
    mesh_obj("road", [{"lo": (ox - 3.5, -40, -0.005), "hi": (ox + 3.5, 80, 0.012), "tile": 1}], ROADMUD)
    mesh_obj("puddles", [((ox + random.uniform(-3, 3) - 0.7, y - 0.5, 0.012), (ox + random.uniform(-3, 3) + 0.7, y + 0.5, 0.02)) for y in range(-14, 60, 5)] +
             [((ox + x - 0.8, y - 0.5, -0.005), (ox + x + 0.8, y + 0.5, 0.01)) for x, y in ((-2, -1), (1.5, 0.4), (3.5, -2), (-4, 2))], PUDDLE)
    for i, y in enumerate(range(9, 64, 9)):
        hut(ox - 9.5, y, face="+x", broken=i % 2 == 0, name=f"hutL{i}")
        hut(ox + 9.5, y + 4, face="-x", broken=i % 2 == 1, name=f"hutR{i}")
    fence = []
    for side in (-1, 1):
        for y in np.arange(-6, 60, 1.5):
            if random.random() < 0.25:
                continue
            fence.append(((ox + side * 5.6 - 0.07, y - 0.07, 0), (ox + side * 5.6 + 0.07, y + 0.07, random.uniform(0.6, 1.2))))
        fence += [((ox + side * 5.6 - 0.04, -6, 0.6), (ox + side * 5.6 + 0.04, 14, 0.68)), ((ox + side * 5.6 - 0.04, 24, 0.5), (ox + side * 5.6 + 0.04, 44, 0.58))]
    mesh_obj("brokenfence", fence, WOOD)
    for i, (x, y) in enumerate(((-15, 6), (14, 18), (-16, 30), (15, 44), (-13, 52), (16, 4))):
        bare_tree(ox + x, y, random.randint(4, 6), name=f"bare{i}")
    mesh_obj("wreck", [((ox + 6.4, 14, 0.3), (ox + 8.6, 15.4, 0.9), 0), ((ox + 6.6, 13.9, 0), (ox + 7.4, 14.0, 0.8), 1), ((ox + 8.0, 15.4, 0), (ox + 8.1, 16.2, 0.8), 1)], [WOOD, BLACK])
    # the border: a raised barrier, striped guard hut, flag and sign
    mesh_obj("barpost", [((ox - 4.3, 2.9, 0), (ox - 3.9, 3.3, 1.3))], mat_flat("postc", C(210, 30, 40)))
    mesh_obj("barrier", [((ox - 4.18, 3.02, 1.0), (ox - 4.02, 3.18, 6.0))], BARRIERV)
    mesh_obj("budka", [((ox + 3.6, 3.5, 0), (ox + 4.8, 4.7, 2.4), 0), ((ox + 3.5, 3.4, 2.4), (ox + 4.9, 4.8, 2.6), 1)], [BARRIER, mat_flat("budroof", C(60, 60, 60))])
    flag(ox + 6.2, 2.4, 5.2, PLF, name="plflag")
    mesh_obj("signb", [((ox - 7.2, 1.0, 0), (ox - 7.05, 1.1, 2.0), 0), ((ox - 5.15, 1.0, 0), (ox - 5.0, 1.1, 2.0), 0), ((ox - 7.4, 0.95, 1.5), (ox - 4.8, 1.0, 2.3), 1)], [WOOD, WHITE])
    text3d("signt", "POLSKA", (ox - 6.1, 0.93, 1.9), 0.32, mat_flat("redink2", C(200, 30, 40)))
    for i, (x, y) in enumerate(((ox - 5.5, 4.6), (ox + 5.6, 5.4), (ox - 2.5, 5.6), (ox - 6.5, 16), (ox + 6.8, 22), (ox + 2.0, 30))):
        p = poor(i); place(p, (x, y), (ox, 0)); idle(p, 1, N)

def castle_square(ox=0):
    light_preset("dusk")
    ground("sqcobble", COBBLE, 120, ox, 0)
    cx0, cx1, cy0, cy1 = ox - 32, ox + 22, 22, 34
    mesh_obj("castle", [{"lo": (cx0, cy0, 0), "hi": (cx1, cy1, 14), "tile": 6}], CASTLEF)
    mesh_obj("castle_roof", [{"lo": (cx0 - 0.3 + k * 0.6, cy0 - 0.3 + k * 0.9, 14 + k * 0.8), "hi": (cx1 + 0.3 - k * 0.6, cy1 + 0.3 - k * 0.9, 14.8 + k * 0.8), "tile": 1} for k in range(4)], COPPERD)
    tx = ox - 6
    mesh_obj("clocktower", [{"lo": (tx - 3, cy0 - 2, 0), "hi": (tx + 3, cy0 + 4, 24), "tile": 6}], CASTLEF)
    spire = [((tx - 3.2, cy0 - 2.2, 24), (tx + 3.2, cy0 + 4.2, 24.6))] + \
            [((tx - 2.4 + k * 0.45, cy0 - 1.4 + k * 0.45, 24.6 + k * 1.3), (tx + 2.4 - k * 0.45, cy0 + 3.4 - k * 0.45, 25.9 + k * 1.3)) for k in range(5)] + \
            [((tx - 0.15, cy0 + 0.85, 31), (tx + 0.15, cy0 + 1.15, 34.5))]
    mesh_obj("spire", spire, COPPERD)
    mesh_obj("clock", [((tx - 1.5, cy0 - 2.1, 18.4), (tx + 1.5, cy0 - 2.0, 21.4), 0), ((tx - 0.08, cy0 - 2.15, 19.9), (tx + 0.08, cy0 - 2.1, 21.0), 1),
                       ((tx - 0.08, cy0 - 2.15, 19.82), (tx + 0.9, cy0 - 2.1, 19.98), 1), ((tx - 1.3, cy0 - 2.08, 0), (tx + 1.3, cy0 - 2.0, 3.8), 1)],
             [mat_flat("clockface", C(250, 246, 230), emit=0.6), BLACK])
    zx, zy = ox - 5, 9
    mesh_obj("zygmunt", [((zx - 2, zy - 2, 0), (zx + 2, zy + 2, 0.6), 0), ((zx - 1.5, zy - 1.5, 0.6), (zx + 1.5, zy + 1.5, 4.2), 0), ((zx - 1.7, zy - 1.7, 4.2), (zx + 1.7, zy + 1.7, 4.6), 0),
                         ((zx - 0.6, zy - 0.6, 4.6), (zx + 0.6, zy + 0.6, 19), 1), ((zx - 0.9, zy - 0.9, 19), (zx + 0.9, zy + 0.9, 19.6), 0),
                         ((zx - 0.35, zy - 0.25, 19.6), (zx + 0.35, zy + 0.25, 21.2), 2), ((zx - 0.22, zy - 0.22, 21.2), (zx + 0.22, zy + 0.22, 21.7), 2),
                         ((zx + 0.45, zy - 0.05, 20.4), (zx + 0.55, zy + 0.05, 23.0), 2), ((zx + 0.2, zy - 0.05, 22.3), (zx + 0.8, zy + 0.05, 22.45), 2),
                         ((zx - 0.75, zy - 0.05, 19.9), (zx - 0.65, zy + 0.05, 21.0), 2)], [STONEW, GRANITE, BRONZE])
    random.seed(31)
    for side, (x0, x1) in ((-1, (ox - 46, ox - 33)), (1, (ox + 23, ox + 36))):
        for y in range(-40, 20, 6):
            h = random.choice([12, 15, 15, 18])
            mesh_obj("kamS", [{"lo": (x0, y, 0), "hi": (x1, y + 5.9, h), "tile": 6}], random.choice(TENF))
            mesh_obj("kamR", [{"lo": (x0 + k * 0.6, y + 0.1, h + k * 0.7), "hi": (x1 - k * 0.6, y + 5.8, h + 0.7 + k * 0.7), "tile": 1} for k in range(4)], ROOF)
    for (lx, ly) in ((ox - 10, 2), (ox + 6, 2), (ox - 10, 16), (ox + 4, 14), (ox + 10, -4), (ox - 18, -4)):
        mesh_obj("sqlamp", [((lx - 0.08, ly - 0.08, 0), (lx + 0.08, ly + 0.08, 3.4), 0), ((lx - 0.22, ly - 0.22, 3.4), (lx + 0.22, ly + 0.22, 3.85), 1)], [BLACK, CANDLE])
        point((lx, ly, 3.6), 90, (1.0, 0.75, 0.45), 0.3)
    random.seed()

def battlefield(ox=0):
    light_preset("dusk")
    ground("bf", MUDGRASS, 170, ox, 30, -0.01)
    mesh_obj("bftrench", [((ox - 30, -6, 0), (ox + 30, -4.6, 0.6)), ((ox - 30, 23.5, 0), (ox + 30, 25.0, 0.6))], MUD)
    mesh_obj("bfbags", [((ox + x, y, 0.6), (ox + x + 0.9, y + 0.5, 0.95)) for x in np.arange(-30, 30, 1.0) for y in (-4.8, 23.2)], SANDBAG)
    mesh_obj("river", [{"lo": (ox - 200, 46, -0.3), "hi": (ox + 200, 60, 0.04), "tile": 3}], WATER)
    forest([(int(ox + random.uniform(-90, 90)), int(random.uniform(64, 100)), random.randint(5, 8)) for _ in range(90)])
    for i in range(14):
        rubble(ox + random.uniform(-26, 26), random.uniform(4, 20), 1.0, name=f"bfcrat{i}")
    mesh_obj("bfwire", [((ox + x - 0.05, 19, 0), (ox + x + 0.05, 19.1, 1.0)) for x in range(-28, 29, 2)] + [((ox - 28, 19, 0.7), (ox + 28, 19.05, 0.75))], IRONB)
    muzzles = [cannon(ox + x, -9, 1, name=f"plcan{i}") for i, x in enumerate((-12, 12))] + [cannon(ox + x, 29, -1, name=f"rucan{i}") for i, x in enumerate((-8, 0, 8))]
    for k, m in enumerate(muzzles):
        for j in range(3):
            flash(f"canfl{k}_{j}", m, 8 + k * 9 + j * 40, 1.4)
    smoke_column("bfsm", ox - 6, 12, 1, every=12, size=2.0, rise=9); smoke_column("bfsm2", ox + 7, 15, 1, every=12, size=2.0, rise=9)
    smoke_column("bfsm3", ox - 16, 26, 1, every=14, size=2.4, rise=10)

def nawloc_estate(ox=0):
    dworek(ox, 8, mode="dusk")
    ground("estate", GRASS, 170, ox, 20, -0.03)
    random.seed(17)
    forest([(ox + sx, y, random.randint(5, 7)) for sx in (-5, 4) for y in range(-50, -6, 4)])
    mesh_obj("alleypath", [{"lo": (ox - 1.8, -56, 0), "hi": (ox + 1.8, -2.4, 0.03), "tile": 1}], GRAVEL)
    mesh_obj("pond", [{"lo": (ox + 15, -16, -0.2), "hi": (ox + 28, -4, 0.04), "tile": 2}], WATER)
    tall_grass(80, (ox + 14, ox + 29, -17, -15))
    mesh_obj("stable", [{"lo": (ox - 28, -2, 0), "hi": (ox - 17, 6, 3.6), "tile": 1}], PLANK)
    mesh_obj("stableroof", [{"lo": (ox - 28.4 + 0.1 * k, -2.4 + 0.6 * k, 3.6 + 0.45 * k), "hi": (ox - 16.6 - 0.1 * k, 6.4 - 0.6 * k, 4.05 + 0.45 * k), "tile": 1} for k in range(7)], ROOF)
    for i, (x0, y0) in enumerate(((32, -46), (32, -14), (32, 18), (-72, -46), (-72, -14), (-72, 18), (-20, 40), (16, 40))):
        mesh_obj(f"field{i}", [{"lo": (ox + x0, y0, -0.02), "hi": (ox + x0 + 36, y0 + 28, 0.14), "tile": 1}], WHEAT if i % 2 == 0 else GREENF)
    for i in range(5):
        hut(ox + 60 + i * 8, 76, face="-y", broken=i % 2 == 0, name=f"vhut{i}")
    random.seed()

def belweder_grand(x, name="belweder"):
    ground("belpark", GRASS, 40, x + 10, 0, 0.01)
    mesh_obj(name + "_body", [{"lo": (x, -10, 0), "hi": (x + 12, 10, 10), "tile": 5},
                              {"lo": (x + 2, -22, 0), "hi": (x + 12, -10, 8), "tile": 5}, {"lo": (x + 2, 10, 0), "hi": (x + 12, 22, 8), "tile": 5}], BELF)
    roof = [((x - 0.3 + k * 0.5, -10.3 + k * 0.5, 10 + k * 0.6), (x + 12.3 - k * 0.5, 10.3 - k * 0.5, 10.6 + k * 0.6)) for k in range(3)]
    roof += [((x + 1.7 + k * 0.5, y0 - 0.3 + k * 0.4, 8 + k * 0.5), (x + 12.3 - k * 0.5, y1 + 0.3 - k * 0.4, 8.5 + k * 0.5)) for k in range(3) for y0, y1 in ((-22, -10), (10, 22))]
    mesh_obj(name + "_roof", roof, COPPERD)
    port = [((x - 3.2, -4.8, 7.6), (x, 4.8, 8.6))] + [((x - 3.0, y - 0.32, 0), (x - 2.36, y + 0.32, 7.6)) for y in (-4.0, -2.4, -0.8, 0.8, 2.4, 4.0)]
    port += [((x - 3.3 + 0.0, -4.6 + k * 0.9, 8.6 + k * 0.5), (x - 0.2, 4.6 - k * 0.9, 9.1 + k * 0.5)) for k in range(5)]
    port += [((x - 4.6 - k * 0.5, -5.5, k * 0.25), (x, 5.5, 0.25 + k * 0.25)) for k in range(3)]
    mesh_obj(name + "_portico", port, STONEW)
    flag(x + 6, 0, 15.5, PLF, name=name + "_flag")
    text3d(name + "_t", "BELWEDER", (x - 3.35, 0, 8.1), 0.62, mat_emit("beltxt", (1, 0.85, 0.3), 1.5), rot=FACE_NX)
    fence = [((x - 12, y - 0.06, 0), (x - 11.88, y + 0.06, 1.8)) for y in np.arange(-34, 34.1, 1.0) if abs(y) > 6.5]
    fence += [((x - 12, -34, 1.5), (x - 11.9, -6.5, 1.6)), ((x - 12, 6.5, 1.5), (x - 11.9, 34, 1.6))]
    fence += [((x - 12.4, sy * 6.5 - 0.6, 0), (x - 11.2, sy * 6.5 + 0.6, 3.2)) for sy in (-1, 1)]
    mesh_obj(name + "_fence", fence, BLACK)
    forest([(int(x + random.uniform(-6, 30)), int(sy * random.uniform(26, 40)), random.randint(5, 7)) for sy in (-1, 1) for _ in range(14)])
    point((x - 6, 0, 6), 1500, (1, 0.85, 0.65), 4)

# ===================================================================== cast
def cezary(name="Cezary", young=False, outfit="greysuit", soldier=False):
    c = make_char(name, "khaki" if soldier else outfit, (0, 0, 0), 0, hair=C(60, 40, 26), eye=C(60, 110, 190), tag="Cezary")
    if soldier:
        cap(c, C(100, 100, 66))
    if young:
        c.root.scale = (0.85, 0.85, 0.85)
    return c
def ojciec(name="Ojciec", worn=False):
    return make_char(name, "rags" if worn else "uniform", (0, 0, 0), 0, hair=C(150, 150, 150), eye=C(70, 90, 120), beard=C(150, 150, 150), tag="Ojciec")
def matka(name="Matka", worn=False):
    c = make_char(name, "rags" if worn else "gown", (0, 0, 0), 0, hair=C(70, 46, 30), eye=C(70, 110, 80), long_hair=True, tag="Matka")
    long_skirt(c, C(110, 100, 86) if worn else C(196, 168, 222))
    return c
def gajowiec(name="Gajowiec"):
    return make_char(name, "suit", (0, 0, 0), 0, hair=C(190, 190, 190), eye=C(80, 80, 80), glasses=True, tag="Gajowiec")
def hipolit(name="Hipolit", soldier=False):
    c = make_char(name, "khaki" if soldier else "lightsuit", (0, 0, 0), 0, hair=C(210, 170, 90), eye=C(70, 120, 200), tag="Hipolit")
    mustache(c, C(210, 170, 90))
    if soldier:
        cap(c, C(100, 100, 66))
    return c
def karusia(name="Karusia"):
    c = make_char(name, "whitedress", (0, 0, 0), 0, hair=C(230, 200, 130), eye=C(70, 120, 200), long_hair=True, tag="Karusia")
    long_skirt(c, C(245, 245, 240)); return c
def laura(name="Laura"):
    c = make_char(name, "lauragown", (0, 0, 0), 0, hair=C(40, 28, 22), eye=C(60, 60, 60), long_hair=True, tag="Laura")
    long_skirt(c, C(120, 40, 110)); return c
def wanda(name="Wanda"):
    c = make_char(name, "wandadress", (0, 0, 0), 0, hair=C(20, 18, 18), eye=C(60, 60, 60), long_hair=True, tag="Wanda")
    long_skirt(c, C(40, 40, 50)); return c
def lulek(name="Lulek"):
    c = make_char(name, "worker", (0, 0, 0), 0, hair=C(30, 24, 20), eye=C(60, 60, 60), tag="Lulek")
    cap(c, C(150, 20, 20)); armband_red(c); return c
def worker(i):
    c = make_char(f"Robotnik{i}", "worker", (0, 0, 0), 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(140, 100, 60)]))
    cap(c, random.choice([C(60, 60, 64), C(80, 70, 60), C(150, 20, 20)])); armband_red(c); return c
def noble_s(i):
    return make_char(f"Szlachcic{i}", random.choice(["suit", "richsuit", "lightsuit"]), (0, 0, 0), 0,
                     hair=random.choice([C(60, 40, 26), C(150, 150, 150), C(200, 160, 90)]), beard=random.choice([None, C(120, 100, 80)]))
def poor(i):
    return make_char(f"Chlop{i}", "rags", (0, 0, 0), 0, hair=random.choice([C(90, 70, 50), C(60, 40, 26), C(170, 160, 150)]), sleepy=True)
def soldier(i):
    c = make_char(f"Zolnierz{i}", "khaki", (0, 0, 0), 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20)]))
    cap(c, C(100, 100, 66)); rifle(c); return c
def bolshevik(i):
    c = make_char(f"Bolszewik{i}", "greatcoat", (0, 0, 0), 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20)]))
    cap(c, C(112, 100, 76)); rifle(c)
    mesh_obj(c.name + "_star", [((-0.07, -0.31, 0.52), (0.07, -0.29, 0.64))], REDF, c.head)
    return c

def march(chars, rows, x0, x1, f0, f1, y0=0.0, gap=1.1, period=14):
    """columns of marchers walking +x"""
    for i, c in enumerate(chars):
        r, k = divmod(i, rows)
        y = y0 + (k - (rows - 1) / 2) * gap
        dx = -r * 1.3
        c.root.location = (x0 + dx, y, 0)
        move(c, [(f0, (x0 + dx, y)), (f1, (x1 + dx, y))], period=period)

def march_scene(ox=0, n=36):
    warsaw_street("dusk", ox, 0, length=34); no_shop_sign()
    belweder_grand(ox + 50)
    ws = [worker(i) for i in range(n)]
    for i in range(0, n, 5):
        carried_flag(ws[i]); arm_fwd(ws[i].armR, [(1, 0.5)])
    return ws

def debate_room():
    room(0, 0, 10, 8, 4.2, WALLPAPER, PARQUET, back_window=True, lights=True)
    bookshelf(-3.2, 3.4, 2.5)
    g = gajowiec(); place(g, (-1.6, 1.6), (0, 0.4)); idle(g, 1, N)
    lu = lulek(); place(lu, (1.6, 1.6), (0, 0.4)); idle(lu, 1, N)
    mesh_obj("chair", [((-0.3, 0.1, 0.42), (0.3, 0.7, 0.52)), ((-0.3, 0.6, 0.52), (0.3, 0.7, 1.2))], WOOD)
    c = cezary(); place(c, (0.0, 0.4), (0, -10)); seated(c); idle(c, 1, N)
    return g, lu, c

# ===================================================================== shots
def shot1():   # title: from above the Caspian towards Baku and its oil hills
    baku_city(0)
    cam([(1, (-8.0, -72.0, 22.0), (0.0, 12.0, 5.0)), (N, (-5.0, -63.0, 19.0), (0.0, 12.0, 5.0))])

def shot2():   # he grows up in Baku, in a wealthy Polish family
    baku_city(0)
    ftext("baku", "BAKU", (17, 0.0, 5.6), 1.4, (1, 0.85, 0.3), 8, rot=FACE_NX)
    ox = 400
    rich_room(ox)
    o = ojciec(); place(o, (ox - 1.0, 1.6), (ox, -10)); idle(o, 1, N)
    m = matka(); place(m, (ox + 1.0, 1.6), (ox, -10)); idle(m, 1, N)
    c = cezary("CezaryB", young=True); place(c, (ox, 1.2), (ox, -10)); idle(c, 1, N)
    k1 = PF(1)
    arm_fwd(o.armR, [(k1 + 6, 0), (k1 + 12, 1.0)]); ky(o.armR, k1 + 12, -0.6)      # hand on the boy's shoulder
    ftext("bogaci", "ZAMOŻNA RODZINA", (ox, 2.4, 3.2), 0.32, (1, 0.85, 0.3), k1 + 10)
    cuts([(0, (-12.0, -2.5, 2.4), (17.0, 0.0, 4.6), (-16.0, -8.0, 18.0), (14.0, 34.0, 6.0)),
          (1, (ox + 0.2, -3.6, 2.1), (ox, 1.4, 1.75), (ox + 0.1, -3.2, 2.1), (ox, 1.4, 1.75))])

def shot3():   # the revolution breaks out; the boy joins the Bolsheviks with enthusiasm
    baku_city(0)
    ws = [worker(i) for i in range(24)]
    for i in (0, 3, 5, 9, 14, 18, 21):
        carried_flag(ws[i]); arm_fwd(ws[i].armR, [(1, 0.5)])
    march(ws, 4, -8, 14, 1, N + 20, y0=3.2)
    c = cezary(young=True); place(c, (0.0, 0.5), (0, -10)); idle(c, 1, N)
    j = round(N * 0.42)
    face(c, 8, (-4, 2.6), turn=4); face(c, j - 6, (0, -10), turn=4)
    fl = carried_flag(c); hide(fl, [(1, True), (j, False)]); hide(bpy.data.objects[c.name + "_fpole"], [(1, True), (j, False)])
    jump_joy(c, j + 2, N)
    sparkles("joy", (0, 0.5, 2.4), j + 4, n=14, col=C(255, 200, 80))
    ftext("rew", "REWOLUCJA!", (0, 5.4, 4.6), 0.6, (1, 0.25, 0.2), 10)
    cuts([(0, (7.0, -4.5, 11.0), (-5.0, 3.0, 0.0), (4.0, -4.5, 10.0), (-2.0, 3.0, 0.0)),
          (0.42, (0.4, -2.6, 1.8), (0.0, 0.6, 2.0), (0.3, -2.2, 1.8), (0.0, 0.6, 2.0))])

def shot4():   # his father fights at the front; his mother dies, worn out by forced labour
    ox = 60
    front_line(ox)
    random.seed(4)
    for i, x in enumerate((-12, -8, -4, 4, 8, 12, -17, 17)):
        s = soldier(20 + i); place(s, (ox + x, 1.1), (ox + x, 10)); idle(s, 1, N); arm_fwd(s.armR, [(1, 1.4)]); arm_fwd(s.armL, [(1, 1.3)])
        for k in range(3):
            flash(f"smz{i}_{k}", (ox + x + 0.2, 2.6, 1.6), 6 + i * 4 + k * 30, 0.3)
    o = ojciec(); place(o, (ox, 1.1), (ox, 10)); idle(o, 1, N); rifle(o); arm_fwd(o.armR, [(1, 1.4)]); arm_fwd(o.armL, [(1, 1.3)])
    for k in range(4):
        flash(f"mz{k}", (ox + 0.2, 2.6, 1.6), 40 + k * 7, 0.3)
    for k in range(10):
        flash(f"far{k}", (ox + random.uniform(-25, 25), random.uniform(18, 34), random.uniform(0.5, 3.5)), 4 + k * 7, 1.6)
    point((ox, -2, 3), 60, (0.6, 0.7, 1.0), 2); point((ox + 0.8, -0.6, 2.4), 160, (1, 0.8, 0.6), 1.0)
    point((ox, -8, 12), 12000, (0.55, 0.65, 1.0), 14)
    ftext("front", "FRONT", (ox, 3.4, 3.2), 0.5, (0.9, 0.8, 0.6), 8, PF(1) - 4)
    # B: the forced-labour camp, the mother among the workers (gentle, symbolic)
    bx = 160
    labour_camp(bx)
    mesh_obj("sacks", [((bx + 1.6 + i * 0.6, 2.0, 0), (bx + 2.1 + i * 0.6, 2.5, 0.5 + 0.1 * (i % 2))) for i in range(4)], mat_flat("sack", C(170, 150, 110)))
    for i in range(6):
        p = poor(30 + i); y = 5.0 + (i % 3) * 1.2; xs = bx - 9 + (i // 3) * 4 + (i % 3) * 1.3
        p.root.location = (xs, y, 0)
        mesh_obj(f"wsack{i}", [((-0.3, -0.25, -0.25), (0.3, 0.25, 0.25))], mat_flat("sack2", C(170, 150, 110)), p.root, (0, -0.5, 1.2))
        arm_fwd(p.armL, [(1, 1.2)]); arm_fwd(p.armR, [(1, 1.2)])
        move(p, [(1, (xs, y)), (N, (xs + 9, y))], period=18, arms=False)
    gd = make_char("Straznik", "greatcoat", (0, 0, 0), 0, hair=C(30, 24, 20)); cap(gd, C(112, 100, 76)); rifle(gd)
    place(gd, (bx + 6.5, -0.6), (bx, 4)); idle(gd, 1, N); arm_fwd(gd.armR, [(1, 0.6)])
    k1 = PF(1)
    def mum(name):
        m = matka(name, worn=True); place(m, (bx, 1.0), (bx + 1.6, 1.0)); idle(m, 1, N)
        sack = mesh_obj(name + "_sack", [((-0.3, -0.25, -0.25), (0.3, 0.25, 0.25))], mat_flat("sack2", C(170, 150, 110)), m.root, (0, -0.5, 1.2))
        arm_fwd(m.armL, [(1, 1.2)]); arm_fwd(m.armR, [(1, 1.2)])
        sway(m, k1, N, amp=0.12, period=20)
        kneel(m, k1 + 30); kx(m.head, k1 + 24, 0); kx(m.head, k1 + 34, 0.45)
        hide(sack, [(1, False), (k1 + 30, True)])
        return m
    m = mum("Matka"); mg = mum("MatkaG")
    ghost_swap(m, mg, N - 24, N - 2)
    ftext("praca", "PRZYMUSOWA PRACA", (bx, 8.0, 4.6), 0.6, (1.0, 0.85, 0.6), k1 + 2)
    random.seed()
    cuts([(0, (ox - 8.0, -13.0, 8.5), (ox + 2.0, 8.0, 0.0), (ox - 3.0, -12.0, 7.5), (ox + 2.0, 8.0, 0.0)),
          (0.265, (ox + 1.4, -3.4, 1.8), (ox + 0.2, 1.4, 1.75), (ox + 1.2, -3.0, 1.8), (ox + 0.2, 1.4, 1.75)),
          (1, (bx - 9.0, -14.0, 7.5), (bx, 5.0, 0.8), (bx - 5.0, -12.0, 6.5), (bx, 5.0, 0.8)),
          (0.72, (bx - 0.6, -3.0, 1.8), (bx + 0.2, 1.2, 1.5), (bx - 0.5, -2.6, 1.8), (bx + 0.2, 1.2, 1.4))])

def shot5():   # Cezary sees the massacre of the Armenians, and the city is destroyed (fire and smoke only)
    baku_city(0, mode="night", fires=True)
    for i, (x, y) in enumerate(((-4, 5.6), (3, 5.6), (7, 5.6), (-8, 5.6))):
        fire(f"f{i}", x, y, 0.2, n=5, s=1.4)
    smoke_column("sm", 1, 7, 4, every=10, size=1.6)
    for i in range(6):
        r = townsfolk(500 + i); y = random.uniform(1.8, 3.4); r.root.location = (-8 - i * 1.5, y, 0)
        move(r, [(1 + i * 4, (-8 - i * 1.5, y)), (40 + i * 6, (10, y))], period=8, swing=0.8)
    c = cezary(young=True); place(c, (0.0, 0.4), (0, -10)); idle(c, 1, N)
    hands_to_face(c, 14)
    ftext("rzez", "RZEŹ ORMIAN", (0, 3.4, 3.6), 0.42, (0.9, 0.2, 0.15), 8, 30)
    point((0, 2, 3), 160, (1, 0.35, 0.15), 3)
    # B: the destroyed street further down
    for i in range(9):
        rubble(26 + random.uniform(-9, 9), random.uniform(-3, 4), random.uniform(0.9, 1.6), name=f"rub{i}")
    for i, (x, y) in enumerate(((20, 5.4), (26, 5.4), (31, 5.4), (24, 1), (29, 3))):
        fire(f"fb{i}", x, y, 0.2, n=6, s=1.6, energy=260)
    smoke_column("smb", 23, 6, 5, every=7, size=2.0, rise=7); smoke_column("smc", 30, 6, 5, every=9, size=2.0, rise=7)
    cuts([(0, (0.0, -4.0, 2.0), (0.0, 1.6, 2.2), (0.0, -3.6, 2.0), (0.0, 1.6, 2.2)),
          (0.30, (-34.0, -60.0, 30.0), (0.0, 18.0, 0.0), (-20.0, -62.0, 27.0), (6.0, 18.0, 0.0)),
          (1, (20.0, -4.5, 2.6), (26.0, 3.0, 2.6), (24.0, -4.5, 7.0), (28.0, 3.0, 2.0))])

def shot6():   # his father returns and tells him about Poland and the 'glass houses'
    baku_city(0, mode="dusk")
    for i in range(4):
        rubble(random.uniform(-7, 7), random.uniform(3, 5), 1.0, name=f"rub{i}")
    fire("camp", 0.0, 0.2, 0.0, n=4, s=0.8, energy=150)
    mesh_obj("logs", [((-0.5, 0.08, 0), (0.5, 0.32, 0.2)), ((-0.12, -0.3, 0), (0.12, 0.7, 0.22))], WOOD)
    c = cezary(); place(c, (0.9, 0.6), (-3, 0.6)); idle(c, 1, N)
    o = ojciec(worn=True); o.root.location = (-6.0, 0.6, 0)
    move(o, [(1, (-6.0, 0.6)), (34, (-0.6, 0.6))], period=14)
    face(c, 6, (-6, 0.6), turn=4)
    arm_fwd(o.armL, [(34, 0), (40, 1.3), (60, 1.3), (66, 0)]); arm_fwd(o.armR, [(34, 0), (40, 1.3), (60, 1.3), (66, 0)])     # embrace
    arm_fwd(c.armL, [(34, 0), (40, 1.3), (60, 1.3), (66, 0)]); arm_fwd(c.armR, [(34, 0), (40, 1.3), (60, 1.3), (66, 0)])
    nod_talk(o, 66, N)
    k4 = PF(4)
    for ch, xy in ((o, (-0.9, 0.5)), (c, (0.9, 0.5))):
        locs(ch.root, [(k4 - 8, (xy[0], xy[1], 0)), (k4 - 6, (xy[0], xy[1], -0.15))])
        kx(ch.legL, k4 - 8, 0); kx(ch.legR, k4 - 8, 0); kx(ch.legL, k4 - 6, -1.5); kx(ch.legR, k4 - 6, -1.5)
    face(o, k4 - 6, (0.0, -1.0)); face(c, k4 - 6, (0.0, -1.0))
    mesh_obj("stones", [((-1.2, 0.3, 0), (-0.6, 0.8, 0.4)), ((0.6, 0.3, 0), (1.2, 0.8, 0.4))], STONE)
    sparkles("dream", (0.9, 0.5, 2.3), k4 + 4, n=12, col=C(160, 230, 255))
    ftext("rzekomo", "RZEKOMO...", (0, 1.2, 2.9), 0.3, (1, 0.85, 0.3), k4 + 10)
    # B: the dream - a whole Poland of glass houses
    gx = 600
    glass_city_grand(gx)
    ftext("szklane", "SZKLANE DOMY", (gx, 36.0, 26.0), 3.2, (1, 0.7, 0.15), PF(1) + 4)
    wide_sparkles("clean", (gx - 30, gx + 30, 0, 70, 2, 20), PF(1), n=60)
    sparkles("cleanb", (gx, 22, 2.0), PF(3), n=24, col=C(220, 250, 255))
    cuts([(0, (0.4, -4.6, 1.9), (-0.6, 0.8, 1.7), (0.2, -4.0, 1.9), (-0.3, 0.8, 1.7)),
          (1, (gx - 26.0, -36.0, 34.0), (gx, 40.0, 8.0), (gx + 8.0, -16.0, 24.0), (gx, 48.0, 10.0)),
          (3, (gx + 3.0, 10.0, 2.2), (gx, 30.0, 5.5), (gx + 2.0, 16.0, 2.4), (gx, 34.0, 6.5)),
          (4, (0.0, -3.6, 1.6), (0.0, 0.6, 1.5), (0.0, -3.2, 1.6), (0.0, 0.6, 1.5))])

def shot7():   # they set off for Poland together, but the father dies on the way (symbolic)
    steppe_grand()
    tr, puffs = train("pociag", (24, 0, 0), cars=4)
    locs(tr, [(1, (24, 0, 0)), (N, (-2, 0, 0))])
    steam(puffs, 1, N)
    ox = 300
    compartment(ox, 0)
    o = ojciec("OjciecK", worn=True); og = ojciec("OjciecKG", worn=True)
    for ch in (o, og):
        place(ch, (ox - 1.6, 1.45), (ox - 1.6, -10)); lie(ch, 1); klz(ch.root, 1, 0.85); idle(ch, 1, N)
    ghost_swap(o, og, N - 20, N)
    for ch in (o, og):
        if ch.tag:
            hide(ch.tag, [(1, True)])
    c = cezary("CezaryK"); place(c, (ox + 1.2, 1.5), (ox + 1.2, -1.5)); seated(c); idle(c, 1, N)
    hands_to_face(c, round(N * 0.6))
    point((ox, 0, 2.6), 40, (1, 0.8, 0.6), 0.6)
    cuts([(0, (22.0, -42.0, 18.0), (36.0, 0.0, 1.5), (8.0, -40.0, 16.0), (24.0, 0.0, 1.5)),
          (0.45, (ox + 0.3, -4.2, 2.9), (ox, 0.8, 1.0), (ox + 0.2, -3.7, 2.8), (ox, 0.8, 1.0))])

def shot8():   # at the border Cezary sees only poverty and mud
    border_village(0)
    c = cezary(); c.root.location = (0.4, -3.5, 0); bag(c)
    move(c, [(1, (0.4, -3.5)), (40, (0.0, 1.0))], period=14)
    face(c, 42, (-6, 5), turn=6); face(c, 58, (6, 5), turn=6)
    ftext("nedza", "NĘDZA I BŁOTO", (0, 4.4, 3.4), 0.5, (1.0, 0.85, 0.6), 30)
    cam([(1, (1.0, -21.0, 13.0), (0.0, 14.0, 0.0)), (40, (0.6, -7.5, 3.0), (0.0, 3.0, 1.5)), (N, (0.4, -5.6, 2.4), (0.0, 2.0, 1.7))])

def shot9():   # there are no glass houses
    border_village(0)
    c = cezary(); place(c, (0.0, 1.0), (0, -10)); idle(c, 1, N); bag(c)
    hands_to_face(c, 20)
    piv = link(bpy.data.objects.new("dreamhouse", None)); piv.location = (0, 3.6, 0)
    glass_tower(0, 3.6, 2.2, 1.6, 3.6, name="dh")
    for o in [bpy.data.objects["dh_g"], bpy.data.objects["dh_e"]]:
        o.parent = piv
        o.location = (0, -3.6, 0)
    piv.scale = (1, 1, 1); piv.keyframe_insert("scale", frame=1); piv.keyframe_insert("scale", frame=14)
    piv.scale = (1.2, 1.2, 0.0); piv.keyframe_insert("scale", frame=24)
    sparkles("shatter", (0, 3.6, 1.0), 16, n=20, col=C(200, 240, 255))
    ftext("brak", "X", (0, 3.0, 2.0), 1.6, (1, 0.2, 0.2), 22)
    cam([(1, (0.3, -3.6, 1.9), (0.0, 1.6, 2.0)), (N, (0.3, -3.2, 1.9), (0.0, 1.6, 2.0))])

def shot10():  # in Warsaw he meets Szymon Gajowiec, his mother's friend
    castle_square(0)
    random.seed(5)
    for i in range(10):
        y = random.choice([-12, -9, -6, 5, 7, 12, 15]) + random.uniform(-1, 1)
        x0 = random.uniform(-26, -12) if i % 2 else random.uniform(10, 18)
        x1 = x0 + (16 if i % 2 else -16)
        p = townsperson(700 + i, (x0, y, 0)); move(p, [(1, (x0, y)), (N, (x1, y))], period=14)
    random.seed()
    g = gajowiec(); place(g, (0.8, 1.4), (-0.8, 1.4)); idle(g, 1, N)
    c = cezary(); c.root.location = (-6.0, 0.8, 0)
    move(c, [(1, (-6.0, 0.8)), (52, (-0.8, 1.4))], period=14); face(c, 53, (0.8, 1.4), turn=4)
    arm_fwd(c.armR, [(56, 0), (62, 1.4), (78, 1.4), (82, 0)]); arm_fwd(g.armL, [(56, 0), (62, 1.4), (78, 1.4), (82, 0)])
    ftext("wwa", "WARSZAWA", (5.0, 21.8, 10.5), 1.6, (1, 0.85, 0.3), 6)
    k1 = PF(1)
    hand_on_heart(g, k1)
    ftext("przyj", "PRZYJACIEL MATKI", (0.8, 2.2, 3.1), 0.26, (1, 0.7, 0.85), k1 + 6)
    cuts([(0, (-12.0, -44.0, 27.0), (-2.0, 14.0, 7.0), (-6.0, -30.0, 15.0), (-1.0, 10.0, 4.0)),
          (0.37, (0.0, -5.2, 2.4), (0.0, 1.4, 2.8), (0.0, -4.6, 2.4), (0.0, 1.4, 2.8)),
          (1, (0.4, -2.8, 2.0), (0.4, 1.4, 1.9), (0.4, -2.5, 2.0), (0.4, 1.4, 1.9))])

def shot11():  # he fights in the Polish-Bolshevik war and befriends Hipolit Wielosławski
    battlefield(0)
    random.seed(12)
    c = cezary(soldier=True); rifle(c)
    sol = [c] + [soldier(i) for i in range(5)]
    for i, s in enumerate(sol):
        x = -2.4 + i * 1.0; y0 = -2.0 + (i % 2) * 0.6
        s.root.location = (x, y0, 0)
        move(s, [(1, (x, y0)), (PF(1) + 10, (x, y0 + 5.5))], period=10, swing=0.8)
        arm_fwd(s.armR, [(1, 1.0)])
    for i in range(12):
        x = random.choice([-1, 1]) * random.uniform(5, 18); y0 = random.uniform(-3.5, -1.0)
        s = soldier(10 + i); s.root.location = (x, y0, 0)
        move(s, [(1, (x, y0)), (PF(1) + 10, (x, y0 + 5.5))], period=10, swing=0.8); arm_fwd(s.armR, [(1, 1.0)])
    for k, x in enumerate((3.6, -9.0, 11.0)):
        pf = soldier(40 + k); pf.root.location = (x, -2.6, 0); carried_flag(pf, PLF)
        move(pf, [(1, (x, -2.6)), (PF(1) + 10, (x, 2.6))], period=10, swing=0.8)
    for i in range(12):
        x = -13 + i * 2.4; b = bolshevik(i); place(b, (x, 22.2), (x, 0)); idle(b, 1, N); arm_fwd(b.armR, [(1, 1.3)]); arm_fwd(b.armL, [(1, 1.2)])
        for k in range(2):
            flash(f"bfl{i}_{k}", (x, 21.0, 1.6), 5 + i * 3 + k * 26, 0.35)
    for i in range(3):
        flag(-8 + i * 8, 26.5, 4.5, REDF, name=f"rf{i}")
    random.seed()
    ftext("rok", "1920", (0, 8, 5.0), 1.1, (1, 0.85, 0.3), 6, PF(1) - 4)
    # B: friendship by the campfire, far from the front
    ox = 300
    mudland(ox, mode="night")
    fire("camp", ox, 0.4, 0.0, n=4, s=0.8, energy=170)
    c2 = cezary("CezaryB", soldier=True); place(c2, (ox - 0.8, 1.2), (ox + 0.8, 1.2)); idle(c2, 1, N)
    h = hipolit(soldier=True); place(h, (ox + 0.8, 1.2), (ox - 0.8, 1.2)); idle(h, 1, N)
    k1 = PF(1)
    arm_fwd(c2.armR, [(k1 + 6, 0), (k1 + 12, 1.4), (k1 + 30, 1.4), (k1 + 34, 0)]); arm_fwd(h.armL, [(k1 + 6, 0), (k1 + 12, 1.4), (k1 + 30, 1.4), (k1 + 34, 0)])
    laugh(h, k1 + 36, N); laugh(c2, k1 + 40, N)
    pop_heart("friend", c2.root, k1 + 40, z=3.0)
    cuts([(0, (-20.0, -32.0, 17.0), (0.0, 14.0, 0.0), (-10.0, -30.0, 15.0), (4.0, 16.0, 0.0)),
          (0.27, (0.0, -6.5, 2.2), (0.0, 2.0, 1.8), (0.0, -5.5, 2.2), (0.0, 4.0, 1.8)),
          (1, (ox + 0.2, -2.8, 1.9), (ox, 1.2, 1.8), (ox + 0.1, -2.4, 1.9), (ox, 1.2, 1.8))])

def shot12():  # Hipolit takes him to the family manor in Nawłoć - the nobles feast while the peasants live in poverty
    nawloc_estate(0)
    h = hipolit(); c = cezary()
    h.root.location = (-0.7, -5.0, 0); c.root.location = (0.7, -5.0, 0)
    move(h, [(1, (-0.7, -5.0)), (86, (-0.7, 1.4))], period=14); move(c, [(1, (0.7, -5.0)), (86, (0.7, 1.4))], period=14)
    arm_fwd(h.armR, [(50, 0), (56, 1.5), (70, 1.5), (76, 0)])                      # 'look, our home!'
    for i, x in enumerate((-2.6, 2.6)):
        nb = noble_s(60 + i); place(nb, (x, 4.6), (0, -6)); idle(nb, 1, N); arm_fwd(nb.armR, [(30 + i * 6, 0), (36 + i * 6, 2.6), (60, 2.6), (66, 0)])
    ftext("nawloc", "NAWŁOĆ", (0, 5.0, 5.2), 0.8, (1, 0.85, 0.3), 10)
    # B: the feast
    ox = 400
    hall(ox, 0)
    back = seat_row([lambda i=i: noble_s(i) for i in range(5)], 2.75, [ox - 2.4, ox - 1.2, ox, ox + 1.2, ox + 2.4], -10)
    for i, nb in enumerate(back):
        goblet(nb); drink(nb, PF(1) + 6 + i * 7); laugh(nb, PF(1) + 20 + i * 3, N)
    hb = hipolit("HipolitB"); place(hb, (ox + 3.6, 1.2), (ox, 1.2)); idle(hb, 1, N); goblet(hb); arm_fwd(hb.armR, [(PF(1), 0), (PF(1) + 8, 2.5)])
    # C: the peasants' village in poverty
    cx = 500
    mudland(cx, mode="dawn")
    for i, (x, y, f) in enumerate(((cx, 6, "-y"), (cx - 7, 9, "-y"), (cx + 7, 8, "-y"), (cx - 12, 3, "+x"), (cx + 12, 2, "-x"))):
        hut(x, y, face=f, broken=i % 2 == 0, name=f"phut{i}")
    ps = []
    for i, x in enumerate((-1.4, 0.0, 1.4)):
        p = poor(10 + i); place(p, (cx + x, 2.6), (cx + x, -10)); idle(p, 1, N); ps.append(p)
        kx(p.head, 1, 0.3)
    hands_to_face(ps[1], PF(2) + 6)
    mesh_obj("bowl", [((cx - 0.2, 2.0, 0), (cx + 0.2, 2.3, 0.15))], WOOD)
    ftext("bieda", "BIEDA", (cx, 4.4, 4.2), 0.7, (0.95, 0.8, 0.6), PF(2) + 6)
    cuts([(0, (12.0, -42.0, 32.0), (0.0, 2.0, 0.0), (6.0, -34.0, 26.0), (0.0, 4.0, 0.0)),
          (0.22, (2.0, -11.0, 2.6), (0.0, 4.0, 2.6), (1.4, -9.0, 2.4), (0.0, 4.0, 2.6)),
          (1, (ox + 0.4, -2.6, 2.2), (ox, 2.6, 1.6), (ox + 0.2, -2.0, 2.2), (ox, 2.6, 1.6)),
          (2, (cx - 1.0, -13.0, 6.5), (cx, 3.0, 1.2), (cx + 0.2, -3.6, 2.0), (cx, 2.6, 1.7))])

def shot13():  # romances with innocent Karusia and with Laura, engaged to another man
    dworek(0, 8, mode="dusk")
    flowers(40, (-6, 6, -3, 2))
    c = cezary(); place(c, (-0.7, 0.4), (0.7, 0.4)); idle(c, 1, N)
    k = karusia(); place(k, (0.7, 0.4), (-0.7, 0.4)); idle(k, 1, N)
    arm_fwd(c.armL, [(8, 0), (14, 0.8)]); arm_fwd(k.armR, [(8, 0), (14, 0.8)])     # holding hands
    pop_heart("hk", k.root, 20, z=3.0)
    ox = 80
    dworek(ox, 8, mode="dusk")
    c2 = cezary("CezaryB"); place(c2, (ox - 0.7, 0.4), (ox + 0.7, 0.4)); idle(c2, 1, N)
    la = laura(); place(la, (ox + 0.7, 0.4), (ox - 0.7, 0.4)); idle(la, 1, N)
    mesh_obj("szpicruta", [((-0.02, -0.02, -0.9), (0.02, 0.02, 0.0))], BLACK, la.armR, (0, -0.1, -0.62))
    k0 = round(N * 0.45)
    k1 = PF(1)
    pop_heart("hl", la.root, k0 + 8, z=3.0, f_out=k1 - 2)
    b = make_char("Barwicki", "richsuit", (0, 0, 0), 0, hair=C(30, 24, 20), eye=C(60, 60, 60), tag="Barwicki"); top_hat(b)
    b.root.location = (ox + 5, -1.5, 0)
    move(b, [(k1 - 14, (ox + 5, -1.5)), (k1 + 4, (ox + 1.9, -0.2))], period=14); face(b, k1 + 5, (ox, 0.4), turn=4)
    exclaim(b, k1 + 6, "!", (1, 0.3, 0.3), z=3.5)
    ftext("narz", "NARZECZONA INNEGO", (ox + 0.6, 2.0, 4.15), 0.32, (1.0, 0.6, 1.0), k1 + 4)
    cuts([(0, (0.0, -3.4, 2.0), (0.0, 0.4, 1.9), (0.0, -3.0, 2.0), (0.0, 0.4, 1.9)),
          (0.45, (ox + 0.6, -3.8, 2.0), (ox + 0.6, 0.4, 1.95), (ox + 0.8, -4.2, 2.1), (ox + 0.9, 0.4, 2.0))])

def shot14():  # Karusia is poisoned by a jealous rival; Laura strikes Cezary with a riding crop - the end (symbolic)
    hall(0, 0)
    mesh_obj("smalltable", [((-0.5, -0.9, 0.75), (0.5, -0.3, 0.82)), ((-0.05, -0.65, 0), (0.05, -0.55, 0.75))], WOOD)
    def kar(name):
        k = karusia(name); place(k, (0.0, -0.1), (0, -10)); seated(k); idle(k, 1, N); goblet(k)
        drink(k, 44)
        kx(k.head, 62, 0); kx(k.head, 70, 0.5)
        return k
    k = kar("Karusia"); kg = kar("KarusiaG")
    ghost_swap(k, kg, 74, round(N * 0.46) - 2)
    w = wanda(); place(w, (0.9, 0.5), (0.0, -0.1)); idle(w, 1, N)
    mesh_obj("fiolka", [((-0.05, -0.05, -0.1), (0.05, 0.05, 0.1))], POISON, w.armR, (0, -0.12, -0.7))
    arm_fwd(w.armR, [(10, 0), (18, 1.3), (32, 1.3), (38, 0)])
    sparkles("trucizna", (0.25, -0.6, 1.1), 22, n=10, col=C(80, 255, 80))
    laugh(w, 40, N)
    ox = 80
    dworek(ox, 8, mode="dusk")
    c = cezary(); place(c, (ox - 0.7, 0.4), (ox + 0.7, 0.4)); idle(c, 1, N)
    la = laura(); place(la, (ox + 0.7, 0.4), (ox - 0.7, 0.4)); idle(la, 1, N)
    mesh_obj("szpicruta", [((-0.02, -0.02, -0.9), (0.02, 0.02, 0.0))], BLACK, la.armR, (0, -0.1, -0.62))
    hit = round(N * 0.46) + 16
    arm_fwd(la.armR, [(hit - 10, 0), (hit - 4, 2.7), (hit, 0.9)])
    kz(c.head, hit, 0); kz(c.head, hit + 2, 0.6); kz(c.head, hit + 12, 0.2)
    exclaim(c, hit + 1, "!", (1, 0.3, 0.3), z=3.3)
    flash("smack", (ox - 0.45, 0.3, 1.95), hit, 0.25)
    k2 = round(N * 0.78)
    broken_heart("bh", (ox, 0.0, 2.8), k2 + 2)
    move(la, [(k2 + 10, (ox + 0.7, 0.4)), (N + 10, (ox + 6, 3.0))], period=14)
    cuts([(0, (0.4, -3.2, 1.8), (0.3, 0.0, 1.5), (0.3, -2.8, 1.8), (0.3, 0.0, 1.5)),
          (0.46, (ox + 0.2, -2.8, 1.95), (ox, 0.4, 1.9), (ox + 0.1, -2.6, 1.95), (ox, 0.4, 1.9)),
          (0.78, (ox + 0.2, -3.6, 2.0), (ox, 0.4, 2.0), (ox + 0.2, -3.9, 2.0), (ox + 0.3, 0.6, 2.0))])

def shot15():  # back in Warsaw he hears two visions of Poland
    g, lu, c = debate_room()
    nod_talk(g, 10, 40); nod_talk(lu, 40, N)
    kz(c.head, 10, 0.5); kz(c.head, 40, -0.5)
    ftext("wizje", "DWIE WIZJE POLSKI", (0, 2.6, 3.2), 0.34, (1, 0.85, 0.3), 8)
    cam([(1, (0.0, -4.0, 2.2), (0.0, 1.2, 1.9)), (N, (0.0, -3.6, 2.2), (0.0, 1.2, 1.9))])

def shot16():  # Gajowiec wants slow reforms
    g, lu, c = debate_room()
    nod_talk(g, 4, N, speed=10)
    arm_fwd(g.armL, [(6, 0), (14, 1.2)])
    stack_blocks(-2.9, 1.2, 8, 10, 5, name="ref")
    ftext("reformy", "POWOLNE REFORMY", (-1.6, 2.4, 3.0), 0.28, (0.55, 0.75, 1.0), 6)
    cam([(1, (-1.4, -2.4, 2.0), (-1.8, 1.6, 1.8)), (N, (-1.4, -2.1, 2.0), (-1.8, 1.6, 1.8))])

def shot17():  # communist Lulek wants a revolution like in Russia
    g, lu, c = debate_room()
    carried_flag(lu)
    arm_fwd(lu.armR, [(1, 0.6)]); arm_fwd(lu.armL, [(6, 0), (12, 2.9)])
    nod_talk(lu, 4, N, speed=5)
    glow = point((1.6, 0.4, 2.6), 0, (1, 0.15, 0.1), 1.5)
    for f, e in ((1, 0), (PF(1), 0), (PF(1) + 8, 400), (N, 300)):
        glow.data.energy = e; glow.data.keyframe_insert("energy", frame=f)
    sparkles("red", (1.6, 1.6, 2.5), PF(1) + 4, n=14, col=C(255, 60, 40))
    ftext("rew", "REWOLUCJA", (1.4, 2.4, 3.25), 0.32, (1, 0.25, 0.2), PF(1) + 2)
    ftext("rosja", "JAK W ROSJI", (1.4, 2.4, 2.9), 0.24, (1, 0.25, 0.2), PF(1) + 10)
    cam([(1, (1.4, -2.4, 2.0), (1.8, 1.6, 1.9)), (N, (1.4, -2.1, 2.0), (1.8, 1.6, 1.9))])

def shot18():  # Cezary doesn't fully agree with either of them
    g, lu, c = debate_room()
    shake_head(c, 8, 40)
    kz(c.head, 44, 0.5); kz(c.head, 52, -0.5); kz(c.head, 60, 0)
    exclaim(c, 10, "?", (1, 1, 1), z=2.9)
    ftext("x1", "X", (-1.6, 1.4, 2.0), 0.9, (1, 0.3, 0.25), 44); ftext("x2", "X", (1.6, 1.4, 2.0), 0.9, (1, 0.3, 0.25), 52)
    cam([(1, (0.0, -3.4, 2.0), (0.0, 1.0, 1.7)), (N, (0.0, -3.8, 2.0), (0.0, 1.0, 1.7))])

def shot19():  # at the end he joins a workers' march heading for the Belweder
    ws = march_scene(0)
    x0, x1, T = -4.0, 12.0, N + 30
    march(ws, 4, x0, x1, 1, T, y0=0.0)
    fr = lambda f: x0 + (x1 - x0) * (f - 1) / (T - 1)
    c = cezary(); c.root.location = (2.0, -4.6, 0)
    move(c, [(14, (2.0, -4.6)), (60, (fr(60) + 1.6, -0.2)), (N, (fr(N) + 1.6, -0.2))], period=12)
    ftext("bel", "NA BELWEDER", (44.0, 0.0, 13.5), 1.8, (1, 0.85, 0.3), 30, rot=FACE_NX)
    cuts([(0, (-34.0, -3.0, 22.0), (30.0, 0.0, 0.0), (-28.0, -2.5, 19.0), (34.0, 0.0, 1.0)),
          (0.43, (-14.0, -2.6, 4.2), (40.0, 0.0, 3.4), (-8.0, -2.4, 4.0), (40.0, 0.0, 3.6))])

def shot20():  # he marches at its head, but apart, outside the ranks
    ws = march_scene(0, n=28)
    march(ws, 4, -6, 4, 1, N + 30, y0=-1.2)
    c = cezary(); c.root.location = (-0.5, 2.6, 0)
    move(c, [(1, (-0.5, 2.6)), (N + 30, (9.5, 2.6))], period=12)
    k1 = PF(1)
    ftext("osobno", "OSOBNO", (3.0, 2.6, 3.0), 0.4, (0.3, 0.9, 1.0), k1 + 4, rot=FACE_PX)
    mesh_obj("gapline", [((-4, 1.75, 0.02), (14, 1.85, 0.04))], mat_flat("gapl", C(255, 220, 80), emit=2))
    hide(bpy.data.objects["gapline"], [(1, True), (k1 + 4, False)])
    cam([(1, (10.0, -1.0, 2.4), (0.0, 1.0, 1.9)), (N, (10.5, -0.6, 2.5), (2.0, 1.2, 1.9))])

def shot21():  # Żeromski doesn't say whether Cezary chose the revolution
    ws = march_scene(0)
    march(ws, 4, -8, 6, 1, N + 20, y0=-1.0)
    c = cezary(); c.root.location = (-1.0, 2.6, 0)
    move(c, [(1, (-1.0, 2.6)), (N + 20, (9.0, 2.6))], period=12)
    exclaim(c, 12, "?", (1, 0.85, 0.3), z=3.4)
    ftext("rewq", "REWOLUCJA?", (5.0, 3.2, 4.2), 0.45, (1, 0.25, 0.2), 40, 72, rot=FACE_PX)
    ftext("bigq", "?", (50.0, 0.0, 24.0), 8.0, (1, 0.85, 0.3), 84, rot=FACE_NX)
    cam([(1, (8.5, 3.4, 2.0), (0.0, 2.6, 2.0)), (69, (11.0, 3.3, 3.4), (2.5, 2.6, 2.2)),
         (70, (12.0, 3.0, 4.6), (4.0, 1.0, 2.2)), (100, (4.0, -2.0, 16.0), (30.0, 0.0, 3.0)), (N, (-20.0, -3.0, 28.0), (36.0, 0.0, 4.0))])

globals()[f"shot{SHOT}"]()
finish_tags()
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
