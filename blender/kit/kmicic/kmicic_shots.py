"""'Kmicic i kolubryna' (Potop, 1655) blocky animation - Jasna Gora, the Swedish siege camp, the barn.
  & "E:\\blender.exe" --background --python kmicic_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python kmicic_shots.py -- --shot 3                (whole shot)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction, move_horse() turns horses to where they go.
"""
import os
_p = open(os.path.join(KIT, "pijanstwo", "pijanstwo_shots.py"), encoding="utf-8").read()
exec(_p[:_p.rindex("# ===================================================================== shots")])

# ===================================================================== coloured name tags (every character its own colour)
TAG_COL = {
    "Kmicic": (1.0, 0.78, 0.18), "Babinicz": (1.0, 0.78, 0.18),
    "Miller": (0.35, 0.68, 1.0), "Kuklinowski": (1.0, 0.22, 0.22),
    "Kiemlicz": (0.35, 1.0, 0.4), "Kosma": (0.25, 0.95, 0.95), "Damian": (0.8, 1.0, 0.25),
    "Szwed": (0.75, 0.82, 1.0), "Zakonnik": (0.9, 0.7, 1.0),
}
def name_tag(text, parent, z):
    global TAG_BG
    if TAG_BG is None:
        TAG_BG = mat_emit("tag_bg", (0, 0, 0), 1, alpha=0.55)
    cu = bpy.data.curves.new("tag_" + text, "FONT"); cu.body = text; cu.font = FONT
    cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.size = 0.22
    ob = link(bpy.data.objects.new("tag_" + text, cu))
    ob.data.materials.append(mat_emit("tagc_" + text, TAG_COL.get(text, (1, 1, 1)), 1.5))
    ob.parent = parent; ob.location = (0, 0, z)
    bpy.context.view_layer.update()
    w = ob.dimensions.x + 0.14
    mesh_obj("tagbg_" + text, [((-w / 2, -0.15, -0.03), (w / 2, 0.15, -0.02))], TAG_BG, ob)
    TAGS.append(ob)
    return ob

# ===================================================================== materials
HEMP = mat_tex("hemp", 4, 4, None, 0.1, lambda x, y: C(176, 146, 96) if (x + y) % 2 else C(140, 112, 70))
CANVAS = mat_tex("canvas", 8, 8, C(232, 226, 206), 0.04)
SWFLAG = mat_tex("swflag", 16, 10, None, 0.0, lambda x, y: C(250, 200, 30) if (5 <= x <= 6 or 4 <= y <= 5) else C(20, 80, 170))
YELSASH = mat_flat("yelsash", C(240, 196, 40))
WICKER = mat_tex("wicker", 8, 8, None, 0.15, lambda x, y: C(130, 100, 60) if (x + y) % 3 else C(90, 66, 40))
COPPER = mat_flat("copper", C(70, 130, 105), 0.08)
SCORCH = mat_tex("scorch", 16, 16, None, 0.3, lambda x, y: C(40, 34, 30) if random.random() > 0.3 else C(70, 56, 44))
FIRE_Y = mat_emit("fire_y", (1.0, 0.62, 0.12), 3.0)
FIRE_O = mat_emit("fire_o", (1.0, 0.42, 0.06), 3.0)
FIRE_R = mat_emit("fire_r", (0.9, 0.16, 0.03), 2.5)
SMOKE = mat_emit("smoke", (0.32, 0.31, 0.3), 0.35, alpha=0.75)
SMOKE_L = mat_emit("smokel", (0.75, 0.74, 0.72), 0.6, alpha=0.6)
WAVE = mat_emit("wave", (1.0, 0.95, 0.85), 3.0, alpha=0.45)
OUTFITS.update({
    "swede":   dict(main=C(40, 70, 160), sleeve=C(40, 70, 160), pants=C(205, 180, 120), boots=C(30, 26, 24)),
    "general": dict(main=C(24, 34, 84), sleeve=C(24, 34, 84), pants=C(205, 180, 120), boots=C(30, 26, 24)),
    "paulin":  dict(main=C(236, 234, 226), sleeve=C(236, 234, 226), pants=C(236, 234, 226), boots=C(50, 40, 30)),
    "kontusz_black": dict(main=C(80, 66, 54), sleeve=C(34, 32, 36), pants=C(34, 32, 36), boots=C(20, 20, 20)),
})

# ===================================================================== cast
def kmicic(pos=(0, 0, 0), tag="Kmicic", **k):
    return noble("Kmicic", "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag=tag, pos=pos, **k)
def kuklinowski(pos=(0, 0, 0), **k):
    return noble("Kuklinowski", "kontusz_black", C(34, 32, 36), C(50, 44, 40), tag="Kuklinowski", pos=pos, grin=True, **k)
def swede(i, pos=(0, 0, 0), musket=True, tag=None):
    c = make_char(f"Szwed{i}", "swede", pos, 0, hair=random.choice([C(210, 180, 110), C(180, 140, 80), C(120, 90, 60)]),
                  eye=C(70, 110, 160), hat="kapelusz", tag=tag)
    mesh_obj(f"Szwed{i}_sash", [((-0.27, -0.14, 0.3), (0.27, 0.14, 0.42))], YELSASH, c.body)
    if musket:
        c.musket = musket_obj(c)
    return c
def musket_obj(c):
    """long gun held along the arm: muzzle out past the hand (local -Z of the arm)"""
    m = mesh_obj(c.name + "_musket", [((-0.035, -0.035, -1.35), (0.035, 0.035, 0.0), 0), ((-0.06, -0.07, -0.25), (0.06, 0.07, 0.35), 1)],
                 [IRON, WOOD], c.armR, (0, -0.16, -0.62))
    return m
def miller(pos=(0, 0, 0), name="Miller"):
    c = make_char(name, "general", pos, 0, hair=C(210, 210, 210), eye=C(70, 110, 160), hat="kapelusz", tag="Miller")
    mustache(c, C(210, 210, 210))
    mesh_obj(name + "_plume", [((0.1, -0.05, 0.72), (0.22, 0.36, 0.86))], mat_flat("plume", C(250, 200, 30)), c.head)
    mesh_obj(name + "_sash", [((-0.27, -0.14, 0.28), (0.27, 0.14, 0.44))], mat_flat("msash", C(240, 140, 30)), c.body)
    mesh_obj(name + "_btn", [((-0.03, -0.14, z), (0.03, -0.12, z + 0.05)) for z in (0.5, 0.6, 0.7)], GOLD, c.body)
    return c
def kiemlicz(name, hair, pos=(0, 0, 0), tag=None):
    """the Kiemlicz family: Polish faces and moustaches, but Swedish service coats"""
    c = make_char(name, "swede", pos, 0, hair=hair, eye=C(80, 80, 70), bald=True, hat="kapelusz", tag=tag or name)
    mustache(c, hair)
    return c
def paulin(i, pos=(0, 0, 0)):
    c = make_char(f"Paulin{i}", "paulin", pos, 0, hair=C(90, 70, 50))
    long_skirt(c, C(236, 234, 226))
    mesh_obj(f"Paulin{i}_hood", [((-0.27, 0.2, -0.1), (0.27, 0.3, 0.42))], mat_flat("hoodw", C(236, 234, 226)), c.head)
    return c

def powder_sausage(c):
    """the long sausage-shaped bag of gunpowder slung over the shoulder (front + back)"""
    b = []
    for i in range(7):
        t = i / 6
        x, z = -0.28 + 0.56 * t, 0.72 - 0.62 * t
        b.append(((x - 0.1, -0.24, z - 0.1), (x + 0.1, -0.12, z + 0.1)))
        b.append(((x - 0.1, 0.12, z - 0.1), (x + 0.1, 0.24, z + 0.1)))
    return mesh_obj(c.name + "_kiszka", b, mat_flat("kiszka", C(196, 156, 100)), c.body)

def torch_obj(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    t = mesh_obj(c.name + "_torch", [((-0.04, -0.6, -0.04), (0.04, 0.0, 0.04), 0), ((-0.09, -0.85, -0.09), (0.09, -0.6, 0.09), 1),
                                     ((-0.05, -0.98, -0.05), (0.05, -0.85, 0.05), 2)], [WOOD, FIRE_O, FIRE_Y], a, (0, -0.05, -0.62))
    L = point((0, 0, 0), 60, (1, 0.55, 0.2), 0.2); L.parent = t; L.location = (0, -0.9, 0)
    return t, L

def flicker(L, f0, f1, base=60):
    for f in range(f0, f1 + 1, 3):
        L.data.energy = base * random.uniform(0.7, 1.3); L.data.keyframe_insert("energy", frame=f)

def tied(c, f=1):
    """arms pulled behind the back, ropes round the body and the post behind (post at local +Y)"""
    kx(c.armL, f, 0.5); kx(c.armR, f, 0.5); ky(c.armL, f, 0.3); ky(c.armR, f, -0.3)
    return mesh_obj(c.name + "_ropes", [((-0.32, -0.19, 1.0), (0.32, 0.5, 1.1)), ((-0.32, -0.19, 1.3), (0.32, 0.5, 1.4)),
                                        ((-0.3, -0.17, 0.35), (0.3, 0.5, 0.45))], HEMP, c.root)

def struggle(c, f0, f1, amp=0.18, step=6):
    f, s = f0, 1
    while f < f1:
        kz(c.head, f, amp * s); ky(c.root, f, 0.04 * s); f += step; s = -s
    kz(c.head, f1, 0); ky(c.root, f1, 0)

def dizzy(loc, f0, f1, name="dz"):
    piv = link(bpy.data.objects.new(name + "_piv", None)); piv.location = loc
    rotz(piv, [(f0, 0), (f1, 0.25 * (f1 - f0))])
    m = mat_flat("star", C(255, 230, 90), emit=4)
    for i in range(5):
        a = i / 5 * 2 * math.pi
        mesh_obj(f"{name}_st{i}", [((-0.07, -0.07, -0.07), (0.07, 0.07, 0.07))], m, piv, (0.5 * math.cos(a), 0.5 * math.sin(a), 0))
    hide(piv, [(1, True), (f0, False), (f1, True)])
    return piv

def fall_back(c, f0, f1, land_xy, h=1.4):
    """blown off the feet: short arc forward, lands on the back (head ends up behind)"""
    r = c.root; p0 = (r.location.x, r.location.y)
    fm = (f0 + f1) // 2
    locs(r, [(f0, (p0[0], p0[1], 0)), (fm, ((p0[0] + land_xy[0]) / 2, (p0[1] + land_xy[1]) / 2, h)), (f1, (land_xy[0], land_xy[1], 0.27))])
    kx(r, f0, 0); kx(r, f1, -math.pi / 2)
    for a in (c.armL, c.armR):
        arm_fwd(a, [(f0, 0.3), (fm, 2.6), (f1, 2.9)])

# ===================================================================== effects
def puff(name, loc, f0, n=5, size=0.6, mat=None, rise=1.6, life=40):
    for i in range(n):
        p = mesh_obj(f"{name}{i}", [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], mat or SMOKE_L, None,
                     (loc[0] + random.uniform(-0.3, 0.3), loc[1] + random.uniform(-0.3, 0.3), loc[2] + random.uniform(-0.2, 0.2)))
        fs = f0 + i
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs)
        p.keyframe_insert("location", frame=fs)
        s = size * random.uniform(0.8, 1.3); p.scale = (s, s, s); p.keyframe_insert("scale", frame=fs + 6)
        p.location.z += rise; p.location.x += random.uniform(-0.6, 0.6); p.keyframe_insert("location", frame=fs + life)
        p.scale = (s * 1.8,) * 3; p.keyframe_insert("scale", frame=fs + life - 6); p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=fs + life)

