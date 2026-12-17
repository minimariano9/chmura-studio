"""'Dżuma' (Camus) blocky animation - Oran in the 1940s: streets, hospital, church, courtroom, city gate.
  & "E:\\blender.exe" --background --python dzuma_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python dzuma_shots.py -- --shot 3                (whole shot)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction, seated() puts the thighs forward.
"""
import os
_p = open(os.path.join(KIT, "pijanstwo", "pijanstwo_shots.py"), encoding="utf-8").read()
exec(_p[:_p.rindex("# ===================================================================== shots")])

WHITEWASH = mat_tex("ww", 8, 8, C(238, 232, 218), 0.05)
OCHRE = mat_tex("ochre", 8, 8, C(214, 170, 110), 0.06)
SANDY = mat_tex("sandy", 16, 16, C(206, 184, 140), 0.1)
SHUTTER = mat_flat("shutterb", C(50, 100, 160))
TILE_W = mat_tex("tilew", 16, 16, None, 0.03, lambda x, y: C(230, 232, 228) if x % 8 and y % 8 else C(190, 196, 196))
PALM = mat_tex("palm", 8, 8, None, 0.12, lambda x, y: C(60, 120, 50) if random.random() > 0.25 else C(40, 90, 36))
OUTFITS.update({
    "doctor":   dict(main=C(244, 244, 240), sleeve=C(244, 244, 240), pants=C(70, 70, 80), boots=C(30, 24, 20)),
    "suit_tan": dict(main=C(180, 150, 110), sleeve=C(180, 150, 110), pants=C(150, 124, 90), boots=C(60, 40, 28)),
    "suit_grey": dict(main=C(110, 110, 118), sleeve=C(110, 110, 118), pants=C(90, 90, 98), boots=C(30, 24, 20)),
    "suit_dark": dict(main=C(50, 46, 44), sleeve=C(50, 46, 44), pants=C(40, 38, 36), boots=C(30, 24, 20)),
    "cassock":  dict(main=C(24, 24, 28), sleeve=C(24, 24, 28), pants=C(24, 24, 28), boots=C(20, 20, 20)),
    "robe":     dict(main=C(24, 24, 28), sleeve=C(24, 24, 28), pants=C(24, 24, 28), boots=C(20, 20, 20)),
    "pajamas":  dict(main=C(170, 200, 230), sleeve=C(170, 200, 230), pants=C(170, 200, 230), boots=C(230, 210, 190)),
    "nurse":    dict(main=C(244, 244, 240), sleeve=C(244, 244, 240), pants=C(244, 244, 240), boots=C(240, 240, 240)),
    "uniform40": dict(main=C(150, 130, 90), sleeve=C(150, 130, 90), pants=C(130, 112, 80), boots=C(40, 30, 24)),
})

# ===================================================================== props
def armband(c):
    mesh_obj(c.name + "_armband", [((-0.13, -0.13, -0.2), (0.13, 0.13, -0.08), 0), ((-0.04, -0.135, -0.18), (0.04, -0.13, -0.1), 1)],
             [WHITE, mat_flat("redcross", C(200, 20, 30))], c.armL)
def stethoscope(c):
    mesh_obj(c.name + "_steth", [((-0.2, -0.14, 0.62), (0.2, -0.12, 0.7)), ((-0.2, -0.14, 0.3), (-0.16, -0.12, 0.7)), ((0.12, -0.14, 0.25), (0.2, -0.12, 0.33))],
             mat_flat("stethc", C(30, 30, 30)), c.body)
def fedora(c, col=C(70, 60, 50)):
    m = mat_flat(c.name + "_fed", col)
    mesh_obj(c.name + "_fedora", [((-0.36, -0.36, 0.48), (0.36, 0.36, 0.53), 0), ((-0.25, -0.25, 0.5), (0.25, 0.25, 0.76), 0), ((-0.26, -0.26, 0.55), (0.26, 0.26, 0.6), 1)],
             [m, BLACK], c.head)
def bag(c, col=C(60, 40, 28)):
    return mesh_obj(c.name + "_bag", [((-0.22, -0.1, -1.0), (0.22, 0.1, -0.7))], mat_flat(c.name + "_bagc", col), c.armR)
def telegram(c):
    t = mesh_obj(c.name + "_tel", [((-0.22, -0.02, -0.15), (0.22, 0.0, 0.15))], PAPER, c.armR, (0, -0.15, -0.7)); t.rotation_euler.x = -math.pi / 2
    return t
