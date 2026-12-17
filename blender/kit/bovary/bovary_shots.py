"""'Pani Bovary' blocky animation - 19th-c. France built from the Lalka world.
  & "E:\\blender.exe" --background --python bovary_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python bovary_shots.py -- --shot 3                (whole shot)
DIRECTION RULES (see roma_shots.py): move()/move_horse() face the travel direction, place()/face() face the
person they look at, arm_fwd() raises arms towards the face direction.
"""
import os
_r = open(os.path.join(KIT, "romantycznosc", "roma_shots.py"), encoding="utf-8").read()
exec(_r[:_r.rindex("# ===================================================================== shots")])

# ===================================================================== extra helpers
def move_horse(h, keys, cart=None, period=12):
    """like move(): the horse turns to face where it goes; an optional cart follows behind it"""
    cur = h.root.rotation_euler.z
    for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
        if (p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2 > 1e-6:
            a = _near(ang_to(p0, p1), cur)
            kz(h.root, f0, cur); kz(h.root, min(f0 + 5, f1), a); kz(h.root, f1, a); cur = a
            if cart:
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
                cz = math.atan2(uy, ux)
                kz(cart, f0, cz); kz(cart, f1, cz)
                cart.location = (p0[0] - ux * 2.6, p0[1] - uy * 2.6, 0); cart.keyframe_insert("location", frame=f0)
                cart.location = (p1[0] - ux * 2.6, p1[1] - uy * 2.6, 0); cart.keyframe_insert("location", frame=f1)
        h.root.location = (p0[0], p0[1], 0); h.root.keyframe_insert("location", frame=f0)
        h.root.location = (p1[0], p1[1], 0); h.root.keyframe_insert("location", frame=f1)
    gallop(h, keys[0][0], keys[-1][0], period=period)

def wave(c, f0, f1, arm="L"):
    a = c.armL if arm == "L" else c.armR
    arm_fwd(a, [(f0, 0), (f0 + 6, 2.8)])
    f, s = f0 + 6, 1
    while f < f1:
        ky(a, f, 0.35 * s); f += 6; s = -s

def zzz(c, f0):
    t = text3d(c.name + "_zzz", "Z z z", (0.4, 0, 2.9), 0.4, mat_emit("zzzm", (0.8, 0.9, 1.0), 1.5), parent=c.root)
    t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=1); t.keyframe_insert("scale", frame=f0)
    t.scale = (1, 1, 1); t.keyframe_insert("scale", frame=f0 + 8)
    con = t.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_Z"; con.up_axis = "UP_Y"
    return t

def letter(name, parent=None, loc=(0, 0, 0)):
    return mesh_obj(name, [((-0.22, -0.02, -0.15), (0.22, 0.0, 0.15), 0), ((-0.05, -0.03, -0.05), (0.05, -0.02, 0.05), 1)],
                    [PAPER, mat_flat("seal", C(170, 20, 30))], parent, loc)

def bed(x, y, w=2.4):
    mesh_obj("bed", [((x - 1.2, y - 0.8, 0), (x + 1.2, y + 0.8, 0.55), 0), ((x + 1.1, y - 0.85, 0), (x + 1.3, y + 0.85, 1.4), 0),
                     ((x - 1.15, y - 0.75, 0.55), (x + 1.1, y + 0.75, 0.7), 1), ((x + 0.6, y - 0.6, 0.7), (x + 1.08, y + 0.6, 0.85), 1)],
             [WOOD, WHITE])

def in_bed(c, x, y):
    """lie on the bed, head at +X, face up towards the ceiling-camera side (-Y)"""
    c.root.location = (x - 1.0, y, 0.72); c.root.rotation_euler = (0, math.pi / 2, 0)
    mesh_obj(c.name + "_blanket", [((x - 1.15, y - 0.55, 0.7), (x + 0.2, y + 0.55, 1.05))], mat_flat("blanket", C(150, 130, 180)))

def doorway(x, y, h=2.4):
    mesh_obj("door", [((x - 0.6, y - 0.05, 0), (x + 0.6, y, h))], mat_flat("doorw", C(90, 60, 36)))

def book_glow(name, parent, loc=(0, -0.05, -0.65)):
    return mesh_obj(name, [((-0.25, -0.18, -0.06), (0.25, 0.18, 0.0), 0), ((-0.23, -0.16, 0.0), (0.23, 0.16, 0.03), 1)],
                    [mat_flat("romcover", C(200, 60, 110)), mat_flat("rompage", C(255, 230, 240), emit=1.5)], parent, loc)

def sign(name_text):
    if "shopsign" in bpy.data.objects:
        bpy.data.objects["shopsign"].data.body = name_text

def cathedral(x, y):
    b = [((x - 6, y, 0), (x + 6, y + 10, 12))]
    for tx in (x - 4.5, x + 4.5):
        for i, (r, z0, z1) in enumerate(((1.6, 12, 18), (1.2, 18, 22), (0.8, 22, 25), (0.4, 25, 28))):
            b.append(((tx - r, y - 0.5 - r * 0.2, z0), (tx + r, y + 2 + r * 0.2, z1)))
    mesh_obj("cathedral", [{"lo": a, "hi": c, "tile": 1} for a, c in b], STONE)
    mesh_obj("rose_win", [((x - 1.5, y - 0.05, 7), (x + 1.5, y, 10))], mat_flat("rosewin", C(140, 90, 200), 0.3, emit=1.5))
    mesh_obj("portal", [((x - 1.4, y - 0.05, 0), (x + 1.4, y, 4.5))], BLACK)