def flash(name, loc, f0, size=0.5):
    p = mesh_obj(name, [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], FIRE_Y, None, loc)
    p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=f0 - 1)
    p.scale = (size,) * 3; p.keyframe_insert("scale", frame=f0); p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f0 + 3)
    L = point(loc, 0, (1, 0.7, 0.35), 0.3)
    L.data.keyframe_insert("energy", frame=f0 - 1); L.data.energy = 900 * size; L.data.keyframe_insert("energy", frame=f0)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=f0 + 4)

def explosion(center, f0, scale=1.0, debris=True, name="ex", smoke=1.0):
    cx, cy, cz = center
    L = point((cx, cy, cz + 2.5), 0, (1, 0.6, 0.3), 3)
    for f, e in ((f0 - 1, 0), (f0 + 1, 9000 * scale), (f0 + 10, 5000 * scale), (f0 + 40, 6000 * scale), (f0 + 90, 3000 * scale)):
        L.data.energy = e; L.data.keyframe_insert("energy", frame=f)
    for i in range(18):                                  # fireball
        m = random.choice([FIRE_Y, FIRE_Y, FIRE_O, FIRE_R])
        d = (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(0, 1.2))
        p = mesh_obj(f"{name}fb{i}", [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], m, None, (cx + d[0] * 0.5, cy + d[1] * 0.5, cz + d[2] * 0.5))
        fs = f0 + random.randint(0, 3); s = random.uniform(1.6, 3.2) * scale
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs); p.keyframe_insert("location", frame=fs)
        p.scale = (s,) * 3; p.keyframe_insert("scale", frame=fs + 5)
        p.location = (cx + d[0] * 3 * scale, cy + d[1] * 3 * scale, cz + 1 + d[2] * 3.5 * scale); p.keyframe_insert("location", frame=fs + 22)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=fs + 22 + random.randint(0, 10))
    for i in range(14):                                  # dark smoke column
        d = (random.uniform(-1, 1), random.uniform(-1, 1))
        p = mesh_obj(f"{name}sm{i}", [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], SMOKE, None, (cx + d[0], cy + d[1], cz + 1))
        fs = f0 + 6 + i * 2; s = random.uniform(1.6, 3.0) * scale * smoke
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs); p.keyframe_insert("location", frame=fs)
        p.scale = (s,) * 3; p.keyframe_insert("scale", frame=fs + 14)
        p.location = (cx + d[0] * 3, cy + d[1] * 3, cz + 4 + random.uniform(3, 9) * scale); p.keyframe_insert("location", frame=fs + 160)
    if debris:                                           # bronze barrel chunks and bits of the carriage fly off
        mats = [BRONZE, BRONZE, WOOD, IRON]
        for i in range(26):
            sz = random.uniform(0.15, 0.45) * scale
            p = mesh_obj(f"{name}db{i}", [((-sz, -sz * 1.6, -sz), (sz, sz * 1.6, sz))], random.choice(mats), None, (cx, cy, cz))
            vx, vy, vz = random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(6, 15)
            hide(p, [(1, True), (f0, False)])
            t, x, y, z = 0, cx, cy, cz
            rx, rz = random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6)
            for k in range(0, 60, 3):
                tt = k / 30
                zz = cz + vz * tt * scale - 9.8 * tt * tt
                if zz < sz:
                    zz = sz; vx *= 0.0; vy *= 0.0
                p.location = (cx + vx * tt * scale, cy + vy * tt * scale, zz); p.keyframe_insert("location", frame=f0 + k)
                p.rotation_euler = (rx * k, 0, rz * k); p.keyframe_insert("rotation_euler", frame=f0 + k)
                if zz <= sz:
                    break

def shockwave(center, f0, f1, R=14, name="sw"):
    piv = link(bpy.data.objects.new(name, None)); piv.location = center
    b = []
    for i in range(24):
        a = i / 24 * 2 * math.pi
        x, y = math.cos(a), math.sin(a)
        b.append(((x - 0.14, y - 0.14, 0.0), (x + 0.14, y + 0.14, 1.2)))
    mesh_obj(name + "_ring", b, WAVE, piv)
    piv.scale = (0.2, 0.2, 1); piv.keyframe_insert("scale", frame=f0)
    piv.scale = (R, R, 1); piv.keyframe_insert("scale", frame=f1)
    hide(piv, [(1, True), (f0, False), (f1 + 1, True)])

def cam_shake(f0, f1, amp=0.25):
    """adds jitter on top of the camera path (key the path first, then call this)"""
    fc = CAM.animation_data.action
    base = {f: tuple(CAM.location) for f in range(f0, f1 + 1)}
    for f in range(f0, f1 + 1, 2):
        scn.frame_set(f); p = CAM.location.copy()
        k = amp * (1 - (f - f0) / max(1, f1 - f0))
        CAM.location = (p.x + random.uniform(-k, k), p.y + random.uniform(-k, k), p.z + random.uniform(-k, k))
        CAM.keyframe_insert("location", frame=f)
    scn.frame_set(1)

# ===================================================================== props
def kolubryna(x, y, rot=0.0, z=0.0, name="kolub"):
    """the huge siege gun: bronze barrel along local -Y (muzzle at y=-5.6), big wheels, long trail"""
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z); root.rotation_euler.z = rot
    wd = mat_flat("wheelw", C(90, 60, 36))
    wb = []
    for sx in (-1.15, 1.15):
        cy, cz = 0.4, 1.25
        wb += [((sx - 0.13, cy - 1.25, cz - 0.5), (sx + 0.13, cy + 1.25, cz + 0.5), 0), ((sx - 0.13, cy - 0.5, cz - 1.25), (sx + 0.13, cy + 0.5, cz + 1.25), 0),
               ((sx - 0.13, cy - 1.0, cz - 1.0), (sx + 0.13, cy + 1.0, cz + 1.0), 0), ((sx - 0.2, cy - 0.25, cz - 0.25), (sx + 0.2, cy + 0.25, cz + 0.25), 1)]
    wb += [((-1.0, cy - 0.12, cz - 0.12), (1.0, cy + 0.12, cz + 0.12), 1)]
    for i in range(6):                                   # carriage cheeks sloping down to the trail
        y0 = -0.8 + i * 0.9
        wb.append(((-0.55, y0, 1.6 - i * 0.28), (-0.35, y0 + 0.95, 1.95 - i * 0.28), 0))
        wb.append(((0.35, y0, 1.6 - i * 0.28), (0.55, y0 + 0.95, 1.95 - i * 0.28), 0))
    mesh_obj(name + "_carriage", wb, [wd, IRON], root)
    bb = []
    for i in range(16):                                  # tapering barrel
        y0 = -5.6 + i * 0.5; r = 0.34 + 0.16 * i / 15
        bb.append(((-r, y0, 1.95 - r), (r, y0 + 0.5, 1.95 + r), 0))
    bb += [((-0.46, -5.7, 1.49), (0.46, -5.3, 2.41), 0)]                       # muzzle swell
    for yy in (-3.0, -0.6, 1.0):
        bb.append(((-0.56, yy, 1.39), (0.56, yy + 0.18, 2.51), 1))            # decorative rings
    bb += [((-0.2, 2.4, 1.75), (0.2, 2.8, 2.15), 0), ((-0.62, 0.2, 1.85), (0.62, 0.5, 2.05), 1),
           ((-0.08, 1.7, 2.45), (0.08, 1.9, 2.55), 2)]                         # knob, trunnions, touch hole
    barrel = mesh_obj(name + "_barrel", bb, [BRONZE, GOLD, BLACK], root)
    mesh_obj(name + "_bore", [((-0.22, -5.72, 1.73), (0.22, -5.69, 2.17))], BLACK, root)
    k = Char(); k.root = root; k.barrel = barrel
    k.muzzle = lambda: root.matrix_world @ Vector((0, -5.8, 1.95))
    return k