def rat(name, keys):
    root = link(bpy.data.objects.new(name, None))
    g = mat_flat("ratc", C(90, 84, 80))
    mesh_obj(name + "_b", [((-0.1, -0.2, 0.0), (0.1, 0.15, 0.14)), ((-0.06, -0.3, 0.02), (0.06, -0.2, 0.12)), ((-0.015, 0.15, 0.03), (0.015, 0.45, 0.05))], g, root)
    cur = 0.0
    for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
        a = _near(ang_to(p0, p1), cur)
        kz(root, f0, a); kz(root, f1, a); cur = a
        root.location = (p0[0], p0[1], 0); root.keyframe_insert("location", frame=f0)
        root.location = (p1[0], p1[1], 0); root.keyframe_insert("location", frame=f1)
    return root
def hospital_bed(x, y, rot=0.0):
    root = link(bpy.data.objects.new("hbed", None)); root.location = (x, y, 0); root.rotation_euler.z = rot
    mesh_obj("hbedm", [((-0.6, -1.1, 0), (0.6, 1.1, 0.55), 0), ((-0.65, 1.0, 0), (0.65, 1.15, 1.1), 1), ((-0.55, -1.05, 0.55), (0.55, 1.0, 0.68), 2),
                       ((-0.45, 0.55, 0.68), (0.45, 0.95, 0.8), 2)], [mat_flat("bedframe", C(200, 200, 205)), STEEL, WHITE], root)
    return root
def patient_in_bed(c, x, y):
    """lies along +Y with the head at the pillow end (y + ~0.8), face up"""
    c.root.location = (x, y - 0.95, 0.7); c.root.rotation_euler = (-math.pi / 2, 0, 0)
    mesh_obj(c.name + "_blanket", [((x - 0.55, y - 1.0, 0.68), (x + 0.55, y + 0.35, 1.0))], mat_flat("hblanket", C(190, 205, 220)))

# ===================================================================== sets
def palm(x, y, h=5):
    mesh_obj("palm_t", [((x - 0.15, y - 0.15, i * 0.5), (x + 0.15, y + 0.15, i * 0.5 + 0.5)) for i in range(h * 2)], BARK)
    leaves = []
    for a in range(6):
        ang = a / 6 * 2 * math.pi
        for k in range(4):
            r = 0.3 + 0.35 * k
            leaves.append(((x + r * math.cos(ang) - 0.15, y + r * math.sin(ang) - 0.15, h - 0.1 * k * k), (x + r * math.cos(ang) + 0.15, y + r * math.sin(ang) + 0.15, h + 0.12 - 0.1 * k * k)))
    mesh_obj("palm_l", leaves, PALM)

def oran_house(x, y_face, side, w, floors, mat):
    d = 7; y0, y1 = (y_face, y_face + d) if side > 0 else (y_face - d, y_face)
    h = floors * 3.0
    mesh_obj("oh", [{"lo": (x, y0, 0), "hi": (x + w - 0.1, y1, h), "tile": 1}], mat)
    mesh_obj("oh_roof", [{"lo": (x - 0.05, y0, h), "hi": (x + w - 0.05, y1, h + 0.25), "tile": 1}], mat_flat("parapet", C(230, 224, 210)))
    sgn = -side
    def fb(lo, hi):
        return (tuple(min(a, b) for a, b in zip(lo, hi)), tuple(max(a, b) for a, b in zip(lo, hi)))
    sh, wn = [], []
    for k in range(floors):
        for wx in np.arange(x + 1.0, x + w - 1.0, 2.0):
            z0 = 3.0 * k + 0.8
            if k == 0 and abs(wx - (x + w / 2)) < 1.0:
                continue
            wn.append(fb((wx, y_face, z0), (wx + 0.8, y_face + 0.04 * sgn, z0 + 1.5)))
            closed = random.random() < 0.6                       # most shutters closed: the town hides from the plague
            if closed:
                sh.append(fb((wx - 0.05, y_face, z0), (wx + 0.85, y_face + 0.06 * sgn, z0 + 1.5)))
            else:
                sh.append(fb((wx - 0.45, y_face, z0), (wx - 0.05, y_face + 0.06 * sgn, z0 + 1.5)))
                sh.append(fb((wx + 0.85, y_face, z0), (wx + 1.25, y_face + 0.06 * sgn, z0 + 1.5)))
    mesh_obj("oh_win", wn, GLASS_DARK); mesh_obj("oh_shut", sh, SHUTTER)
    dx = x + w / 2
    mesh_obj("oh_door", [fb((dx - 0.6, y_face, 0), (dx + 0.6, y_face + 0.05 * sgn, 2.2)), fb((dx - 0.4, y_face, 2.2), (dx + 0.4, y_face + 0.05 * sgn, 2.5))], mat_flat("arch", C(110, 70, 40)))