def couple(a, b, center, r0, speed, f0, f1, spin=0.12):
    f = f0
    while f <= f1 + 4:
        ang = (f - f0) * speed; sp = (f - f0) * spin
        cx, cy = center[0] + r0 * math.cos(ang), center[1] + r0 * math.sin(ang)
        for c, s in ((a, 1), (b, -1)):
            c.root.location = (cx + 0.35 * s * math.cos(sp), cy + 0.35 * s * math.sin(sp), 0)
            c.root.rotation_euler.z = sp + (math.pi / 2 if s > 0 else -math.pi / 2)
            c.root.keyframe_insert("location", frame=f); c.root.keyframe_insert("rotation_euler", frame=f)
        f += 3
    for c in (a, b):
        rotx(c.armL, [(f0, 1.4)]); rotx(c.armR, [(f0, 1.4)]); walk_cycle(c, f0, f1, period=12, swing=0.3, arms=False)

# ===================================================================== cast
def emma(pos=(0, 0, 0), name="Emma", young=False, sick=False, **k):
    c = make_char(name, "gown", pos, 0, hair=C(40, 28, 22), eye=C(60, 110, 80), long_hair=False, sleepy=sick, tag="Emma", tag_z=2.85, **k)
    bun(c, C(40, 28, 22)); long_skirt(c, C(80, 150, 140) if not young else C(236, 232, 220))
    for ob in (c.body,):
        pass
    if young:
        c.root.scale = (0.82, 0.82, 0.82)
    return c
OUTFITS["gown"] = dict(main=C(80, 150, 140), sleeve=C(80, 150, 140), pants=C(80, 150, 140), boots=C(240, 240, 240))
def karol(pos=(0, 0, 0), name="Karol", **k):
    return make_char(name, "greysuit", pos, 0, hair=C(130, 90, 50), eye=C(90, 90, 110), beard=None, tag="Karol", **k)
def leon(pos=(0, 0, 0), name="Leon", **k):
    return make_char(name, "suit", pos, 0, hair=C(60, 40, 26), eye=C(60, 110, 190), tag="Leon", **k)
def rodolf(pos=(0, 0, 0), name="Rodolf", hat=True, **k):
    c = make_char(name, "richsuit", pos, 0, hair=C(30, 24, 20), eye=C(70, 70, 70), beard=C(30, 24, 20), tag="Rodolf", tag_z=3.15, **k)
    if hat:
        top_hat(c)
    return c
def lheureux(pos=(0, 0, 0), **k):
    return make_char("Lheureux", "greysuit", pos, 0, hair=C(120, 110, 100), eye=C(60, 60, 60), bald=True, glasses=True, grin=True, tag="Lheureux", **k)
def komornik(pos=(0, 0, 0), **k):
    c = make_char("Komornik", "suit", pos, 0, hair=C(40, 40, 40), eye=C(60, 60, 60), tag="Komornik", tag_z=3.15, **k); top_hat(c); return c
def notariusz(pos=(0, 0, 0), **k):
    return make_char("Notariusz", "greysuit", pos, 0, hair=C(200, 200, 200), eye=C(60, 60, 60), glasses=True, beard=C(200, 200, 200), tag="Notariusz", **k)
def hipolit(pos=(0, 0, 0), **k):
    return make_char("Hipolit", "peasant", pos, 0, hair=C(140, 100, 60), eye=C(80, 80, 80), tag="Hipolit", **k)
def berta(pos=(0, 0, 0)):
    c = make_char("Berta", "dress", pos, 0, hair=C(200, 150, 80), eye=C(60, 110, 190), long_hair=True, tag="Berta", tag_z=2.4)
    c.root.scale = (0.6, 0.6, 0.6); return c
def nun(i, pos=(0, 0, 0)):
    c = make_char(f"Zakonnica{i}", "habit", pos, 0, hair=C(24, 24, 28), eye=C(70, 70, 70)); veil(c); long_skirt(c, C(24, 24, 28)); return c

def salon(ox=0, oy=0, lights=True):
    room(ox, oy, 12, 10, 4.5, WALLPAPER, PARQUET, lights=lights)

def town(ox=0, oy=0, mode="dusk", txt="APTEKA HOMAIS"):
    warsaw_street(mode, ox, oy, 60); sign(txt)

# ===================================================================== shots
def shot1():   # title: a French provincial town
    town()
    e = emma(); place(e, (1.0, 5.4), (1.0, -10)); e.root.location.z = 0.15; idle(e, 1, N)
    cam([(1, (-4, -3, 3.0), (2, 5, 2.4)), (N, (-2.5, -1.5, 2.4), (1.0, 5, 2.0))])