from mathutils import Vector

def cannon_small(x, y, rot=0.0, z=0.0, name="cn"):
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z); root.rotation_euler.z = rot
    mesh_obj(name + "_b", [((-0.22, -1.8, 0.6), (0.22, 0.6, 1.0), 0), ((-0.6, -0.3, 0.0), (-0.45, 0.6, 0.9), 1), ((0.45, -0.3, 0.0), (0.6, 0.6, 0.9), 1),
                           ((-0.45, 0.2, 0.2), (0.45, 1.6, 0.45), 1)], [BRONZE, mat_flat("wheelw", C(90, 60, 36))], root)
    return root

def tent(x, y, rot=0.0, s=1.0, z=0.0, name="tent", mat=None):
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z); root.rotation_euler.z = rot; root.scale = (s, s, s)
    b = [((-1.6 + i * 0.32, -1.6, i * 0.5), (1.6 - i * 0.32, 1.6, i * 0.5 + 0.5), 0) for i in range(5)]
    b += [((-0.4, -1.62, 0), (0.4, -1.58, 1.4), 1), ((-0.03, -0.03, 2.5), (0.03, 0.03, 3.2), 2)]
    mesh_obj(name + "_m", b, [mat or CANVAS, BLACK, WOOD], root)
    return root

def flag(x, y, h=4.0, z=0.0, name="flag", rot=0.0):
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z); root.rotation_euler.z = rot
    mesh_obj(name + "_pole", [((-0.05, -0.05, 0), (0.05, 0.05, h))], WOOD, root)
    mesh_obj(name + "_cloth", [((0.05, -0.02, h - 1.1), (1.75, 0.02, h - 0.05))], SWFLAG, root)
    return root

def carried_flag(c):
    mesh_obj(c.name + "_fpole", [((-0.035, -0.035, -0.9), (0.035, 0.035, 2.4))], WOOD, c.armR, (0, -0.1, -0.62))
    mesh_obj(c.name + "_fcloth", [((0.04, -0.02, 1.4), (1.3, 0.02, 2.35))], SWFLAG, c.armR, (0, -0.1, -0.62))

def earthwork(x, y, length, rot=0.0, z=0.0, gap=None, name="szaniec"):
    """Swedish entrenchment: a dirt bank with wicker gabions on top; optional embrasure gap (x0, x1) in local x"""
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, z); root.rotation_euler.z = rot
    b, g = [], []
    xs = np.arange(-length / 2, length / 2, 1.0)
    for xx in xs:
        if gap and gap[0] <= xx + 0.5 <= gap[1]:
            continue
        b.append(((xx, -1.2, 0), (xx + 1.0, 1.2, 0.6))); b.append(((xx, -0.7, 0.6), (xx + 1.0, 0.7, 1.1)))
        g.append(((xx + 0.15, -0.35, 1.1), (xx + 0.85, 0.35, 1.8)))
    mesh_obj(name + "_bank", b, DIRT, root); mesh_obj(name + "_gab", g, WICKER, root)
    return root

def campfire(x, y, z=0.0, name="fire", energy=250):
    mesh_obj(name + "_logs", [((x - 0.5, y - 0.12, z), (x + 0.5, y + 0.12, z + 0.2)), ((x - 0.12, y - 0.5, z), (x + 0.12, y + 0.5, z + 0.22))], WOOD)
    fl = [mesh_obj(f"{name}_fl{i}", [((-0.15, -0.15, 0), (0.15, 0.15, 0.4))], random.choice([FIRE_O, FIRE_Y]), None,
                   (x + random.uniform(-0.2, 0.2), y + random.uniform(-0.2, 0.2), z + 0.15)) for i in range(4)]
    for i, p in enumerate(fl):
        for f in range(1, N + 1, 4):
            s = random.uniform(0.6, 1.3); p.scale = (s, s, s * random.uniform(0.8, 1.6)); p.keyframe_insert("scale", frame=f)
    L = point((x, y, z + 0.8), energy, (1, 0.55, 0.22), 0.4); flicker(L, 1, N, energy)
    return L

def hay(x, y, z=0.0, n=3):
    mesh_obj("hay", [((x + i * 1.1 - 0.5, y - 0.4, z + (0 if i < n else 0.8)), (x + i * 1.1 + 0.5, y + 0.4, z + 0.8)) for i in range(n)], STRAW)

# ===================================================================== sets
def jasna_gora(ox=0, oy=40, mode="dusk", H=6.0, plain=True):
    """the fortified monastery on its hill: bastioned walls, white basilica and the tall tower"""
    light_preset(mode)
    if plain:
        ground("plain", GRASS, 260, ox, oy - 50, -0.01)
    mesh_obj("hill", [{"lo": (ox - (26 - 3 * i), oy - (26 - 3 * i), 0), "hi": (ox + (26 - 3 * i), oy + (26 - 3 * i), H * (i + 1) / 6), "tile": 1} for i in range(6)], GRASS)
    r, wz, wh = 10.0, H, 3.2
    w = [{"lo": (ox - r, oy - r, wz), "hi": (ox + r, oy - r + 1, wz + wh), "tile": 1}, {"lo": (ox - r, oy + r - 1, wz), "hi": (ox + r, oy + r, wz + wh), "tile": 1},
         {"lo": (ox - r, oy - r, wz), "hi": (ox - r + 1, oy + r, wz + wh), "tile": 1}, {"lo": (ox + r - 1, oy - r, wz), "hi": (ox + r, oy + r, wz + wh), "tile": 1}]
    for sx in (-1, 1):
        for sy in (-1, 1):
            w.append({"lo": (ox + sx * r - 2.2, oy + sy * r - 2.2, wz), "hi": (ox + sx * r + 2.2, oy + sy * r + 2.2, wz + wh + 0.4), "tile": 1})
    for xx in np.arange(-r + 2.6, r - 2.4, 1.4):
        w.append({"lo": (ox + xx, oy - r, wz + wh), "hi": (ox + xx + 0.7, oy - r + 1, wz + wh + 0.6), "tile": 1})
    mesh_obj("jg_walls", w, STONE)
    mesh_obj("jg_gate", [((ox - 1.1, oy - r - 0.05, wz), (ox + 1.1, oy - r + 0.2, wz + 2.4))], mat_flat("gatew", C(70, 46, 30)))
    # basilica + monastery wings
    mesh_obj("jg_church", [{"lo": (ox - 3, oy - 3, wz), "hi": (ox + 3, oy + 8, wz + 6.5), "tile": 1},
                           {"lo": (ox - 8.5, oy + 2, wz), "hi": (ox - 3, oy + 8.5, wz + 4.5), "tile": 1},
                           {"lo": (ox + 3, oy + 2, wz), "hi": (ox + 8.5, oy + 8.5, wz + 4.5), "tile": 1}], WHITEWALL)
    mesh_obj("jg_roof", [{"lo": (ox - 3.3 + i * 0.6, oy - 3.2, wz + 6.5 + i * 0.6), "hi": (ox + 3.3 - i * 0.6, oy + 8.2, wz + 7.1 + i * 0.6), "tile": 1} for i in range(5)] +
             [{"lo": (ox + sx * 5.75 - 2.9 + i * 0.6, oy + 1.8, wz + 4.5 + i * 0.6), "hi": (ox + sx * 5.75 + 2.9 - i * 0.6, oy + 8.7, wz + 5.1 + i * 0.6), "tile": 1}
              for sx in (-1, 1) for i in range(4)], SHINGLE)
    # the famous slender tower
    t = [{"lo": (ox - 1.6, oy - 6.2, wz), "hi": (ox + 1.6, oy - 3, wz + 13), "tile": 1},
         {"lo": (ox - 1.3, oy - 5.9, wz + 13), "hi": (ox + 1.3, oy - 3.3, wz + 16.5), "tile": 1}]
    mesh_obj("jg_tower", t, WHITEWALL)
    mesh_obj("jg_ledges", [((ox - 1.75, oy - 6.35, wz + z), (ox + 1.75, oy - 2.85, wz + z + 0.3)) for z in (4.5, 9, 12.8)] +
             [((ox - 1.0, oy - 6.0, wz + 13.8), (ox + 1.0, oy - 5.85, wz + 15.6))], [mat_flat("ledge", C(200, 196, 186))])
    mesh_obj("jg_clock", [((ox - 0.6, oy - 6.3, wz + 10.4), (ox + 0.6, oy - 6.2, wz + 11.6))], GOLD)
    mesh_obj("jg_spire", [((ox - 1.4 + i * 0.25, oy - 6.0 + i * 0.25, wz + 16.5 + i * 0.9), (ox + 1.4 - i * 0.25, oy - 3.2 - i * 0.25, wz + 17.4 + i * 0.9)) for i in range(5)] +
             [((ox - 0.15, oy - 4.75, wz + 21), (ox + 0.15, oy - 4.45, wz + 23.2))], COPPER)
    mesh_obj("jg_cross", [((ox - 0.06, oy - 4.66, wz + 23.2), (ox + 0.06, oy - 4.54, wz + 24.4)), ((ox - 0.4, oy - 4.66, wz + 23.8), (ox + 0.4, oy - 4.54, wz + 23.95))], GOLD)
    mesh_obj("jg_wins", [((ox + x - 0.3, oy - 3.05, wz + 2), (ox + x + 0.3, oy - 3.0, wz + 4)) for x in (-2, 2)] +
             [((ox - 0.35, oy - 6.25, wz + z), (ox + 0.35, oy - 6.2, wz + z + 1.2)) for z in (6, 14)], GLASS_DARK)