def oran_street(ox=0, oy=0, mode="dusk", length=40):
    light_preset(mode)
    ground("sandy", SANDY, 70, ox, oy, -0.01)
    random.seed(23)
    for side in (1, -1):
        x = ox - length
        while x < ox + length:
            w = random.choice([6, 7, 8])
            oran_house(x, oy + 6 if side > 0 else oy - 6, side, w, random.choice([2, 3]), random.choice([WHITEWASH, WHITEWASH, OCHRE]))
            x += w
    for x in (ox - 12, ox + 6, ox + 18):
        palm(x, oy + 4.6, random.randint(4, 6))
    mesh_obj("poster", [((ox + 2.0, oy + 5.94, 1.4), (ox + 3.6, oy + 5.98, 2.6))], PAPER)
    text3d("kwar", "KWARANTANNA", (ox + 2.8, oy + 5.92, 2.25), 0.16, mat_flat("redink", C(180, 20, 20)), rot=(math.pi / 2, 0, 0))

def city_gate(ox=0, oy=0, mode="night"):
    walls(ox, oy, mode=mode, ground_mat=SANDY)
    if "gate" in bpy.data.objects:
        bpy.data.objects["gate"].data.materials[0] = mat_flat("gate_iron", C(50, 50, 56))

def ward(ox=0, oy=0, lights=True):
    room(ox, oy, 14, 10, 4.5, WHITEWASH, TILE_W, back_window=True, lights=lights)
    mesh_obj("ward_cross", [((ox - 0.08, oy + 4.9, 3.0), (ox + 0.08, oy + 4.95, 3.9)), ((ox - 0.35, oy + 4.9, 3.5), (ox + 0.35, oy + 4.95, 3.65))], mat_flat("redcross", C(200, 20, 30)))
    beds = []
    for i, x in enumerate((ox - 4.5, ox - 1.5, ox + 1.5, ox + 4.5)):
        beds.append((x, oy + 3.0)); hospital_bed(x, oy + 3.0)
    return beds

def church(ox=0, oy=0):
    room(ox, oy, 14, 14, 7.0, STONE, STONE, back_window=False, lights=False)
    for x in (ox - 4, ox, ox + 4):
        mesh_obj("stained", [((x - 0.8, oy + 6.9, 2.5), (x + 0.8, oy + 6.95, 5.6))], mat_flat("stainedg", C(120, 140, 220), 0.3, emit=1.2))
    mesh_obj("altar", [((ox - 1.8, oy + 5.6, 0), (ox + 1.8, oy + 6.4, 1.1))], WHITE)
    mesh_obj("pulpit", [((ox + 3.2, oy + 2.6, 0), (ox + 4.4, oy + 3.8, 2.0), 0), ((ox + 3.1, oy + 2.5, 2.0), (ox + 4.5, oy + 3.9, 2.2), 0)], [WOOD])
    for row in range(5):
        y = oy - 3.0 + row * 1.2
        mesh_obj("pew", [((ox - 4.5, y, 0.45), (ox - 0.6, y + 0.45, 0.55)), ((ox - 4.5, y + 0.4, 0.55), (ox - 0.6, y + 0.48, 1.1)),
                         ((ox + 0.6, y, 0.45), (ox + 4.5, y + 0.45, 0.55)), ((ox + 0.6, y + 0.4, 0.55), (ox + 4.5, y + 0.48, 1.1))], WOOD)
    point((ox, oy + 2, 5.5), 260, (1, 0.85, 0.65), 2.0); point((ox + 3.8, oy + 1.4, 3.8), 120, (1, 0.8, 0.6), 0.6)

def courtroom(ox=0, oy=0):
    room(ox, oy, 12, 10, 5.0, PLANK, PARQUET, back_window=False, lights=False)
    mesh_obj("bench_j", [((ox - 2.5, oy + 3.4, 0), (ox + 2.5, oy + 4.2, 1.6))], WOOD)
    mesh_obj("dock", [((ox + 2.4, oy + 0.4, 0), (ox + 4.0, oy + 1.8, 1.1))], WOOD)
    mesh_obj("gallery", [((ox - 4.6, oy - 2.6, 0.45), (ox - 1.6, oy - 2.1, 0.55))], WOOD)
    point((ox, oy, 4.0), 450, (1, 0.8, 0.55), 2.0); point((ox - 2, oy - 3.5, 3.0), 200, (1, 0.85, 0.65), 1.5)