def shot2():   # grew up in a convent on romance novels
    room(0, 0, 10, 8, 4.5, STONE, STONE, back_window=True)
    e = emma(young=True); place(e, (0, 1.6), (0, -10)); seated(e); idle(e, 1, N)
    mesh_obj("bench", [((-0.8, 1.4, 0), (0.8, 2.0, 0.42))], WOOD)
    book_glow("romance", e.armR); arm_fwd(e.armR, [(1, 1.3)]); arm_fwd(e.armL, [(1, 1.3)]); arm_in(e, 1, 0.35)
    pop_heart("eheart", e.root, 10, z=2.6)
    for i, x in enumerate((-2.4, 2.4)):
        n = nun(i); place(n, (x, 3.2), (0, 1.6)); idle(n, 1, N)
    cam([(1, (0.5, -2.6, 1.8), (0, 1.6, 1.5)), (N, (0.3, -1.8, 1.7), (0, 1.6, 1.5))])

def shot3():   # dreams of great love, balls, life like in a book
    salon()
    e = emma(); place(e, (0, 3.6), (0, 10)); idle(e, 1, N)            # at the window, back to us
    pop_heart("dream", e.root, 6, z=3.0)
    ballroom_x = 60
    room(ballroom_x, 0, 16, 12, 5.5, WALLPAPER, PARQUET)
    for x in (ballroom_x - 4, ballroom_x, ballroom_x + 4):
        chandelier(x, 0.5, 4.3)
    e2 = emma(name="EmmaB"); r2 = rodolf(name="Ksiaze", hat=False)
    if r2.tag:
        hide(r2.tag, [(1, True)])
    couple(e2, r2, (ballroom_x, 1.0), 1.3, 0.03, 1, N)
    for i in range(2):
        a, b = townsperson(30 + i, (0, 0, 0)), townsperson(40 + i, (0, 0, 0))
        couple(a, b, (ballroom_x, 1.0), 1.3, 0.03, 1 + 40 * (i + 1), N + 40 * (i + 1))
        for c in (a, b):
            if c.tag:
                hide(c.tag, [(1, True)])
    cuts([(0, (0.8, -1.0, 2.2), (0, 4.5, 2.4), (0.6, -0.4, 2.2), (0, 4.5, 2.5)),
          (1, (ballroom_x, -5.0, 3.0), (ballroom_x, 1.0, 1.4), (ballroom_x + 1, -4.4, 3.4), (ballroom_x, 1.0, 1.4))])

def shot4():   # instead: a husband who falls asleep after dinner, a daughter, a house where nothing happens
    salon()
    mesh_obj("dtable", [((-1.2, 1.2, 0.8), (1.2, 2.4, 0.9)), ((-1.1, 1.3, 0), (-0.9, 2.3, 0.8)), ((0.9, 1.3, 0), (1.1, 2.3, 0.8))], WOOD)
    mesh_obj("plates", [((x - 0.2, 1.5, 0.9), (x + 0.2, 1.8, 0.95)) for x in (-0.6, 0.6)], WHITE)
    k = karol(); place(k, (0.6, 2.9), (0.6, -10)); seated(k); idle(k, 1, N)
    sleep = PF(0) + 20
    kx(k.head, sleep - 6, 0); kx(k.head, sleep, 0.5); zzz(k, sleep)
    b = berta(); place(b, (-2.4, 1.2), (0, -10)); idle(b, 1, N)
    e = emma(); place(e, (-0.6, 2.9), (0.6, 2.9)); seated(e); idle(e, 1, N)
    face(e, PF(2) + 2, (-0.6, -10), turn=6)
    kx(e.head, PF(2) + 8, 0); kx(e.head, PF(2) + 16, 0.3)              # bored sigh
    mesh_obj("clock", [((2.6, 4.6, 0), (3.4, 4.9, 2.6), 0), ((2.7, 4.58, 1.7), (3.3, 4.6, 2.3), 1)], [WOOD, PAPER])
    cuts([(0, (1.4, -0.6, 1.9), (0.6, 2.9, 1.5), (1.2, -0.2, 1.8), (0.6, 2.9, 1.5)),
          (1, (-2.2, -1.2, 1.4), (-2.4, 1.2, 1.1), (-2.2, -0.9, 1.4), (-2.4, 1.2, 1.1)),
          (2, (-0.6, -1.6, 2.0), (-0.6, 2.9, 1.6), (-0.6, -1.0, 1.9), (-0.6, 2.9, 1.6))])

def shot5():   # falls for young Leon, but nothing happens between them
    town()
    e = emma(); l = leon()
    place(e, (-0.7, 2.0), (0.7, 2.0)); place(l, (0.7, 2.0), (-0.7, 2.0))
    for c in (e, l):
        idle(c, 1, N)
    he = pop_heart("he", e.root, 10, z=2.9, f_out=PF(1) + 10); hl = pop_heart("hl", l.root, 16, z=2.9, f_out=PF(1) + 12)
    nod_talk(l, 6, PF(1))
    move(e, [(PF(1) + 4, (-0.7, 2.0)), (PF(1) + 20, (-1.5, 2.0))], walk=False); face(e, PF(1) + 22, (0.7, 2.0), turn=4)
    move(l, [(PF(1) + 6, (0.7, 2.0)), (PF(1) + 22, (1.5, 2.0))], walk=False); face(l, PF(1) + 24, (-0.7, 2.0), turn=4)
    kx(e.head, PF(1) + 20, 0); kx(e.head, PF(1) + 28, 0.3); kx(l.head, PF(1) + 20, 0); kx(l.head, PF(1) + 28, 0.3)
    cam([(1, (0, -2.6, 2.0), (0, 2.0, 1.9)), (N, (0, -2.0, 2.0), (0, 2.0, 1.9))])