def swede_camp(ox=0, oy=0, z=0.0, n=14, spread=(26, 12), keep=None, flags=4):
    random.seed(7)
    for i in range(n):
        for _ in range(20):
            x, y = ox + random.uniform(-spread[0], spread[0]), oy + random.uniform(-spread[1], spread[1])
            if not keep or not keep(x, y):
                break
        tent(x, y, random.choice([0, math.pi / 2]) + random.uniform(-0.2, 0.2), random.uniform(0.9, 1.3), z, f"tent{i}")
    for i in range(flags):
        flag(ox - spread[0] + (i + 0.5) * 2 * spread[0] / flags, oy + random.uniform(-spread[1], spread[1]) * 0.6, 5.0, z, f"flag{i}")
    random.seed()

def rampart(ox, oy, mode="dusk", camp=True, gate=False):
    """a stretch of the monastery wall: walkway at z=0, outer face drops 8 m to the plain"""
    light_preset(mode)
    mesh_obj("rp_walk", [{"lo": (ox - 16, oy, -0.4), "hi": (ox + 16, oy + 4, 0), "tile": 1}], SLAB)
    w = [{"lo": (ox - 16, oy - 1, -8), "hi": (ox + 16, oy, 1.1), "tile": 1}]
    w += [{"lo": (ox + xx, oy - 1, 1.1), "hi": (ox + xx + 0.8, oy, 1.75), "tile": 1} for xx in np.arange(-16, 16, 1.6)]
    w += [{"lo": (ox - 16, oy - 1.4, -8), "hi": (ox + 16, oy - 1, -7.2), "tile": 1}]
    mesh_obj("rp_wall", w, STONE)
    mesh_obj("rp_yard", [((ox - 60, oy + 4, -0.6), (ox + 60, oy + 60, -0.45))], SLAB)
    mesh_obj("rp_bldg", [{"lo": (ox - 14, oy + 9, -0.5), "hi": (ox - 4, oy + 16, 6), "tile": 1}, {"lo": (ox + 2, oy + 12, -0.5), "hi": (ox + 9, oy + 24, 9), "tile": 1},
                         {"lo": (ox + 3.9, oy + 9.5, -0.5), "hi": (ox + 7.1, oy + 12.7, 14), "tile": 1}, {"lo": (ox + 4.2, oy + 9.8, 14), "hi": (ox + 6.8, oy + 12.4, 17.5), "tile": 1}], WHITEWALL)
    mesh_obj("rp_roofs", [{"lo": (ox - 14.3 + i * 0.6, oy + 8.8, 6 + i * 0.6), "hi": (ox - 3.7 - i * 0.6, oy + 16.2, 6.6 + i * 0.6), "tile": 1} for i in range(4)], SHINGLE)
    mesh_obj("rp_spire", [((ox + 4.1 + i * 0.25, oy + 9.7 + i * 0.25, 17.5 + i * 0.9), (ox + 6.9 - i * 0.25, oy + 12.5 - i * 0.25, 18.4 + i * 0.9)) for i in range(5)] +
             [((ox + 5.35, oy + 10.95, 22), (ox + 5.65, oy + 11.25, 24.2))], COPPER)
    mesh_obj("rp_cross", [((ox + 5.44, oy + 11.04, 24.2), (ox + 5.56, oy + 11.16, 25.4)), ((ox + 5.1, oy + 11.04, 24.8), (ox + 5.9, oy + 11.16, 24.95))], GOLD)
    mesh_obj("rp_ball", [((ox - 4.6, oy + 1.2, 0), (ox - 2.8, oy + 2.4, 0.5)), ((ox - 4.3, oy + 1.4, 0.5), (ox - 3.1, oy + 2.2, 0.85))], IRON)   # pile of cannonballs
    mesh_obj("rp_ground", [{"lo": (ox - 120, oy - 200, -8.3), "hi": (ox + 120, oy - 1, -8.0), "tile": 1}], GRASS)
    if gate:
        mesh_obj("rp_postern", [((ox - 0.8, oy - 1.45, -8), (ox + 0.8, oy - 1.38, -5.9))], mat_flat("gatew", C(50, 34, 24)))
    if camp:
        swede_camp(ox, oy - 45, -8, n=16, spread=(30, 10), keep=lambda x, y: abs(x - ox - 6) < 4)
        kolubryna(ox + 6, oy - 38, ang_to((ox + 6, oy - 38), (ox, oy)), -8, "kolub_far")
        earthwork(ox + 6, oy - 33, 14, 0, -8, gap=(-1.2, 1.2), name="szaniecF")

def barn(ox=0, oy=0, side_door=True):
    """wooden barn interior; door in the left wall (-X); post (slup) at (ox, oy + 1.5)"""
    light_preset("interior")
    mesh_obj("bn_floor", [{"lo": (ox - 7, oy - 6, -0.3), "hi": (ox + 7, oy + 6, 0), "tile": 1}], DIRT)
    w = [{"lo": (ox - 7, oy + 6, 0), "hi": (ox + 7, oy + 6.3, 5), "tile": 1}, {"lo": (ox + 7, oy - 6, 0), "hi": (ox + 7.3, oy + 6.3, 5), "tile": 1},
         {"lo": (ox - 7.3, oy - 6.3, 0), "hi": (ox + 7.3, oy - 6, 5), "tile": 1},
         {"lo": (ox - 7.3, oy - 6, 0), "hi": (ox - 7, oy - 2.6, 5), "tile": 1}, {"lo": (ox - 7.3, oy + 0.6, 0), "hi": (ox - 7, oy + 6.3, 5), "tile": 1},
         {"lo": (ox - 7.3, oy - 2.6, 3.0), "hi": (ox - 7, oy + 0.6, 5), "tile": 1}]
    mesh_obj("bn_walls", w, PLANK)
    mesh_obj("bn_roof", [{"lo": (ox - 7.4 + i * 1.2, oy - 6.4, 5 + i * 0.9), "hi": (ox + 7.4 - i * 1.2, oy + 6.4, 5.9 + i * 0.9), "tile": 1} for i in range(6)],
             mat_tex("darkplank", 16, 16, None, 0.08, lambda x, y: C(90, 64, 40) if (x % 8) else C(60, 42, 26)))
    mesh_obj("bn_beams", [((ox - 7, oy + y - 0.15, 4.4), (ox + 7, oy + y + 0.15, 4.75)) for y in (-3, 1.5, 4)] +
             [((ox - 0.2, oy + 1.3, 0), (ox + 0.2, oy + 1.7, 4.4))], WOOD)
    hay(ox + 3, oy + 4.6, 0, 3); hay(ox - 5, oy + 4.6, 0, 2); hay(ox + 4, oy - 4.6, 0, 2)
    mesh_obj("bn_straw", [((ox + random.uniform(-6, 6), oy + random.uniform(-5, 5), 0), (ox + random.uniform(-6, 6), oy + random.uniform(-5, 5), 0.03)) for _ in range(0)], STRAW)
    mesh_obj("bn_tools", [((ox + 6.8, oy - 1, 0.2), (ox + 6.9, oy - 0.9, 2.4)), ((ox + 6.8, oy - 0.2, 0.2), (ox + 6.9, oy - 0.1, 2.0))], WOOD)
    door = mesh_obj("bn_door", [((0, 0, 0), (0.12, 3.2, 3.0))], mat_tex("doorp", 16, 16, None, 0.08, lambda x, y: C(120, 84, 50) if (y % 8) else C(80, 56, 34)), None, (ox - 7.2, oy - 2.6, 0))
    mesh_obj("bn_lantern", [((ox + 6.6, oy + 2.0, 2.3), (ox + 6.9, oy + 2.3, 2.7))], CANDLE)
    point((ox + 6.4, oy + 2.15, 2.5), 140, (1, 0.7, 0.4), 0.3)
    point((ox, oy - 2, 4.2), 260, (1, 0.8, 0.6), 1.5)
    point((ox - 8.5, oy - 1, 2.0), 300, (1, 0.85, 0.7), 1.0)                      # daylight through the door gap
    return door

def barn_outside(ox=0, oy=0, mode="dawn"):
    light_preset(mode)
    ground("bo_grass", GRASS, 200, ox, oy, -0.01)
    mesh_obj("bo_barn", [{"lo": (ox - 6, oy - 5, 0), "hi": (ox + 6, oy + 5, 4.5), "tile": 1}], PLANK)
    mesh_obj("bo_roof", [{"lo": (ox - 6.4 + i * 1.1, oy - 5.4, 4.5 + i * 0.8), "hi": (ox + 6.4 - i * 1.1, oy + 5.4, 5.3 + i * 0.8), "tile": 1} for i in range(6)], SHINGLE)
    mesh_obj("bo_door", [((ox - 1.5, oy - 5.05, 0), (ox + 1.5, oy - 5.0, 3.0))], BLACK)
    ring_trees(ox, oy, 16, 30, 50, keep_out=lambda x, y: y < oy - 4 and abs(x - ox) < 30)