# ===================================================================== cast
def rieux(pos=(0, 0, 0), name="Rieux", **k):
    c = make_char(name, "doctor", pos, 0, hair=C(40, 30, 24), eye=C(70, 90, 120), tag="Rieux", **k)
    mesh_obj(name + "_coat", [((-0.29, -0.16, 0.25), (0.29, 0.16, 0.8))], WHITE, c.root); stethoscope(c); return c
def tarrou(pos=(0, 0, 0), name="Tarrou", young=False, **k):
    c = make_char(name, "suit_grey", pos, 0, hair=C(60, 40, 26), eye=C(60, 110, 190), tag="Tarrou", **k)
    if young:
        c.root.scale = (0.65, 0.65, 0.65)
        if c.tag:
            c.tag.location.z = 3.0
    else:
        armband(c)
    return c
def cottard(pos=(0, 0, 0), **k):
    c = make_char("Cottard", "suit_dark", pos, 0, hair=C(30, 24, 20), eye=C(60, 60, 60), grin=True, beard=None, tag="Cottard", tag_z=2.95, **k)
    fedora(c, C(40, 36, 34)); return c
def rambert(pos=(0, 0, 0), **k):
    c = make_char("Rambert", "suit_tan", pos, 0, hair=C(120, 80, 40), eye=C(60, 110, 190), tag="Rambert", tag_z=2.95, **k)
    fedora(c, C(110, 90, 60)); mesh_obj("Rambert_coat", [((-0.29, -0.16, 0.2), (0.29, 0.16, 0.8))], mat_flat("trench", C(180, 150, 110)), c.root)
    return c
def paneloux(pos=(0, 0, 0), **k):
    c = make_char("Paneloux", "cassock", pos, 0, hair=C(40, 30, 24), eye=C(60, 60, 60), glasses=True, tag="Paneloux", **k)
    long_skirt(c, C(24, 24, 28)); mesh_obj("Paneloux_collar", [((-0.08, -0.14, 0.68), (0.08, -0.12, 0.75))], WHITE, c.body); return c
def othon(pos=(0, 0, 0), **k):
    c = make_char("Othon", "suit_dark", pos, 0, hair=C(50, 40, 34), eye=C(60, 60, 60), beard=None, tag="Othon", **k)
    mustache(c, C(50, 40, 34)); return c
def filip(pos=(0, 0, 0)):
    c = make_char("Filip", "pajamas", pos, 0, hair=C(150, 100, 50), eye=C(60, 110, 190), sleepy=True, tag="Filip")
    c.root.scale = (0.6, 0.6, 0.6); return c
def prokurator(pos=(0, 0, 0)):
    c = make_char("Prokurator", "robe", pos, 0, hair=C(60, 50, 40), eye=C(60, 60, 60), beard=C(60, 50, 40), tag="Prokurator")
    long_skirt(c, C(24, 24, 28)); mesh_obj("prok_band", [((-0.08, -0.14, 0.6), (0.08, -0.12, 0.75))], WHITE, c.body); return c
def oskarzony(pos=(0, 0, 0)):
    return make_char("Oskarzony", "suit_grey", pos, 0, hair=C(90, 70, 50), eye=C(70, 70, 70), tag="Oskarżony")
def patient(i, pos=(0, 0, 0)):
    return make_char(f"Chory{i}", "pajamas", pos, 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(150, 100, 50)]), sleepy=True)
def volunteer(i, pos=(0, 0, 0)):
    c = make_char(f"Ochotnik{i}", random.choice(["suit_grey", "suit_tan", "suit_dark"]), pos, 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(150, 100, 50)]))
    armband(c); return c
def nurse(i, pos=(0, 0, 0)):
    c = make_char(f"Pielegniarka{i}", "nurse", pos, 0, hair=C(60, 40, 26), long_hair=True)
    long_skirt(c, C(244, 244, 240))
    mesh_obj(f"Pielegniarka{i}_cap", [((-0.22, -0.22, 0.46), (0.22, 0.22, 0.58), 0), ((-0.05, -0.23, 0.48), (0.05, -0.22, 0.56), 1)], [WHITE, mat_flat("redcross", C(200, 20, 30))], c.head)
    return c
def policeman(pos=(0, 0, 0)):
    c = make_char("Policjant", "uniform40", pos, 0, hair=C(40, 30, 24), eye=C(60, 60, 60), tag="Policja", tag_z=2.8)
    cap(c, C(40, 50, 90)); return c