def shot6():   # Leon leaves for Paris
    town()
    h = horse("Kon", (-3.0, 1.5, 0), 0)
    cart = carriage_cart("dyliżans", (0, 0, 0), gold=False)
    l = leon(); l.root.parent = cart; l.root.location = (-0.6, 0, 1.2); l.root.rotation_euler.z = math.pi / 2; seated(l)   # sits facing forward (+X of cart)
    if l.tag:
        l.tag.location.z = 2.9
    move_horse(h, [(1, (-3.0, 1.5)), (N, (12.0, 1.5))], cart=cart, period=12)
    e = emma(); place(e, (-3.5, 4.8), (2, -1)); e.root.location.z = 0.15; idle(e, 1, N)
    wave(e, 8, N)
    text3d("paryz", "PARYŻ >", (9, 4.6, 2.4), 0.45, mat_flat("ink", C(20, 20, 30)), rot=(math.pi / 2, 0, 0))
    mesh_obj("paryzsign", [((7.6, 4.7, 2.1), (10.4, 4.8, 2.7))], WOOD)
    cam([(1, (-4.5, -4.2, 3.4), (-0.5, 1.5, 1.4)), (N, (2.5, -4.2, 3.4), (7.5, 1.5, 1.4))], lens=20)

def shot7():   # then rich Rodolphe appears
    town()
    h = horse("KonR", (-12, -0.5, 0), 0)
    r = rodolf(); ride(r, h)
    move_horse(h, [(1, (-12, -0.5)), (int(N * 0.7), (-1.5, -0.5))], period=12)
    face(r, int(N * 0.7) + 2, (0.5, 4.0), turn=0) if False else None
    arm_fwd(r.armR, [(int(N * 0.7), 0), (int(N * 0.7) + 6, 2.6)])          # lifts his hat
    hat = bpy.data.objects["Rodolf_tophat"]
    locs(hat, [(int(N * 0.7), (0, 0, 0)), (int(N * 0.7) + 6, (0.3, -0.4, 0.4))])
    sparkles("rich", (-1.5, -0.5, 1.5), int(N * 0.6), col=C(255, 215, 90))
    e = emma(); place(e, (1.5, 3.0), (-1.5, -0.5)); idle(e, 1, N)
    cam([(1, (2.5, -7.0, 2.2), (-6, 0, 2.0)), (N, (2.5, -6.0, 2.2), (-1.0, 0, 2.2))])

def shot8():   # an affair with him; she feels like the heroine of a novel
    light_preset("dusk"); ground("grass", GRASS, 50, 0, 0, -0.02); ring_trees(0, 0, 8, 40, 80); flowers(60, (-8, 8, -4, 8)); tall_grass(200, (-10, 10, -6, 10))
    hE, hR = horse("KonE", (-10, 1.0, 0), 0), horse("KonR", (-10, 2.6, 0), 0)
    e = emma(); ride(e, hE); r = rodolf(); ride(r, hR)
    move_horse(hE, [(1, (-10, 1.0)), (N, (8, 1.0))], period=14); move_horse(hR, [(1, (-10, 2.6)), (N, (8, 2.6))], period=14)
    # B: the novel heroine - a giant glowing book behind her, hearts everywhere
    salon(60, 0)
    e2 = emma(name="EmmaB"); place(e2, (60, 1.5), (60, -10)); idle(e2, 1, N)
    rotz(e2.root, [(PF(1), 0), (PF(1) + 30, 2 * math.pi)])            # twirls
    big = mesh_obj("bigbook", [((58.2, 4.2, 0.5), (61.8, 4.6, 3.5), 0), ((58.35, 4.15, 0.65), (61.65, 4.2, 3.35), 1)],
                   [mat_flat("romcover", C(200, 60, 110)), mat_flat("bigpage", C(255, 235, 245), emit=1.2)])
    text3d("powiesc", "POWIEŚĆ", (60, 4.1, 2.9), 0.45, mat_flat("ink2", C(150, 30, 80)))
    for i, (x, z) in enumerate(((58.8, 2.6), (61.2, 2.9), (59.4, 3.4), (60.8, 3.6))):
        pop_heart(f"h8_{i}", None, PF(1) + 4 + i * 5, z=z) if False else None
        hh = heart_obj(f"h8_{i}", None, (x, 1.0, z)); hh.scale = (0, 0, 0); hh.keyframe_insert("scale", frame=1); hh.keyframe_insert("scale", frame=PF(1) + 4 + i * 5)
        hh.scale = (0.8,) * 3; hh.keyframe_insert("scale", frame=PF(1) + 10 + i * 5)
    cuts([(0, (2, -7, 2.4), (-2, 1.8, 1.8), (6, -7, 2.4), (4, 1.8, 1.8)),
          (1, (60, -2.6, 2.0), (60, 2.0, 2.0), (60, -2.0, 2.0), (60, 2.0, 2.0))])