def battery(ox=0, oy=0, night=True, gun=True):
    """the Swedish battery facing the monastery (+Y): earth bank with an embrasure, the kolubryna behind it"""
    light_preset("night" if night else "dawn")
    ground("bt_grass", GRASS, 200, ox, oy, -0.01)
    mesh_obj("bt_mud", [{"lo": (ox - 9, oy - 9, -0.009), "hi": (ox + 9, oy + 7, 0.0), "tile": 1}], DIRT)
    earthwork(ox, oy + 8.2, 22, 0, 0, gap=(-1.4, 1.4), name="szaniec")
    tent(ox - 8, oy - 6, 0.3, 1.2, 0, "btent0"); tent(ox + 9, oy - 9, -0.2, 1.1, 0, "btent1"); tent(ox - 13, oy + 1, 1.4, 1.0, 0, "btent2")
    flag(ox + 5, oy - 3, 5.0, 0, "btflag")
    mesh_obj("bt_balls", [((ox + 2.2, oy - 2.6, 0), (ox + 3.4, oy - 1.6, 0.4)), ((ox + 2.4, oy - 2.4, 0.4), (ox + 3.2, oy - 1.8, 0.7))], IRON)
    mesh_obj("bt_barrels", [((ox - 3.6, oy - 3.4, 0), (ox - 2.8, oy - 2.6, 1.0)), ((ox - 2.7, oy - 3.5, 0), (ox - 1.9, oy - 2.7, 1.0))], mat_flat("barrel", C(130, 84, 46)))
    jasna_gora(ox, oy + 70, "night" if night else "dawn", plain=False)
    if night:
        sky((0.01, 0.015, 0.05), (0.06, 0.08, 0.18), None, 1.0)
        mesh_obj("moon", [((-1.4, -0.2, -1.4), (1.4, 0.2, 1.4))], mat_flat("moonm", C(240, 240, 220), emit=3), None, (ox - 30, oy + 90, 30))
    return kolubryna(ox, oy, math.pi, 0, "kolub") if gun else None

# ===================================================================== shots
def shot1():   # title: Kmicic, the monastery on the hill, the giant gun
    jasna_gora(0, 40, "dusk")
    swede_camp(0, 4, 0, n=10, spread=(24, 7), keep=lambda x, y: abs(x - 4) < 5 or abs(x) < 3 and y < -2)
    kolubryna(3.2, -3.0, ang_to((3.2, -3.0), (0, 40)))
    k = kmicic(); place(k, (-1.2, -8.0), (-2.4, -16)); idle(k, 1, N)
    arm_fwd(k.armR, [(1, 0.2)])
    cam([(1, (-2.6, -17.5, 2.6), (0.8, 0, 5.2)), (N, (-2.2, -16.0, 2.5), (0.8, 0, 5.4))])

def shot2():   # 1655, the Swedish deluge: a blue army marches across Poland
    jasna_gora(0, 75, "dusk")
    float_text("rok", "1655", (-1.5, 9, 8.0), 2.0, (1, 0.85, 0.3), PF(0))
    i = 0
    for r in range(3):
        for j in range(7):
            x0 = -13 + j * 1.7 - r * 0.85; y = 1.5 + r * 1.7
            s = swede(i, (x0, y, 0))
            if j == 6 and r == 0:
                carried_flag(s); arm_fwd(s.armR, [(1, 0.5)])
            move(s, [(1, (x0, y)), (N, (x0 + 6.5, y))], period=14, swing=0.5, arms=False)
            arm_fwd(s.armR, [(1, 0.35)])
            i += 1
    m = miller((-4, -1.2, 0)); h = horse("mh", (0, 0, 0)); ride(m, h)
    move_horse(h, [(1, (-6, -1.2)), (N, (0.5, -1.2))], period=14)
    cam([(1, (0.0, -11.5, 1.8), (-4, 3, 2.6)), (PF(1), (3.4, -12, 4.0), (-1, 4, 2.6)), (N, (3.8, -14, 7.5), (-1, 4, 2.4))])

def shot3():   # the Swedes besiege the monastery; Kmicic, hidden under the name Babinicz, helps defend it
    jasna_gora(0, 40, "dusk")
    swede_camp(0, 6, 0, n=16, spread=(30, 8))
    for i, x in enumerate((-12, -4, 6, 14)):
        g = cannon_small(x, 12.5, ang_to((x, 12.5), (0, 40)), 0, f"cs{i}")
        f = 8 + i * 9
        while f < round(N * 0.36):
            flash(f"csf{i}_{f}", (x * 0.97, 14.6, 0.85), f, 0.6); puff(f"csp{i}_{f}", (x * 0.97, 14.8, 1.0), f, 3, 0.9); f += 30
    for i, x in enumerate((-6, -2, 3, 7)):                                     # defenders fire back from the walls
        flash(f"dwf{i}", (x, 29.6, 9.6), 14 + i * 11, 0.35); puff(f"dwp{i}", (x, 29.4, 9.8), 14 + i * 11, 2, 0.6)
    ox = 400
    rampart(ox, 0, camp=True)
    k = kmicic((ox + 1.2, 0.8, 0)); place(k, (ox + 1.2, 0.8), (ox - 0.3, -10)); idle(k, 1, N)
    musket_obj(k)
    p1, p2 = paulin(0, (ox + 2.4, 1.6, 0)), paulin(1, (ox - 2.6, 2.6, 0))
    place(p1, (ox + 2.4, 1.6), (ox + 2.4, -10)); place(p2, (ox - 2.6, 2.6), (ox - 4.0, 1.6))
    idle(p2, 1, N); cross_arms(p1, 1)
    swap = round(N * 0.64)
    b = name_tag("Babinicz", k.root, k.tag.location.z)
    hide(k.tag, [(1, False), (swap, True)]); hide(b, [(1, True), (swap, False)])
    sparkles("swapfx", (ox + 1.2, 0.8, 2.6), swap - 2, n=16, col=C(255, 220, 120))
    aim = PF(1)
    arm_fwd(k.armR, [(1, 0.4), (aim - 6, 0.4), (aim, 1.45)]); arm_fwd(k.armL, [(1, 0.2), (aim - 6, 0.2), (aim, 1.35)]); arm_in(k, aim, 0.25)
    flash("kmf", (ox + 1.0, -1.1, 2.0), aim + 8, 0.45); puff("kmp", (ox + 1.0, -1.4, 2.0), aim + 8, 3, 0.7)
    cuts([(0, (-26, -10, 16), (0, 30, 7), (-21, -7, 13), (0, 30, 7.5)),
          (0.36, (ox + 1.5, -3.8, 2.9), (ox + 1.2, 1.0, 1.4), (ox + 1.4, -3.2, 2.9), (ox + 1.2, 1.0, 1.5)),
          (1, (ox + 4.4, -2.8, 2.8), (ox + 0.8, 0.6, 1.9), (ox + 4.2, -2.6, 2.8), (ox + 0.6, 0.4, 1.9))])

def shot4():   # general Miller brings the colossal gun - the kolubryna - under the walls
    jasna_gora(0, 70, "dusk")
    x0, x1 = -16.0, -9.0
    kol = kolubryna(x0, 0, math.pi / 2)
    locs(kol.root, [(1, (x0, 0, 0)), (N, (x1, 0, 0))])
    for i, (dx, dy) in enumerate(((7.6, -0.7), (7.6, 0.7), (10.4, -0.7), (10.4, 0.7))):
        h = horse(f"ch{i}", (x0 + dx, dy, 0))
        move_horse(h, [(1, (x0 + dx, dy)), (N, (x1 + dx, dy))], period=18)
    m = miller(); h = horse("mh", (0, 0, 0)); ride(m, h)
    move_horse(h, [(1, (x0 + 13.6, -1.8)), (N, (x1 + 13.6, -1.8))], period=18)
    for i, (dx, dy) in enumerate(((-1.5, -2.2), (1.0, -2.4), (-2.5, 2.0), (0.6, 2.2))):
        s = swede(i, (x0 + dx, dy, 0)); move(s, [(1, (x0 + dx, dy)), (N, (x1 + dx, dy))], period=16, arms=False); arm_fwd(s.armR, [(1, 0.35)])
    float_text("koltxt", "KOLUBRYNA", (x1 - 1.5, -1.6, 4.8), 0.85, (1, 0.85, 0.3), PF(1))
    cuts([(0, (-8, -14.5, 2.8), (-6, 2, 2.2), (-4, -13.5, 2.8), (-2, 2, 2.2)),
          (1, (x1 - 5.2, -6.8, 1.2), (x1 - 0.6, 0, 3.0), (x1 - 4.8, -6.6, 1.2), (x1 - 0.2, 0, 3.1))])