def fill_beds(beds, start=0, skip=()):
    for i, (x, y) in enumerate(beds):
        if i in skip:
            continue
        p = patient(start + i); patient_in_bed(p, x, y)

def stretcher(name, a, b):
    """two volunteers carry a stretcher between them (a in front, b behind); call after positioning them"""
    s = mesh_obj(name, [((-0.35, -1.0, 0.0), (0.35, 1.0, 0.06), 0), ((-0.4, -1.3, -0.02), (-0.34, 1.3, 0.04), 1), ((0.34, -1.3, -0.02), (0.4, 1.3, 0.04), 1)],
                 [mat_flat("canvas2", C(220, 214, 190)), WOOD], a.root, (0, 1.4, 0.85))
    for c in (a, b):
        arm_fwd(c.armL, [(1, 0.5)]); arm_fwd(c.armR, [(1, 0.5)])
    return s

# ===================================================================== shots
def shot1():   # title: plague in Oran
    oran_street()
    for i in range(6):
        y = random.uniform(-3, 3); x0 = random.uniform(-14, -6)
        rat(f"rat{i}", [(1 + i * 4, (x0, y)), (N, (x0 + random.uniform(8, 14), y + random.uniform(-1, 1)))])
    cam([(1, (-8, -3.6, 2.4), (4, 2, 2.6)), (N, (-6, -3.0, 1.6), (4, 1, 1.2))])

def shot2():   # Dr Rieux fights the epidemic beyond his strength
    oran_street()
    r = rieux(); r.root.location = (-5, -1.2, 0); bag(r)
    move(r, [(1, (-5, -1.2)), (PF(1) - 4, (0, -1.2))], period=14)
    beds = ward(60, 0); fill_beds(beds, 0)
    r2 = rieux(name="RieuxB"); r2.root.location = (55.5, 1.6, 0)
    pts = [(55.5, 1.6), (58.5, 1.6), (61.5, 1.6), (64.5, 1.6)]
    keys = [(PF(1) - 4 + int(i * (N - PF(1)) / 3), p) for i, p in enumerate(pts)]
    move(r2, keys, period=12)
    sway(r2, PF(1), N, amp=0.1, period=20)                       # exhausted
    nr = nurse(0); place(nr, (63.5, 0.0), (60, 2)); idle(nr, 1, N)
    cuts([(0, (-1.0, -5.4, 2.0), (-3, -1.2, 1.8), (0.5, -5.0, 2.0), (0.0, -1.2, 1.8)),
          (1, (60, -3.4, 2.6), (59, 2, 1.4), (61, -3.4, 2.6), (63, 2, 1.4))])

def shot3():   # he doesn't think he is a hero
    ward(0, 0)
    r = rieux(); place(r, (0, 1.0), (0, -10)); idle(r, 1, N)
    float_text("bohater", "BOHATER?", (0.0, 0.2, 3.2), 0.4, (1, 0.85, 0.3), 4)
    f, s = 8, 1
    while f < N:
        kz(r.head, f, 0.35 * s); f += 6; s = -s
    arm_fwd(r.armR, [(10, 0), (16, 1.6)]); ky(r.armR, 16, 0)
    cam([(1, (0.3, -2.2, 2.1), (0, 1.0, 2.1)), (N, (0.3, -1.8, 2.1), (0, 1.0, 2.2))])

def shot4():   # he helps because it is simply his duty as a doctor
    beds = ward(0, 0); fill_beds(beds, 0)
    r = rieux(); place(r, (-0.6, 1.4), (-1.5, 3.0)); idle(r, 1, N)
    kx(r.head, 8, 0); kx(r.head, 14, 0.35)                       # bends over the patient
    arm_fwd(r.armR, [(6, 0), (14, 1.2)])                         # stethoscope to the chest
    nod_talk(r, 20, N)
    nr = nurse(0); place(nr, (-2.6, 1.2), (-1.5, 3.0)); idle(nr, 1, N)
    cam([(1, (0.6, -1.4, 2.2), (-1.0, 2.4, 1.2)), (N, (0.4, -1.0, 2.1), (-1.0, 2.4, 1.2))])