def shot9():   # Charles tries to make a career: operates on a boy's foot
    room(0, 0, 10, 8, 4.0, WALLGREEN, PLANK)
    mesh_obj("optable", [((-1.2, 1.4, 0.85), (1.2, 2.2, 0.95)), ((-1.1, 1.5, 0), (-0.9, 2.1, 0.85)), ((0.9, 1.5, 0), (1.1, 2.1, 0.85))], WOOD)
    hp = hipolit(); place(hp, (0.0, 2.6), (0, -10)); seated(hp); hp.root.location.z = 0.35; idle(hp, 1, N)
    mesh_obj("machine", [((0.0, 0.9, 0.95), (0.6, 1.5, 1.3), 0), ((0.1, 0.8, 1.0), (0.5, 0.9, 1.25), 1)], [WOOD, STEEL])
    k = karol(); place(k, (1.6, 1.0), (0.3, 1.6)); idle(k, 1, N)
    arm_fwd(k.armR, [(1, 0.2), (10, 1.2)]); nod_talk(k, 10, N)
    for i in range(3):
        v = townsperson(50 + i, (0, 0, 0)); place(v, (-2.4 + i * 0.9, 3.4), (0, 2.0)); idle(v, 1, N)
        if v.tag:
            hide(v.tag, [(1, True)])
    cam([(1, (0.6, -2.6, 2.2), (0.4, 1.8, 1.4)), (N, (0.5, -2.0, 2.0), (0.4, 1.8, 1.3))])

def shot10():  # gangrene - the leg must be amputated (shown: green glow, then a wooden leg and crutch)
    room(0, 0, 10, 8, 4.0, WALLGREEN, PLANK)
    hp = hipolit(); place(hp, (0.0, 2.0), (0, -10)); idle(hp, 1, N)
    green = mesh_obj("gangrena", [((-0.14, -0.14, -0.76), (0.14, 0.14, -0.2))], mat_flat("gang", C(80, 200, 60), emit=2.5), hp.legR)
    cutf = int(N * 0.5)
    hide(green, [(1, False), (cutf, True)])
    hide(hp.legR, [(1, False), (cutf, True)])
    peg = mesh_obj("pegleg", [((0.05, -0.06, 0.0), (0.2, 0.06, 0.75))], WOOD, hp.root); hide(peg, [(1, True), (cutf, False)])
    crutch = mesh_obj("crutch", [((-0.04, -0.04, -1.35), (0.04, 0.04, 0.0), 0), ((-0.14, -0.04, 0.0), (0.14, 0.04, 0.08), 0)], WOOD, hp.armL, (0, 0, -0.6))
    hide(crutch, [(1, True), (cutf, False)])
    kx(hp.head, cutf, 0); kx(hp.head, cutf + 8, 0.35)
    k = karol(); place(k, (1.6, 1.0), (0, 2.0)); idle(k, 1, N)
    hands_to_face(k, int(N * 0.25))
    cam([(1, (0.4, -2.4, 1.6), (0, 2.0, 1.0)), (N, (0.4, -2.0, 1.6), (0, 2.0, 1.1))])

def shot11():  # from then on Emma despises her husband even more
    salon()
    e = emma(); k = karol()
    place(e, (-0.6, 2.0), (0.8, 2.0)); place(k, (0.8, 2.0), (-0.6, 2.0))
    for c in (e, k):
        idle(c, 1, N)
    face(e, 8, (-3, 2.0), turn=8)               # turns her back on him
    cross_arms(e, 14)
    arm_fwd(k.armR, [(10, 0), (18, 1.3)])        # reaches towards her
    exclaim(e, 16, "!", (1, 0.3, 0.3), z=3.0)
    cam([(1, (0.2, -2.4, 2.0), (0.1, 2.0, 1.8)), (N, (0.2, -1.8, 2.0), (0.1, 2.0, 1.8))])

def shot12():  # plans to run away with Rodolphe
    salon()
    bed(2.6, 3.4)
    e = emma(); place(e, (-0.4, 1.6), (0, -10)); idle(e, 1, N)
    case = mesh_obj("suitcase", [((-0.7, 0.6, 0.0), (0.3, 1.1, 0.6), 0), ((-0.72, 0.58, 0.25), (0.32, 1.12, 0.3), 1)],
                    [mat_flat("suitc", C(110, 70, 40)), GOLD])
    arm_fwd(e.armR, [(1, 0.2), (10, 0.9), (20, 0.4), (30, 0.9)])
    pop_heart("plan", e.root, 8, z=2.9)
    cam([(1, (0.6, -2.4, 2.1), (-0.3, 1.4, 1.4)), (N, (0.5, -1.8, 2.0), (-0.3, 1.4, 1.4))])