def shot5():   # its balls could smash the monastery walls
    jasna_gora(0, 60, "dusk")
    kol = kolubryna(0, 0, math.pi)
    fire = 6
    mz = (0, 5.8, 1.95)
    flash("kfl", mz, fire, 1.6); puff("kfp", (0, 6.6, 2.0), fire, 7, 1.6, SMOKE_L, rise=2.5, life=55)
    locs(kol.root, [(fire, (0, 0, 0)), (fire + 2, (0, -0.7, 0)), (fire + 18, (0, 0, 0))])
    ball = mesh_obj("ball", [((-0.35, -0.35, -0.35), (0.35, 0.35, 0.35))], IRON, None, mz)
    hit = round(N * 0.62)
    pts = []
    for k in range(fire, hit + 1, 2):
        t = (k - fire) / (hit - fire)
        pts.append((k, (0, 5.8 + t * (49.6 - 5.8), 1.95 + t * (8.0 - 1.95) + 9 * t * (1 - t))))
    locs(ball, pts); hide(ball, [(1, True), (fire, False), (hit + 1, True)])
    for i in range(14):                                                        # stone chunks burst from the wall
        p = mesh_obj(f"chunk{i}", [((-0.25, -0.25, -0.25), (0.25, 0.25, 0.25))], STONE, None, (0, 49.6, 8.0))
        hide(p, [(1, True), (hit, False)])
        vx, vy, vz = random.uniform(-5, 5), random.uniform(-6, -1), random.uniform(2, 7)
        locs(p, [(hit + k, (vx * k / 30, 49.6 + vy * k / 30, max(6.2, 8.0 + vz * k / 30 - 4.9 * (k / 30) ** 2))) for k in range(0, 31, 3)])
    puff("wdust", (0, 49.0, 8.0), hit, 7, 1.4, SMOKE_L, rise=1.5, life=30)
    mesh_obj("crack", [((-1.3, 49.94, 6.6), (1.3, 49.97, 7.0)), ((-0.25, 49.94, 6.4), (0.25, 49.97, 9.2)), ((0.5, 49.94, 7.6), (1.2, 49.97, 7.9))], BLACK)
    hide(bpy.data.objects["crack"], [(1, True), (hit + 1, False)])
    cuts([(0, (2.6, -7.5, 5.6), (0, 12, 2.4), (2.4, -7.0, 5.6), (0, 16, 3.0)),
          (0.5, (5.5, 37, 9.2), (0, 50, 8.2), (5.2, 38, 9.0), (0, 50, 8.2))])

def shot6():   # Kmicic decides to destroy it on his own
    ox = 0
    rampart(ox, 0, "dusk")
    k = kmicic((ox + 1.2, 0.7, 0)); place(k, (ox + 1.2, 0.7), (ox + 6, -38)); idle(k, 1, N)
    dec = PF(1) + 2
    face(k, dec - 4, (ox + 2, -10), turn=4)
    arm_fwd(k.armR, [(dec, 0.2), (dec + 6, 2.9)]); ky(k.armR, dec + 6, 0.15)
    exclaim(k, dec + 4, "!", (1, 0.85, 0.3), z=3.9)
    cuts([(0, (ox - 1.4, 4.2, 2.5), (ox + 5, -36, -6.5), (ox - 1.2, 3.8, 2.5), (ox + 5, -36, -6.5)),
          (1, (ox + 1.5, -3.6, 2.8), (ox + 1.2, 0.8, 1.4), (ox + 1.4, -3.2, 2.8), (ox + 1.2, 0.8, 1.5))])

def shot7():   # at night he slips out of the fortress with a long sausage-shaped bag of gunpowder
    ox = 0
    rampart(ox, 0, "night", gate=True)
    sky((0.01, 0.015, 0.05), (0.06, 0.08, 0.18), None, 1.0)
    mesh_obj("moon", [((-1.4, -0.2, -1.4), (1.4, 0.2, 1.4))], mat_flat("moonm", C(240, 240, 220), emit=3), None, (ox - 25, -90, 22))
    point((ox + 1.5, -1.6, -5.4), 120, (1, 0.7, 0.4), 0.3)                    # lantern over the postern
    mesh_obj("lanternw", [((ox + 1.35, -1.6, -5.6), (ox + 1.65, -1.4, -5.2))], CANDLE)
    k = kmicic((ox, -1.4, -8)); powder_sausage(k)
    fill = point((0, -2.2, 3.0), 90, (0.6, 0.7, 1.0), 1.0); fill.parent = k.root
    move(k, [(1, (ox, -1.6)), (round(N * 0.5), (ox + 0.8, -6.5)), (N, (ox + 6.5, -9.5))], period=18, swing=0.45)
    cuts([(0, (ox + 2.0, -9.8, -6.0), (ox + 0.2, -1.5, -6.6), (ox + 1.8, -9.4, -6.2), (ox + 0.4, -3, -6.8)),
          (0.55, (ox + 2.2, -13.6, -6.6), (ox + 3.0, -8.0, -7.0), (ox + 3.4, -14.0, -6.6), (ox + 5.0, -9.0, -7.0))])

def shot8():   # he creeps into the Swedish works, stuffs the powder into the barrel and lights the fuse
    kol = battery(0, 0, night=True)
    g = swede(0, (3.8, 3.0, 0)); place(g, (3.8, 3.0), (3.8, -5)); seated(g); zzz(g, 4)
    kx(g.head, 1, 0.45)
    campfire(3.8, 1.6)
    k = kmicic((-5, 13, 0)); powder_sausage(k)
    fill = point((0, -2.0, 3.0), 110, (0.6, 0.7, 1.0), 1.0); fill.parent = k.root
    push, light = PF(1), PF(2)
    move(k, [(1, (-5.5, 14)), (round(push * 0.55), (-1.2, 9.6)), (push - 6, (0, 7.3))], period=18, swing=0.45)
    face(k, push - 5, (0, 0))
    bag = mesh_obj("kiszka_w", [((-0.12, -1.0, -0.12), (0.12, 1.0, 0.12))], mat_flat("kiszka", C(150, 110, 70)), None, (0, 7.6, 1.95))
    hide(bag, [(1, True), (push, False), (light - 8, True)])
    hide(bpy.data.objects["Kmicic_kiszka"], [(1, False), (push, True)])
    locs(bag, [(push, (0, 7.4, 1.95)), (push + 16, (0, 5.6, 1.95)), (push + 30, (0, 3.6, 1.95))])
    for a in (k.armL, k.armR):
        arm_fwd(a, [(push - 2, 0.3), (push + 2, 1.5), (push + 30, 1.5), (push + 34, 0.3)])
    arm_in(k, push + 2, 0.2)
    locs(k.root, [(push + 2, (0, 7.3, 0)), (push + 30, (0, 6.6, 0))])
    # the fuse: from the touch hole down the carriage and out to the side
    fz = [(0, -1.8, 2.5), (0.8, -2.2, 1.4), (1.6, -2.6, 0.05), (3.2, -3.4, 0.05)]
    mesh_obj("fuse", [((min(a[0], b[0]) - 0.03, min(a[1], b[1]) - 0.03, min(a[2], b[2]) - 0.03), (max(a[0], b[0]) + 0.03, max(a[1], b[1]) + 0.03, max(a[2], b[2]) + 0.03))
                      for a, b in zip(fz, fz[1:])], mat_flat("fusec", C(60, 50, 40)))
    locs(k.root, [(light - 6, (0, 6.6, 0)), (light - 5, (3.9, -3.7, 0))])
    kz(k.root, light - 6, k.facing); kx(k.legL, light - 6, 0); kx(k.legR, light - 6, 0); klz(k.root, light - 6, 0)
    face(k, light - 5, (3.2, -3.4))
    kneel(k, light - 5)
    flint = light + 9
    arm_fwd(k.armR, [(light - 5, 0.6), (flint - 3, 1.0), (flint, 0.5), (flint + 3, 1.0)])
    spark = mesh_obj("spark", [((-0.08, -0.08, -0.08), (0.08, 0.08, 0.08))], FIRE_Y)
    sL = point((0, 0, 0), 80, (1, 0.6, 0.2), 0.1); sL.parent = spark
    hide(spark, [(1, True), (flint, False)])
    path = list(reversed(fz)); seg = (N + 30 - flint) / 3
    locs(spark, [(round(flint + i * seg), p) for i, p in enumerate(path)])
    run = flint + 8
    kx(k.legL, run, 0); kx(k.legR, run, 0); klz(k.root, run, 0)
    move(k, [(run, (3.9, -3.7)), (N + 20, (10, -10))], period=10, swing=0.7)
    cuts([(0, (-2.6, 4.2, 3.4), (-3.0, 12.0, 1.0), (-2.2, 4.4, 3.4), (-1.2, 9.5, 1.0)),
          (1, (4.2, 7.2, 2.4), (0, 6.2, 1.8), (4.0, 7.0, 2.4), (0, 5.8, 1.8)),
          (2, (6.8, -8.4, 2.2), (2.2, -2.8, 1.1), (6.6, -8.2, 2.2), (2.6, -3.2, 1.1))])

def shot9():   # the blast tears the gun to pieces
    kol = battery(0, 0, night=True)
    boom = 8
    hide(kol.root, [(1, False), (boom, True)])
    explosion((0, 0, 1.8), boom, 1.3)
    cam([(1, (12, -17, 4.5), (0, 0, 3.2)), (N, (13, -19, 5.0), (0, 0, 4.2))])
    cam_shake(boom, boom + 30, 0.4)