def shot5():   # despite everything he loses his friend and his wife
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK, back_window=True, lights=False)
    point((0.8, 0.0, 2.6), 70, (1, 0.75, 0.45), 0.4); point((0, 3.6, 2.4), 40, (0.5, 0.6, 1.0), 1.5)
    r = rieux(); place(r, (0, 1.2), (0, -10)); idle(r, 1, N); telegram(r)
    arm_fwd(r.armR, [(1, 1.1)])
    kx(r.head, 1, 0.1); kx(r.head, round(N * 0.5), 0.45)
    mesh_obj("phframe", [((1.2, 1.9, 0.9), (1.6, 2.0, 1.4))], GILT)
    mesh_obj("phtable", [((0.9, 1.6, 0), (1.9, 2.3, 0.9))], WOOD)
    t = tarrou(name="TarrouG"); place(t, (-1.8, 2.6), (0, 1.2)); mx = ghost_all(t, (0.8, 0.9, 1.0), 0.5)
    fade(mx, [(1, 0.5), (round(N * 0.45), 0.5), (N - 6, 0.0)])
    if t.tag:
        hide(t.tag, [(1, False), (round(N * 0.6), True)])
    cam([(1, (0.3, -1.8, 2.0), (-0.3, 1.6, 1.9)), (N, (0.2, -1.2, 1.9), (-0.3, 1.6, 1.9))])

def shot6():   # Tarrou founds volunteer sanitary teams and becomes Rieux's closest friend
    oran_street()
    t = tarrou(); place(t, (0, 1.6), (0, -10)); idle(t, 1, N)
    board = mesh_obj("clipboard", [((-0.2, -0.02, -0.25), (0.2, 0.0, 0.25))], PAPER, t.armR, (0, -0.15, -0.7)); board.rotation_euler.x = -1.0
    arm_fwd(t.armR, [(1, 1.0)])
    vols = []
    for i in range(6):
        v = volunteer(i); x0, y0 = -8 + i * 0.4, -3.0 + (i % 2) * 0.6
        v.root.location = (x0, y0, 0)
        tx = -2.5 + i * 1.0
        move(v, [(PF(1) - 6 + i * 3, (x0, y0)), (PF(1) + 24 + i * 3, (tx, -0.4))], period=12)
        face(v, PF(1) + 26 + i * 3, (tx, 1.6), turn=4)
        vols.append(v)
    r = rieux(); place(r, (1.6, 1.8), (0, 1.6)); idle(r, 1, N)
    face(t, PF(1) + 30, (1.6, 1.8), turn=4)
    arm_fwd(t.armL, [(PF(1) + 34, 0), (PF(1) + 40, 1.4)]); arm_fwd(r.armR, [(PF(1) + 34, 0), (PF(1) + 40, 1.4)])     # handshake
    cuts([(0, (0.3, -1.4, 2.0), (0, 1.6, 2.0), (0.2, -1.0, 2.0), (0, 1.6, 2.0)),
          (1, (0.0, -6.0, 2.6), (-0.5, 0.6, 1.5), (0.0, -5.4, 2.6), (0.0, 0.8, 1.5))])

def shot7():   # as a boy he saw his father, a prosecutor, demand the death penalty
    courtroom(0, 0)
    boy = tarrou(name="TarrouM", young=True); place(boy, (-3.0, -2.35), (2.0, 1.5)); seated(boy)
    pr = prokurator(); place(pr, (0.0, 1.4), (3.2, 1.1)); idle(pr, 1, N)
    os_ = oskarzony(); place(os_, (3.2, 1.1), (0.0, 1.4)); idle(os_, 1, N); kx(os_.head, 1, 0.35)
    j = othon(); j.root.name = "Sedzia"
    if j.tag:
        j.tag.data.body = "Sędzia"
    place(j, (0, 3.8), (0, -10)); j.root.location.z = 0.4; idle(j, 1, N)
    point_at(pr, PF(2) + 2, (3.2, 1.1))
    kx(boy.head, PF(2) + 10, 0); kx(boy.head, PF(2) + 18, 0.25)
    cuts([(0, (-4.2, -4.4, 1.6), (-3.0, -2.35, 1.2), (-4.0, -4.0, 1.6), (-3.0, -2.35, 1.2)),
          (1, (-1.6, -2.2, 2.0), (0.4, 1.4, 1.8), (-1.4, -1.8, 2.0), (0.4, 1.4, 1.8)),
          (2, (1.6, -2.6, 2.2), (1.6, 1.4, 1.6), (1.6, -2.2, 2.2), (1.6, 1.4, 1.6))])