def shot13():  # on the day of the escape a letter: Rodolphe leaves her
    salon()
    e = emma(); place(e, (0, 1.6), (0, -10)); idle(e, 1, N)
    lt = letter("list", e.armR, (0, -0.12, -0.7)); lt.rotation_euler.x = -math.pi / 2
    arm_fwd(e.armR, [(1, 1.2)]); arm_fwd(e.armL, [(1, 1.2)]); arm_in(e, 1, 0.25)
    drop = PF(1) + 10
    arm_fwd(e.armR, [(drop, 1.2), (drop + 6, 0.1)]); arm_fwd(e.armL, [(drop, 1.2), (drop + 6, 0.1)])
    hide(lt, [(1, False), (drop + 2, True)])
    fl = letter("list_floor", None, (0.3, 1.2, 0.02)); fl.rotation_euler.x = math.pi / 2; hide(fl, [(1, True), (drop + 2, False)])
    for side, dx in (("L", -0.15), ("R", 0.15)):
        hh = heart_obj("eb" + side, e.root, (dx, 0, 2.9), HEART_G, side)
        hide(hh, [(1, True), (drop, False)])
        locs(hh, [(drop, (dx, 0, 2.9)), (drop + 20, (dx * 4, 0, 1.3))])
    # B: Rodolphe rides away (other street)
    town(0, 100)
    h = horse("KonR", (0, 98.5, 0), 0); r = rodolf(); ride(r, h)
    move_horse(h, [(PF(1) - 4, (0, 98.5)), (N, (14, 98.5))], period=12)
    cuts([(0, (0.3, -1.2, 2.0), (0, 1.6, 2.0), (0.3, -0.8, 2.0), (0, 1.6, 2.0)),
          (1, (-3, 96.2, 2.4), (2, 98.5, 2.0), (-3, 96.2, 2.4), (8, 98.5, 2.0))])

def shot14():  # Emma falls gravely ill
    salon(lights=False)
    point((1.0, 1.0, 2.2), 70, (1, 0.7, 0.45), 0.4)
    bed(0, 3.0)
    e = emma(sick=True); in_bed(e, 0, 3.0)
    if e.tag:
        e.tag.location.z = 1.4
    k = karol(); place(k, (1.2, 1.6), (0.6, 3.0)); seated(k); idle(k, 1, N)
    mesh_obj("candle", [((1.9, 2.0, 0), (2.1, 2.2, 0.9), 0), ((1.95, 2.05, 0.9), (2.05, 2.15, 1.15), 1)], [WOOD, CANDLE])
    cam([(1, (0.4, -1.4, 2.6), (0.2, 3.0, 0.9)), (N, (0.3, -0.8, 2.5), (0.2, 3.0, 0.9))])

def shot15():  # years later in Rouen she meets Leon again
    town(0, 0, txt="ROUEN")
    cathedral(0, 26)
    e = emma(); e.root.location = (-5, 0.5, 0); l = leon(); l.root.location = (5, 0.5, 0)
    meet = int(N * 0.6)
    move(e, [(1, (-5, 0.5)), (meet, (-0.6, 0.5))], period=14)
    move(l, [(1, (5, 0.5)), (meet, (0.6, 0.5))], period=14)
    pop_heart("m1", e.root, meet + 2, z=2.9); pop_heart("m2", l.root, meet + 4, z=2.9)
    arm_fwd(e.armR, [(meet, 0), (meet + 6, 1.2)]); arm_fwd(l.armR, [(meet, 0), (meet + 6, 1.2)])
    cam([(1, (0, -7.5, 2.0), (0, 2, 3.2)), (N, (0, -5.0, 2.0), (0, 2, 2.6))])

def shot16():  # buys dresses and gifts on credit from sly Lheureux; debts grow for years
    room(0, 0, 12, 10, 4.5, WALLGREEN, PLANK)
    bookshelf(-3.5, 4.4, 3); bookshelf(3.5, 4.4, 3)
    mesh_obj("counter", [((-2.2, 1.6, 0), (2.2, 2.3, 1.1))], WOOD)
    lh = lheureux(); place(lh, (0.6, 3.0), (0, -10)); idle(lh, 1, N)
    e = emma(); place(e, (-0.6, 0.6), (0.6, 3.0)); idle(e, 1, N)
    cols = [C(200, 60, 110), C(80, 150, 140), C(230, 190, 60), C(120, 80, 170)]
    for i in range(10):          # parcels pile up in front of her
        f = 6 + i * 8
        b = mesh_obj(f"parcel{i}", [((-0.25, -0.2, 0), (0.25, 0.2, 0.3), 0), ((-0.26, -0.03, 0), (0.26, 0.03, 0.31), 1)],
                     [mat_flat(f"pc{i % 4}", cols[i % 4]), RED], None, (-1.6 + (i % 4) * 0.5, -0.2, 0.31 * (i // 4)))
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=f)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=f + 4)
    # Lheureux rubs his hands
    arm_fwd(lh.armL, [(PF(1), 0), (PF(1) + 6, 1.1)]); arm_fwd(lh.armR, [(PF(1), 0), (PF(1) + 6, 1.1)])
    f, s = PF(1) + 6, 1
    while f < N:
        ky(lh.armL, f, -0.45 - 0.15 * s); ky(lh.armR, f, 0.45 - 0.15 * s); f += 4; s = -s
    # debts: a growing pile of bills on the counter
    for i in range(30):
        p = mesh_obj(f"bill{i}", [((-0.3, -0.2, 0), (0.3, 0.2, 0.04))], PAPER, None, (random.uniform(-1.6, 1.6), 1.95, 1.1 + 0.05 * i))
        f = PF(2) + i * 2
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=f)
        p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=f + 2)
    dl = text3d("dlugi", "DŁUGI", (0, 1.5, 3.3), 0.5, mat_emit("redt", (1, 0.2, 0.2), 1.8)); hide(dl, [(1, True), (PF(2) + 6, False)])
    cuts([(0, (-1.6, -2.6, 1.8), (-0.8, 0.6, 1.3), (-1.4, -2.2, 1.8), (-0.8, 0.6, 1.3)),
          (1, (1.0, 0.6, 2.2), (0.6, 3.0, 2.2), (0.9, 1.0, 2.2), (0.6, 3.0, 2.2)),
          (2, (0, -3.4, 2.6), (0, 2.0, 1.8), (0, -3.0, 2.8), (0, 2.0, 2.2))])