def shot10():  # he was too close - the shock wave knocks him out
    battery(0, 0, night=True, gun=False)
    explosion((0, 0, 1.8), -14, 1.3, debris=False, smoke=0.45)
    for i in range(10):                                                        # wreck burning
        mesh_obj(f"wr{i}", [((-0.4, -0.6, -0.3), (0.4, 0.6, 0.3))], random.choice([BRONZE, WOOD]), None, (random.uniform(-4, 4), random.uniform(-5, 5), 0.3))
    campfire(0, 0, 0, "wreckfire", 900)
    k = kmicic((0, -4.5, 0))
    fill = point((0, -2.2, 3.0), 110, (1, 0.7, 0.4), 1.0); fill.parent = k.root
    hit = PF(1) + 8
    move(k, [(1, (0.3, -4.5)), (hit, (0.9, -10.0))], period=10, swing=0.7)
    shockwave((0, 0, 0.1), PF(1), hit + 4, R=13)
    land = hit + 16
    fall_back(k, hit, land, (1.1, -13.5))
    hide(k.tag, [(1, False), (hit + 2, True)])
    dizzy((1.1, -13.5 + 1.75, 0.75), land + 2, N + 20)
    cuts([(0, (2.0, -17.5, 1.6), (0.4, -6, 1.8), (1.8, -16.5, 1.6), (0.6, -8, 1.6)),
          (1, (5.6, -18.5, 4.2), (0.8, -10, 0.8), (5.2, -18.0, 4.0), (1.0, -12.0, 0.5))])

def shot11():  # the Swedes find him unconscious and take him prisoner
    battery(0, 0, night=False, gun=False)
    mesh_obj("scorch", [{"lo": (-5, -5, 0.0), "hi": (5, 5, 0.02), "tile": 1}], SCORCH)
    hide(bpy.data.objects["bt_balls"], [(1, True)])
    k = kmicic((0, 0, 0))
    cut = round(N * 0.5)
    kx(k.root, 1, -math.pi / 2); klz(k.root, 1, 0.27); kx(k.root, cut - 3, -math.pi / 2); klz(k.root, cut - 3, 0.27)
    kx(k.root, cut - 2, 0); klz(k.root, cut - 2, 0)
    dizzy((0, 1.75, 0.75), 1, cut - 3)
    s1, s2 = swede(1, (-5, -2.5, 0)), swede(2, (4.5, -3.5, 0))
    move(s1, [(1, (-5, -2.5)), (round(cut * 0.6), (-1.0, 0.9))], period=14, arms=False)
    move(s2, [(1, (4.5, -3.5)), (round(cut * 0.6), (1.0, 1.1))], period=14, arms=False)
    face(s1, round(cut * 0.6) + 1, (0, 1.0), turn=3); face(s2, round(cut * 0.6) + 1, (0, 1.0), turn=3)
    kx(s1.head, round(cut * 0.6) + 3, 0.4); kx(s2.head, round(cut * 0.6) + 3, 0.4)
    exclaim(s2, round(cut * 0.6) + 4, "?", (1, 0.85, 0.3), z=3.3)
    # after the cut: he walks, hands tied in front, between the two Swedes
    locs(k.root, [(1, (0, 0, 0.27)), (cut - 3, (0, 0, 0.27))]); k.root.location.z = 0
    hide(k.tag, [(1, True), (cut - 2, False)])
    for a in (k.armL, k.armR):
        kx(a, 1, 0); kx(a, cut - 3, 0)
    kx(k.head, 1, 0); kx(k.head, cut - 3, 0)
    move(k, [(cut - 2, (-1.0, 0.0)), (N, (4.0, 0.0))], period=16, swing=0.35, arms=False)
    arm_fwd(k.armL, [(cut - 2, 0.7)]); arm_fwd(k.armR, [(cut - 2, 0.7)]); arm_in(k, cut - 2, 0.35)
    kx(k.head, cut - 2, 0.3)
    mesh_obj("wrist_rope", [((-0.12, -0.14, -0.7), (0.12, 0.14, -0.55))], HEMP, k.armR)
    hide(bpy.data.objects["wrist_rope"], [(1, True), (cut - 2, False)])
    move(s1, [(cut - 3, (-1.0, 0.9)), (cut - 2, (-2.4, -0.2)), (N, (2.6, -0.2))], period=16, arms=False)
    move(s2, [(cut - 3, (1.0, 1.1)), (cut - 2, (0.4, 0.3)), (N, (5.4, 0.3))], period=16, arms=False)
    kx(s1.head, cut - 2, 0); kx(s2.head, cut - 2, 0)
    for s in (s1, s2):
        arm_fwd(s.armR, [(1, 0.35)])
    cuts([(0, (3.6, -4.6, 3.2), (0, 0.8, 0.6), (3.2, -4.2, 3.0), (0, 0.8, 0.6)),
          (0.5, (1.6, -7.5, 1.8), (1.0, 0.2, 1.4), (2.6, -7.5, 1.8), (2.4, 0.2, 1.4))])