def shot8():   # since then he wants to protect human life at any cost
    oran_street()
    t = tarrou(); v = volunteer(9)
    t.root.location = (-6, -1.0, 0); v.root.location = (-8.8, -1.0, 0)
    move(t, [(1, (-6, -1.0)), (N, (1.0, -1.0))], period=14); move(v, [(1, (-8.8, -1.0)), (N, (-1.8, -1.0))], period=14)
    st = stretcher("nosze", t, v); st.location = (0, 1.4, 0.85)
    p = patient(20); p.root.parent = st; p.root.location = (0, -0.9, 0.1); p.root.rotation_euler = (-math.pi / 2, 0, 0)
    pop_heart("tlife", t.root, round(N * 0.5), z=2.8)
    cam([(1, (-3, -5.2, 2.2), (-6, -1, 1.4)), (N, (2, -5.2, 2.2), (0, -1, 1.4))])

def shot9():   # criminal Cottard is happy about the epidemic - in the chaos the police don't chase him
    oran_street()
    c = cottard(); place(c, (0.0, 2.0), (0, -10)); idle(c, 1, N)
    arm_fwd(c.armL, [(1, 0), (6, 1.1)]); arm_fwd(c.armR, [(1, 0), (6, 1.1)])
    f, s = 6, 1
    while f < PF(1):
        ky(c.armL, f, -0.45 - 0.15 * s); ky(c.armR, f, 0.45 - 0.15 * s); f += 4; s = -s
    pol = policeman(); pol.root.location = (-6, -1.0, 0)
    move(pol, [(PF(1) - 2, (-6, -1.0)), (N, (6, -1.0))], period=16)        # walks right past him
    hop = PF(1) + 10
    rotz(c.root, [(hop, 0), (hop + 24, 2 * math.pi)])                       # little happy dance
    laugh(c, hop, N)
    cuts([(0, (0.4, -1.0, 2.1), (0, 2.0, 2.1), (0.3, -0.6, 2.1), (0, 2.0, 2.2)),
          (1, (0.0, -5.6, 2.2), (0.0, 0.6, 1.6), (0.0, -5.2, 2.2), (0.0, 0.6, 1.6))])

def shot10():  # Rambert tries to flee to his love in Paris, but changes his mind and stays to fight
    city_gate(0, 0)
    ra = rambert(); ra.root.location = (-4.0, -7.0, 0)
    mesh_obj("suitcase", [((-0.1, -0.35, -1.0), (0.1, 0.35, -0.6))], mat_flat("suitc", C(110, 70, 40)), ra.armR)
    k1 = PF(1)
    move(ra, [(1, (-4.0, -7.0)), (k1 - 2, (-0.4, -3.2))], period=14)
    thought(ra, 10, "heart", z=3.4, f1=PF(2))
    float_text("paryz", "PARYŻ", (1.8, -0.7, 4.8), 0.45, (1, 0.85, 0.3), 6, PF(2))
    sm = make_char("Przemytnik", "suit_dark", (0, 0, 0), 0, hair=C(30, 24, 20), tag="Przemytnik"); fedora(sm)
    place(sm, (0.8, -1.2), (-0.4, -3.2)); idle(sm, 1, N)
    arm_fwd(sm.armR, [(k1, 0), (k1 + 6, 1.4)])                                # 'come on, now'
    face(ra, k1 + 8, (-0.4, -12), turn=8)                                      # stops and turns back
    exclaim(ra, PF(2) + 2, "!", (1, 0.85, 0.3), z=3.4)
    hands_to_face(ra, PF(3))
    # E: back in town, he joins the volunteers carrying a stretcher with Rieux
    oran_street(80, 0, mode="dusk")
    r = rieux(name="RieuxE"); r2 = rambert(); r2.root.name = "RambertE"
    for ob in [o for o in bpy.data.objects if o.name.startswith("Rambert_") and o.parent and o.parent.name == "RambertE"]:
        pass
    r.root.location = (74, -1.0, 0); r2.root.location = (71.2, -1.0, 0)
    armband(r2)
    move(r, [(PF(4) - 6, (74, -1.0)), (N, (80, -1.0))], period=14); move(r2, [(PF(4) - 6, (71.2, -1.0)), (N, (77.2, -1.0))], period=14)
    st = stretcher("nosze", r, r2); st.location = (0, 1.4, 0.85)
    cuts([(0, (-3.0, -11.5, 2.4), (-1.0, -3.0, 2.2), (-2.0, -10.0, 2.4), (-0.4, -2.6, 2.2)),
          (1, (2.6, -5.0, 2.0), (0.0, -2.0, 1.8), (2.4, -4.6, 2.0), (0.0, -2.2, 1.8)),
          (3, (-1.0, -5.8, 2.0), (-0.4, -3.2, 2.0), (-0.9, -5.4, 2.0), (-0.4, -3.2, 2.0)),
          (4, (75, -6.0, 2.2), (74, -1, 1.4), (79, -6.0, 2.2), (78, -1, 1.4))])