def shot17():  # the bailiff comes to seize everything
    salon()
    doorway(-4.2, 4.95)
    ko = komornik(); ko.root.location = (-4.2, 4.0, 0)
    arr = PF(1) - 6
    move(ko, [(1, (-4.2, 4.0)), (arr, (-1.6, 1.8))], period=14)
    face(ko, arr + 2, (1.0, 1.8), turn=4)
    paper = letter("nakaz", ko.armR, (0, -0.12, -0.7)); paper.rotation_euler.x = -math.pi / 2
    arm_fwd(ko.armR, [(arr, 0.2), (arr + 6, 1.4)])
    e = emma(); place(e, (1.0, 1.8), (-1.6, 1.8)); idle(e, 1, N); hands_to_face(e, arr + 6)
    furn = [mesh_obj("sofa", [((1.4, 3.4, 0), (3.6, 4.2, 0.55)), ((1.4, 4.0, 0.55), (3.6, 4.2, 1.3))], RED),
            mesh_obj("cabinet", [((-3.4, 4.2, 0), (-2.4, 4.8, 1.8))], WOOD)]
    for i, (x, y, z) in enumerate(((2.5, 3.3, 1.5), (-2.9, 4.1, 2.0))):
        t = text3d(f"zajete{i}", "ZAJĘTE", (x, y, z), 0.28, mat_emit("zaj", (1, 0.25, 0.25), 1.6))
        hide(t, [(1, True), (PF(1) + 8 + i * 6, False)])
    cuts([(0, (-0.8, -2.6, 2.0), (-2.4, 2.6, 1.7), (-0.6, -2.2, 2.0), (-1.8, 2.2, 1.7)),
          (1, (0.4, -3.4, 2.6), (0.4, 2.8, 1.4), (0.4, -3.0, 2.6), (0.4, 2.8, 1.4))])

def shot18():  # begs Leon, Rodolphe and the notary for money - three quick cuts
    salon(0, 0); salon(40, 0); room(80, 0, 12, 10, 4.5, WALLGREEN, PLANK)
    scenes = [(0, leon), (40, lambda: rodolf(hat=False)), (80, notariusz)]
    for i, (ox, fn) in enumerate(scenes):
        m = fn(); place(m, (ox + 0.6, 2.2), (ox - 0.6, 1.4)); idle(m, 1, N)
        e = emma(name=f"Emma{i}"); place(e, (ox - 0.6, 1.4), (ox + 0.6, 2.2)); kneel(e, 1)
        arm_fwd(e.armL, [(1, 1.4)]); arm_fwd(e.armR, [(1, 1.4)]); arm_in(e, 1, 0.3)
        f0 = int(N * i / 3)
        if i == 0:      # Leon shrugs
            arm_fwd(m.armL, [(f0 + 6, 0), (f0 + 12, 0.9)]); arm_fwd(m.armR, [(f0 + 6, 0), (f0 + 12, 0.9)])
        elif i == 1:    # Rodolphe turns away
            face(m, f0 + 6, (ox + 3, 6), turn=8)
        else:           # notary shakes his head
            f, s = f0 + 4, 1
            while f < N:
                kz(m.head, f, 0.35 * s); f += 6; s = -s
    cuts([(0.0, (-0.8, -1.6, 1.9), (0.2, 2.0, 1.5), (-0.7, -1.3, 1.9), (0.2, 2.0, 1.5)),
          (0.34, (39.2, -1.6, 1.9), (40.2, 2.0, 1.5), (39.3, -1.3, 1.9), (40.2, 2.0, 1.5)),
          (0.67, (79.2, -1.6, 1.9), (80.2, 2.0, 1.5), (79.3, -1.3, 1.9), (80.2, 2.0, 1.5))])

def shot19():  # nobody helps her
    town(mode="dusk")
    e = emma(); place(e, (0, 0.5), (0, -10)); idle(e, 1, N); kx(e.head, 1, 0.3)
    for i in range(6):
        p = townsperson(60 + i, (0, 0, 0)); x, y = random.choice([-4, -2.5, 2.5, 4]), random.uniform(2, 5)
        p.root.location = (x, y, 0); place(p, (x, y), (x * 2, y + 6))      # backs turned to her
        idle(p, 1, N)
        if p.tag:
            hide(p.tag, [(1, True)])
    cam([(1, (0, -3.4, 2.4), (0, 0.5, 1.5)), (N, (0, -6.0, 4.0), (0, 1.0, 1.2))])