def shot12():  # Miller hands Kmicic to cruel Kuklinowski, who ties him up in a barn and burns his sides
    # --- Miller's tent (far away from the barn)
    ox = 300
    barn_outside(ox, 40, "dusk")
    tent(ox, 6, 0, 2.2, 0, "mtent", mat_tex("mtentc", 8, 8, None, 0.03, lambda x, y: C(40, 70, 160) if (x // 2) % 2 else C(240, 200, 40)))
    flag(ox - 3.6, 4.8, 5.5, 0, "mflag")
    m = miller((ox, 2.4, 0)); place(m, (ox, 2.4), (ox, -10)); idle(m, 1, N)
    k = kmicic((ox - 1.6, 1.4, 0)); place(k, (ox - 1.6, 1.4), (ox + 0.5, 1.6))
    tied(k)
    kk = kuklinowski((ox + 1.8, 1.4, 0)); place(kk, (ox + 1.8, 1.4), (ox - 0.4, 1.8)); idle(kk, 1, N)
    s = swede(3, (ox - 2.4, 2.4, 0)); place(s, (ox - 2.4, 2.4), (ox - 1.6, 1.4)); idle(s, 1, N)
    give = round(N * 0.18)
    arm_fwd(m.armL, [(give, 0), (give + 6, 1.5), (give + 26, 1.5), (give + 30, 0)]); ky(m.armL, give + 6, -0.7)   # towards Kmicic
    arm_fwd(m.armR, [(give + 26, 0), (give + 32, 1.5)]); ky(m.armR, give + 32, 0.7)                                  # ...over to Kuklinowski
    laugh(kk, give + 34, round(N * 0.42))
    hands = round(N * 0.3)
    arm_fwd(kk.armL, [(hands, 0), (hands + 5, 1.0)]); arm_fwd(kk.armR, [(hands, 0), (hands + 5, 1.0)]); arm_in(kk, hands + 5, 0.7)
    # --- the barn
    door = barn(0, 0)
    door.rotation_euler.z = 0
    kb = noble("KmicicB", "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag="Kmicic", pos=(0, 1.05, 0))
    place(kb, (0, 1.05), (0, -10)); tied(kb)
    struggle(kb, round(N * 0.45), PF(1), amp=0.12, step=8)
    kb2 = noble("KuklB", "kontusz_black", C(34, 32, 36), C(50, 44, 40), tag="Kuklinowski", pos=(-6, -1, 0), grin=True)
    ent = round(N * 0.45)
    move(kb2, [(ent, (-8.0, -1.0)), (ent + 30, (-1.6, -0.9))], period=14)
    face(kb2, ent + 31, (0, 1.05), turn=4)
    t, L = torch_obj(kb2)
    hide(t, [(1, True), (PF(1) - 6, False)])
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=PF(1) - 7); flicker(L, PF(1) - 6, N, 90)
    burn = PF(1)
    locs(kb2.root, [(burn - 6, (-1.6, -0.9, 0)), (burn + 6, (-0.85, 0.2, 0))])
    face(kb2, burn + 7, (0, 1.05), turn=3)
    arm_fwd(kb2.armR, [(burn - 6, 0.4), (burn + 6, 1.35)])
    exclaim(kb, burn + 8, "!!", (1, 0.3, 0.3), z=3.9)
    struggle(kb, burn + 6, N, amp=0.3, step=4)
    laugh(kb2, burn + 12, N)
    cuts([(0, (ox + 0.2, -6.0, 2.3), (ox, 1.8, 1.9), (ox + 0.2, -5.4, 2.3), (ox, 1.8, 1.9)),
          (0.44, (2.8, -5.2, 2.6), (-1.6, 0.4, 1.6), (2.4, -4.8, 2.6), (-0.8, 0.4, 1.6)),
          (1, (1.2, -2.8, 2.0), (-0.3, 0.7, 1.6), (1.0, -2.5, 2.0), (-0.3, 0.7, 1.6))])

def shot13():  # he is rescued by the Kiemliczes, his old soldiers now in Swedish service
    door = barn(0, 0)
    kb = noble("Kmicic", "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag="Kmicic", pos=(0, 1.05, 0))
    place(kb, (0, 1.05), (0, -10)); ropes = tied(kb)
    kk = noble("Kuklinowski", "kontusz_black", C(34, 32, 36), C(50, 44, 40), tag="Kuklinowski", pos=(-0.85, 0.2, 0), grin=True)
    place(kk, (-0.85, 0.2), (0, 1.05))
    t, L = torch_obj(kk); flicker(L, 1, 30, 90); L.data.energy = 0; L.data.keyframe_insert("energy", frame=31)
    arm_fwd(kk.armR, [(1, 1.2), (16, 1.2), (20, 0.2)])
    hide(t, [(1, False), (30, True)])
    burst = 6
    door.rotation_euler.z = 0; door.keyframe_insert("rotation_euler", frame=burst)
    door.rotation_euler.z = 1.5; door.keyframe_insert("rotation_euler", frame=burst + 5)
    face(kk, burst + 6, (-7, -1.0), turn=4)
    exclaim(kk, burst + 8, "?!", (1, 0.85, 0.3), z=3.9)
    fam = [kiemlicz("Kiemlicz", C(180, 180, 180)), kiemlicz("Kosma", C(110, 80, 50)), kiemlicz("Damian", C(130, 96, 60))]
    stops = [(-2.0, -0.6), (-1.6, 0.9), (-0.9, -1.6)]
    for i, (c, st) in enumerate(zip(fam, stops)):
        c.root.location = (-9.5, -1.0, 0)
        move(c, [(burst + 2 + i * 5, (-9.5, -1.0 + 0.3 * i)), (burst + 26 + i * 5, st)], period=10, swing=0.7)
        face(c, burst + 27 + i * 5, (-0.85, 0.2), turn=3)
    grab = burst + 32
    for c in fam[:2]:
        arm_fwd(c.armL, [(grab, 0.2), (grab + 5, 1.5)]); arm_fwd(c.armR, [(grab, 0.2), (grab + 5, 1.5)])
    kz(kk.root, grab + 6, kk.facing)
    locs(kk.root, [(grab + 6, (-0.85, 0.2, 0)), (grab + 12, (-0.3, -0.7, 1.0)), (grab + 18, (0.2, -1.6, 0.27))])
    kx(kk.root, grab + 6, 0); kx(kk.root, grab + 18, -math.pi / 2)
    hide(kk.tag, [(1, False), (grab + 8, True)])
    a = kk.facing
    dizzy((0.2 - 1.75 * math.sin(a), -1.6 + 1.75 * math.cos(a), 0.75), grab + 20, N + 10, "dzk")
    free = grab + 40
    move(fam[2], [(free - 14, stops[2]), (free - 2, (0.3, 0.5))], period=12)
    face(fam[2], free - 1, (0, 1.05), turn=3)
    arm_fwd(fam[2].armR, [(free - 2, 0.2), (free + 4, 1.3), (free + 10, 0.2)])
    hide(ropes, [(1, False), (free + 4, True)])
    kx(kb.armL, free + 4, 0.5); kx(kb.armR, free + 4, 0.5)
    arm_fwd(kb.armL, [(free + 10, 2.9)]); arm_fwd(kb.armR, [(free + 10, 2.9)]); ky(kb.armL, free + 4, 0.0); ky(kb.armR, free + 4, 0.0)
    ky(kb.armL, free + 10, -0.25); ky(kb.armR, free + 10, 0.25)
    for c in fam:
        idle(c, free, N)
    cam([(1, (4.0, -5.0, 2.8), (-1.6, 0.0, 1.5)), (N, (3.4, -4.4, 2.6), (-1.2, 0.0, 1.4))])

def shot14():  # Kmicic ties Kuklinowski up exactly the way he was tied, and escapes
    light_preset("dawn")
    door = barn(0, 0)
    door.rotation_euler.z = 1.5
    kk = noble("Kuklinowski", "kontusz_black", C(34, 32, 36), C(50, 44, 40), tag="Kuklinowski", pos=(0, 1.05, 0), grin=False)
    place(kk, (0, 1.05), (0, -10)); tied(kk); struggle(kk, 1, N, amp=0.2, step=6)
    exclaim(kk, 10, "?!", (1, 0.3, 0.3), z=3.9)
    k = kmicic((0.2, -1.4, 0)); place(k, (0.2, -1.4), (0, 1.05)); idle(k, 1, N)
    cross_arms(k, 4); nod_talk(k, 8, 40, speed=6)
    fam = [kiemlicz("Kiemlicz", C(180, 180, 180)), kiemlicz("Kosma", C(110, 80, 50)), kiemlicz("Damian", C(130, 96, 60))]
    for c, p in zip(fam, ((-2.4, -0.8), (-2.8, 0.6), (-1.6, -2.4))):
        place(c, p, (0, 1.05)); idle(c, 1, N); laugh(c, 14, 40)
    out = round(N * 0.33)
    arm_fwd(k.armL, [(out - 2, 1.0), (out + 2, 0)]); arm_fwd(k.armR, [(out - 2, 1.0), (out + 2, 0)]); arm_in(k, out + 2, 0)
    move(k, [(out, (0.2, -1.4)), (out + 26, (-8.5, -1.0))], period=10, swing=0.7)
    for i, c in enumerate(fam):
        p = (c.root.location.x, c.root.location.y)
        move(c, [(out + 3 + i * 3, p), (out + 26 + i * 3, (-8.5, -1.0 + 0.4 * i))], period=10, swing=0.7)
    # outside: they gallop away at dawn
    ox = 300
    barn_outside(ox, 0, "dawn")
    cut = round(N * 0.56)
    riders = [noble("KmicicR", "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag="Kmicic")] + \
             [kiemlicz(n + "R", h, tag=n) for n, h in (("Kiemlicz", C(180, 180, 180)), ("Kosma", C(110, 80, 50)), ("Damian", C(130, 96, 60)))]
    for i, r in enumerate(riders):
        h = horse(f"rh{i}", (0, 0, 0)); ride(r, h)
        y = -7.5 - (i % 2) * 1.6; x0 = ox - 2 - i * 2.4
        move_horse(h, [(cut - 4, (x0, y)), (N + 10, (x0 + 22, y - 3))], period=10)
    cuts([(0, (3.4, -5.2, 2.6), (-1.0, 0.0, 1.5), (3.0, -4.8, 2.6), (-1.6, -0.4, 1.5)),
          (0.56, (ox + 10, -17, 2.6), (ox + 2, -8, 1.8), (ox + 12, -17, 2.4), (ox + 9, -9, 1.8))])

def shot15():  # without the gun the Swedes lose hope and soon lift the siege
    # --- the wreck
    battery(0, 0, night=False, gun=False)
    mesh_obj("scorch", [{"lo": (-5, -5, 0.0), "hi": (5, 5, 0.02), "tile": 1}], SCORCH)
    for i in range(12):
        p = mesh_obj(f"wr{i}", [((-0.4, -0.7, -0.3), (0.4, 0.7, 0.3))], random.choice([BRONZE, BRONZE, WOOD]), None, (random.uniform(-4, 4), random.uniform(-4, 4), 0.3))
        p.rotation_euler.z = random.uniform(0, 3)
    puff("smk", (0, 3, 0.5), 1, 4, 0.9, SMOKE, rise=6, life=140)
    m = miller((0, -2.2, 0)); place(m, (0, -2.2), (0, 0)); idle(m, 1, PF(1))
    kx(m.head, 20, 0); kx(m.head, 30, 0.45); hands_to_face(m, 40, 10)
    for i, p in enumerate(((-2.4, -2.8), (2.2, -3.0), (-1.2, -4.0))):
        s = swede(i, (*p, 0)); place(s, p, (0, 0)); idle(s, 1, PF(1)); kx(s.head, 24 + i * 4, 0.5); arm_fwd(s.armR, [(1, 0.35)])
    exclaim(m, 64, "...", (0.75, 0.82, 1.0), z=3.6)
    # --- the army marches away from the hill
    ox = 900
    jasna_gora(ox, 40, "dawn")
    i = 10
    for r in range(4):
        for j in range(6):
            x0 = ox - 4 + j * 1.6; y0 = 4 - r * 1.8
            s = swede(i, (x0, y0, 0)); i += 1
            if r == 0 and j == 2:
                carried_flag(s)
            move(s, [(PF(1) - 6, (x0, y0)), (N, (x0 + 1.5, y0 - 14))], period=14, swing=0.5, arms=False)
            arm_fwd(s.armR, [(1, 0.35)])
    mh = horse("mh15", (0, 0, 0)); mr = miller(name="MillerB"); ride(mr, mh)
    move_horse(mh, [(PF(1) - 6, (ox + 6.5, 2)), (N, (ox + 8, -12))], period=14)
    # --- the defenders cheer on the wall
    rx = -600
    rampart(rx, 0, "dawn", camp=False)
    k = kmicic((rx + 1.2, 0.7, 0)); place(k, (rx + 1.2, 0.7), (rx + 1.2, -10)); idle(k, 1, N)
    monks = [paulin(i, (rx + x, 1.1, 0)) for i, x in enumerate((-0.4, 2.8, -2.0))]
    for c in monks:
        place(c, (c.root.location.x, c.root.location.y), (rx, -10)); idle(c, 1, N)
    cheer = round(N * 0.74)
    for c in [k] + monks:
        f0 = cheer + random.randint(0, 6)
        arm_fwd(c.armL, [(f0, 0), (f0 + 6, 2.9)]); arm_fwd(c.armR, [(f0, 0), (f0 + 6, 2.9)])
        f, s = f0 + 6, 1
        while f < N:
            klz(c.root, f, 0.25 if s > 0 else 0); f += 7; s = -s
    cuts([(0, (0.4, -7.4, 2.4), (0, -1.0, 1.6), (0.3, -6.6, 2.3), (0, -1.0, 1.6)),
          (1, (ox + 14, -24, 9), (ox + 3, 6, 5), (ox + 13, -26, 10), (ox + 1, 10, 7)),
          (0.72, (rx + 0.9, -5.0, 2.9), (rx + 0.6, 0.8, 2.3), (rx + 0.8, -5.8, 3.1), (rx + 0.6, 0.8, 2.6))])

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