def shot11():  # Father Paneloux preaches that the plague is God's punishment
    church(0, 0)
    pa = paneloux(); place(pa, (3.8, 3.2), (0, -3)); pa.root.location.z = 1.1; idle(pa, 1, N)
    arm_fwd(pa.armL, [(4, 0), (10, 2.8)]); arm_fwd(pa.armR, [(4, 0), (10, 2.8)])
    nod_talk(pa, 10, N, speed=7)
    for row in range(4):
        for i, x in enumerate((-3.6, -2.0, 1.4, 3.0)):
            c = citizen(row * 10 + i) if False else volunteer(30 + row * 10 + i)
            hide(bpy.data.objects[c.name + "_armband"], [(1, True)])
            place(c, (x, -3.0 + row * 1.2 + 0.2), (3.8, 3.2)); seated(c); idle(c, 1, N)
    float_text("kara", "KARA BOŻA", (2.0, 2.0, 4.6), 0.5, (1, 0.3, 0.2), round(N * 0.4))
    glow = point((3.8, 2.0, 4.0), 0, (1, 0.25, 0.15), 1.0)
    glow.data.keyframe_insert("energy", frame=1); glow.data.energy = 0; glow.data.keyframe_insert("energy", frame=round(N * 0.35))
    glow.data.energy = 250; glow.data.keyframe_insert("energy", frame=round(N * 0.5))
    cam([(1, (-1.0, -5.0, 2.6), (2.6, 2.6, 3.0)), (N, (0.0, -4.0, 2.8), (3.2, 2.8, 3.2))])

def shot12():  # yet he witnessed the long death of little Philippe, son of judge Othon (shown gently)
    beds = ward(0, 0, lights=True)
    fill_beds(beds, 0, skip=(1,))
    fx, fy = beds[1]
    f = filip(); patient_in_bed(f, fx, fy); f.root.location.z = 0.72
    pa = paneloux(); pa.root.location = (-6.0, -2.0, 0)
    arr = PF(1) - 4
    move(pa, [(1, (-6.0, -2.0)), (arr, (fx - 1.0, fy - 0.2))], period=16)
    face(pa, arr + 2, (fx, fy), turn=4)
    kneel(pa, arr + 6)
    arm_fwd(pa.armL, [(arr + 6, 0), (arr + 12, 1.3)]); arm_fwd(pa.armR, [(arr + 6, 0), (arr + 12, 1.3)]); arm_in(pa, arr + 12, 0.35)   # praying
    r = rieux(); place(r, (fx + 1.0, fy - 0.2), (fx, fy)); idle(r, 1, N)
    o = othon(); place(o, (fx, fy - 1.9), (fx, fy)); idle(o, 1, N); kx(o.head, 1, 0.3)
    # D: his 'God's punishment' words crack and fall
    kb = float_text("kara2", "KARA BOŻA", (fx, fy - 0.6, 3.4), 0.45, (1, 0.3, 0.2), PF(3))
    locs(kb, [(PF(3) + 14, (fx, fy - 0.6, 3.4)), (PF(4) + 10, (fx + 0.3, fy - 0.8, 0.1))]); roty(kb, [(PF(3) + 14, 0), (PF(4) + 10, 1.2)])
    hands_to_face(pa, PF(4))
    lights = [o_ for o_ in bpy.data.objects if o_.type == "LIGHT" and o_.data.type == "POINT"]
    for L in lights:
        L.data.keyframe_insert("energy", frame=PF(3)); e = L.data.energy; L.data.energy = e * 0.35; L.data.keyframe_insert("energy", frame=N - 6)
    cuts([(0, (-4.0, -4.4, 2.2), (-3.0, 0.0, 1.6), (-3.6, -4.0, 2.2), (-2.2, 0.6, 1.6)),
          (1, (fx - 0.2, fy - 4.0, 2.4), (fx, fy, 1.0), (fx - 0.2, fy - 3.6, 2.4), (fx, fy, 1.0)),
          (2, (fx + 1.4, fy - 4.4, 2.0), (fx, fy - 1.9, 2.0), (fx + 1.2, fy - 4.0, 2.0), (fx, fy - 1.9, 2.0)),
          (3, (fx - 2.2, fy - 3.4, 2.2), (fx - 0.6, fy - 0.2, 1.8), (fx - 2.0, fy - 3.0, 2.2), (fx - 0.6, fy - 0.2, 1.6))])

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