def shot20():  # in despair she takes arsenic (shown: she reaches for a dark bottle in the pharmacy; no more)
    room(0, 0, 10, 8, 4.0, WALLGREEN, PLANK, lights=False)
    point((0, 0, 3.0), 160, (0.6, 0.8, 0.7), 1.5)
    mesh_obj("pshelf", [((-2.5, 3.6, 0), (2.5, 4.0, 2.8))], WOOD)
    jars = [((-2.2 + 0.45 * i, 3.4, 1.4), (-1.95 + 0.45 * i, 3.6, 1.8), i % 3) for i in range(11)]
    mesh_obj("jars", jars, [mat_flat("j1", C(200, 220, 230)), mat_flat("j2", C(160, 120, 80)), mat_flat("j3", C(120, 160, 120))])
    bottle = mesh_obj("bottle", [((0.6, 3.35, 1.4), (0.85, 3.6, 1.9))], mat_flat("darkbottle", C(30, 60, 40), emit=0.6))
    e = emma(); place(e, (0.2, 2.2), (0.72, 3.5)); idle(e, 1, N)
    arm_fwd(e.armR, [(int(N * 0.3), 0), (int(N * 0.6), 1.5)])
    cam([(1, (-1.6, 0.0, 1.9), (0.4, 3.0, 1.7)), (N, (-1.2, 0.6, 1.9), (0.5, 3.2, 1.7))])

def shot21():  # she dies; Charles never understands what happened
    salon(lights=False)
    bed(0, 3.0)
    e = emma(sick=True); in_bed(e, 0, 3.0)
    if e.tag:
        e.tag.location.z = 1.4
    lp = point((1.9, 2.1, 1.4), 90, (1, 0.7, 0.45), 0.3)
    mesh_obj("candle", [((1.9, 2.0, 0), (2.1, 2.2, 0.9), 0), ((1.95, 2.05, 0.9), (2.05, 2.15, 1.15), 1)], [WOOD, CANDLE])
    lp.data.keyframe_insert("energy", frame=1); lp.data.energy = 0; lp.data.keyframe_insert("energy", frame=int(N * 0.45))
    point((0, 0, 3), 80, (0.5, 0.6, 0.9), 2)
    k = karol(); place(k, (0.4, 1.6), (0.2, 3.0)); kneel(k, 1); idle(k, 1, N)
    exclaim(k, int(N * 0.5), "?", (1, 0.85, 0.3), z=2.9)
    cam([(1, (0.4, -1.4, 2.4), (0.2, 2.8, 1.0)), (N, (0.3, -0.8, 2.3), (0.2, 2.8, 1.0))])

def shot22():  # after her death he finds the letters from her lovers
    salon()
    desk(0, 1.6, papers=None)
    k = karol(); place(k, (0, 2.8), (0, -10)); seated(k); idle(k, 1, N)
    box = mesh_obj("lbox", [((-0.5, 1.2, 0.95), (0.3, 1.7, 1.15))], mat_flat("lboxc", C(120, 70, 40)))
    for i in range(6):
        lt = letter(f"l{i}", None, (-0.3 + 0.12 * i, 1.4, 1.2 + 0.03 * i)); lt.rotation_euler.x = math.pi / 2
        hh = heart_obj(f"lh{i}", None, (-0.3 + 0.12 * i, 1.4, 1.5 + 0.03 * i), HEART); hh.scale = (0.25,) * 3
        hide(hh, [(1, True), (int(N * 0.35) + i * 3, False)])
    arm_fwd(k.armR, [(1, 0.2), (10, 1.1)]); arm_fwd(k.armL, [(1, 0.2), (10, 1.1)])
    exclaim(k, int(N * 0.5), "!", (1, 0.3, 0.3), z=2.8)
    cam([(1, (0.3, -1.4, 2.2), (0, 2.0, 1.4)), (N, (0.3, -1.0, 2.1), (0, 2.0, 1.4))])

def shot23():  # soon he dies of grief himself (alone in the garden arbour at dusk; the light fades)
    light_preset("dusk"); ground("grass", GRASS, 60); ring_trees(0, 0, 8, 30, 50); flowers(40, (-6, 6, -2, 6))
    mesh_obj("arbor", [((-1.5, 2.6, 0), (-1.3, 2.8, 2.6)), ((1.3, 2.6, 0), (1.5, 2.8, 2.6)), ((-1.6, 2.5, 2.6), (1.6, 3.0, 2.8)),
                       ((-1.0, 2.2, 0.45), (1.0, 2.8, 0.55)), ((-1.0, 2.7, 0.55), (1.0, 2.8, 1.2))], WOOD)
    k = karol(); place(k, (0, 2.4), (0, -10)); seated(k); k.root.location.z = 0.05; idle(k, 1, N)
    kx(k.head, 1, 0.2); kx(k.head, int(N * 0.6), 0.5)
    leaves = [mesh_obj(f"leaf{i}", [((-0.06, -0.06, -0.01), (0.06, 0.06, 0.01))], mat_flat("leafo", C(190, 120, 40)), None,
                       (random.uniform(-3, 3), random.uniform(0, 4), 4.0)) for i in range(20)]
    for i, l in enumerate(leaves):
        l.keyframe_insert("location", frame=1 + i * 4); l.location.z = 0.02; l.keyframe_insert("location", frame=1 + i * 4 + 60)
    sun_o = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    sun_o.data.keyframe_insert("energy", frame=1); sun_o.data.energy = 0.3; sun_o.data.keyframe_insert("energy", frame=N)
    cam([(1, (0.4, -1.8, 1.8), (0, 2.4, 1.4)), (N, (0.4, -7.0, 3.6), (0, 2.4, 1.2))])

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
