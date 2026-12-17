"""'Romantyczność' blocky animation - Polish village at night (Wesele sets + cast), Antygona helpers.
  & "E:\\blender.exe" --background --python roma_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python roma_shots.py -- --shot 3                (whole shot)

DIRECTION RULES
 * moving: move() turns the body to face the direction of travel
 * standing: place()/face() turn the body towards who they look at
 * GESTURES: arm_fwd(arm, [(frame, angle)]) - a positive angle raises the arm TOWARDS THE FACE DIRECTION
   (in this rig rotation_euler.x > 0 swings the hand BEHIND the body, so never key arms with raw rotx for gestures)
"""
import os
_a = open(os.path.join(KIT, "antygona", "antygona_shots.py"), encoding="utf-8").read()
exec(_a[:_a.rindex("# ===================================================================== shots")])
_w = open(os.path.join(KIT, "wesele", "wesele_shots.py"), encoding="utf-8").read()
exec(_w[_w.index("# ===================================================================== reusable sets"):_w.index("# ===================================================================== shots")])

# ===================================================================== gesture helpers (hands follow the face)
def arm_fwd(arm, pairs):
    """raise an arm forward (towards where the character faces); angle 0 = hanging, 1.57 = straight ahead, 3.0 = up"""
    for f, a in pairs:
        kx(arm, f, -a)

def arm_in(c, f, amount=0.35):
    """bring both hands slightly towards the middle (for hands-to-face / hands together)"""
    ky(c.armL, f, -amount); ky(c.armR, f, amount)

def hands_to_face(c, f, dur=8):
    arm_fwd(c.armL, [(f, 0), (f + dur, 2.3)]); arm_fwd(c.armR, [(f, 0), (f + dur, 2.3)])
    ky(c.armL, f, 0); ky(c.armR, f, 0); arm_in(c, f + dur, 0.95)

def kneel(c, f=1):
    """both knees on the ground: thighs stay, shins go back (legs swing behind), body lowered"""
    kx(c.legL, f, 1.5); kx(c.legR, f, 1.5); klz(c.root, f, -0.5)

def hand_on_heart(c, f, dur=8):
    """the arm on the character's left side (object armR, local +X) goes to the chest"""
    arm_fwd(c.armR, [(f, 0), (f + dur, 1.0)]); ky(c.armR, f, 0); ky(c.armR, f + dur, 0.75)

def cross_arms(c, f):
    arm_fwd(c.armL, [(f, 1.0)]); arm_fwd(c.armR, [(f, 1.0)]); arm_in(c, f, 0.75)

def point_at(c, f, target, arm="R", dur=6):
    face(c, f, target, turn=4)
    a = c.armR if arm == "R" else c.armL
    arm_fwd(a, [(f + 4, 0), (f + 4 + dur, 1.55)])

def tears(c, f0, f1, z=1.72):
    """little blue drops falling from both eyes (in front of the face)"""
    m = mat_flat("tear", C(120, 190, 255), emit=2.5)
    for k in range(10):
        for sx in (-0.12, 0.12):
            d = mesh_obj(f"{c.name}_tear{k}{sx}", [((-0.03, -0.03, -0.04), (0.03, 0.03, 0.04))], m, c.head, (sx, -0.27, 0.22))
            fs = f0 + k * 7 + (3 if sx > 0 else 0)
            if fs > f1:
                break
            d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=fs)
            d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=fs + 1)
            d.keyframe_insert("location", frame=fs)
            d.location.z = -0.4; d.keyframe_insert("location", frame=fs + 12)
            d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=fs + 13)

def sparkles(name, center, f0, n=24, col=C(200, 225, 255)):
    m = mat_flat(name + "_m", col, emit=4)
    for i in range(n):
        p = mesh_obj(f"{name}{i}", [((-0.05, -0.05, -0.05), (0.05, 0.05, 0.05))], m, None,
                     (center[0] + random.uniform(-0.4, 0.4), center[1] + random.uniform(-0.3, 0.3), center[2] + random.uniform(0.2, 2.0)))
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=f0 + i // 2)
        p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=f0 + i // 2 + 3)
        p.keyframe_insert("location", frame=f0 + i // 2 + 3)
        p.location.z += 2.2; p.keyframe_insert("location", frame=f0 + i // 2 + 40)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f0 + i // 2 + 40)

def moon():
    mesh_obj("moon", [((-1.6, -0.2, -1.6), (1.6, 0.2, 1.6))], mat_flat("moonm", C(240, 240, 220), emit=3), None, (-14, 60, 22))

# ===================================================================== cast
def karusia(pos=(0, 0, 0), **k):
    return make_char("Karusia", "dress", pos, 0, hair=C(200, 150, 80), eye=C(70, 120, 200), long_hair=True, hat="wreath", tag="Karusia", **k)
def jasienko(pos=(0, 0, 0), alpha=0.5):
    c = make_char("Jasienko", "peasant", pos, 0, hair=C(220, 180, 90), eye=C(60, 110, 190), tag="Jasieńko")
    mixes = ghost_all(c, (0.7, 0.85, 1.0), alpha)
    return c, mixes
def medrzec(pos=(0, 0, 0), **k):
    c = make_char("Medrzec", "suit", pos, 0, hair=C(236, 236, 236), eye=C(70, 70, 70), glasses=True, bald=True, beard=C(236, 236, 236),
                  tag="Mędrzec", **k)
    return c
def magnifier(c):
    return mesh_obj("szkielko", [((-0.03, -0.03, -0.25), (0.03, 0.03, 0.0), 0),
                                 ((-0.2, -0.03, 0.0), (0.2, 0.03, 0.05), 1), ((-0.2, -0.03, 0.35), (0.2, 0.03, 0.4), 1),
                                 ((-0.2, -0.03, 0.0), (-0.15, 0.03, 0.4), 1), ((0.15, -0.03, 0.0), (0.2, 0.03, 0.4), 1),
                                 ((-0.15, -0.01, 0.05), (0.15, 0.01, 0.35), 2)],
                    [WOOD, GOLD, mat_emit("glass", (0.75, 0.9, 1.0), 1.2, alpha=0.45)], c.armL, (0, -0.06, -0.6))
def mickiewicz(pos=(0, 0, 0), **k):
    c = make_char("Mickiewicz", "suit", pos, 0, hair=C(40, 30, 24), eye=C(70, 90, 120), long_hair=True, tag="Mickiewicz", **k)
    cape(c, C(30, 30, 40))
    mesh_obj("Mickiewicz_collar", [((-0.27, -0.27, -0.06), (0.27, 0.27, 0.06))], WHITE, c.head)
    return c
def villagers(n, center, radius, start=0, sad=False):
    out = []
    for i in range(n):
        a = math.pi * (0.15 + 0.7 * i / max(1, n - 1))           # half circle behind the girl
        x, y = center[0] + radius * math.cos(a), center[1] + radius * math.sin(a)
        p = peasant(start + i, (x, y, 0), 0, woman=(i % 2 == 0))
        place(p, (x, y), center); idle(p, 1, N)
        if p.tag:
            hide(p.tag, [(1, True)])
        out.append(p)
    return out

def village():
    set_exterior("night")
    moon()
    point((0, 1, 4), 50, (0.6, 0.7, 1.0), 3)

# ===================================================================== shots
def shot1():   # title: village at night
    village()
    k = karusia(); place(k, (0.0, 3.4), (-6, 30)); idle(k, 1, N)
    cam([(1, (3.0, -12, 5.0), (0, 6, 3.0)), (N, (2.0, -7, 2.4), (0, 4, 2.0))])

def shot2():   # the ghost of her dead lover flies to Karusia
    village()
    k = karusia(); place(k, (-0.8, 3.0), (1.2, 3.6)); idle(k, 1, N)
    j, mx = jasienko()
    j.root.location = (4.0, 6.0, 4.5)
    locs(j.root, [(1, (4.0, 6.0, 4.5)), (int(N * 0.7), (1.0, 3.5, 0.2)), (N, (0.9, 3.4, 0.2))])
    j.root.rotation_euler.z = ang_to((4.0, 6.0), (-0.8, 3.0))
    arm_fwd(j.armL, [(1, 0.4), (int(N * 0.7), 1.3)]); arm_fwd(j.armR, [(1, 0.4), (int(N * 0.7), 1.3)])
    arm_fwd(k.armL, [(int(N * 0.45), 0), (int(N * 0.65), 1.3)]); arm_fwd(k.armR, [(int(N * 0.45), 0), (int(N * 0.65), 1.3)])
    fade(mx, [(1, 0.0), (10, 0.5)])
    point((1, 3.5, 2.5), 60, (0.6, 0.8, 1.0), 1.0)
    cam([(1, (-2.6, -2.8, 2.0), (0.6, 3.6, 2.2)), (N, (-2.2, -2.0, 1.9), (0.4, 3.4, 1.8))])

def shot3():   # the ghost vanishes, Karusia starts to cry
    village()
    k = karusia(); place(k, (-0.8, 3.0), (1.2, 3.6)); idle(k, 1, N)
    j, mx = jasienko((0.9, 3.4, 0.2)); place(j, (0.9, 3.4), (-0.8, 3.0))
    gone = PF(0) + 18
    fade(mx, [(1, 0.5), (gone, 0.0)]); sparkles("ghostgone", (0.9, 3.4, 0.2), PF(0) + 4)
    hide(j.tag, [(1, False), (gone, True)])
    arm_fwd(k.armL, [(1, 1.3), (gone, 1.3)]); arm_fwd(k.armR, [(1, 1.3), (gone, 1.3)])
    cry = PF(1)
    face(k, cry - 6, (-0.6, -2.0), turn=6)            # turns away from where the ghost was, towards us
    kneel(k, cry); hands_to_face(k, cry); tears(k, cry + 6, N)
    kx(k.head, cry, 0); kx(k.head, cry + 8, 0.25)
    point((0, 2, 2.5), 50, (0.6, 0.8, 1.0), 1.0)
    cuts([(0, (-0.2, -2.6, 2.0), (0.0, 3.4, 1.9), (-0.2, -2.3, 2.0), (0.0, 3.4, 1.9)),
          (1, (-0.6, 0.4, 1.4), (-0.8, 3.0, 1.2), (-0.6, 0.8, 1.4), (-0.8, 3.0, 1.2))])

def shot4():   # the whole community feels it - except the old sage
    village()
    k = karusia(); place(k, (0, 3.0), (0, -10)); kneel(k, 1); hands_to_face(k, 1, dur=1); tears(k, 1, N)
    vs = villagers(8, (0, 3.0), 2.6)
    for i, v in enumerate(vs):
        hand_on_heart(v, 6 + i * 3)
        nod_talk(v, 20 + i * 2, N, speed=11)
    m = medrzec(); place(m, (4.6, 0.6), (0, 3.0)); idle(m, 1, N); cross_arms(m, 1)
    exclaim(m, 12, "?", (1.0, 0.85, 0.3), z=3.0)
    w1, w2 = vs[2], vs[4]
    hands_to_face(w1, PF(1)); hands_to_face(w2, PF(1) + 4)
    cuts([(0, (1.8, -4.4, 2.8), (1.2, 2.4, 1.4), (1.6, -3.8, 2.8), (1.2, 2.4, 1.4)),
          (1, (0.0, 0.4, 1.8), (0, 4.6, 1.9), (0.0, 0.8, 1.8), (0, 4.6, 1.9))])

def shot5():   # the sage: 'glass and eye' (science of the Enlightenment) - he sees no ghost
    village()
    m = medrzec(); place(m, (0.4, 1.0), (0, -10)); idle(m, 1, N)
    magnifier(m)
    arm_fwd(m.armL, [(1, 0.2), (10, 1.75)]); ky(m.armL, 10, -0.25)      # glass up in front of his eye
    nod_talk(m, PF(0), PF(1))
    nauka = text3d("nauka", "NAUKA", (0.4, 2.2, 3.3), 0.55, mat_emit("naukat", (1, 0.85, 0.4), 1.5))
    hide(nauka, [(1, True), (PF(1), False), (PF(2), True)])
    books = mesh_obj("books", [((-0.9 + 0.3 * i, 1.6, 0), (-0.7 + 0.3 * i, 2.0, 0.5 + 0.1 * (i % 3)), i % 3) for i in range(6)],
                     [mat_flat("bk1", C(140, 30, 30)), mat_flat("bk2", C(30, 70, 120)), mat_flat("bk3", C(150, 120, 50))])
    # C: he scans around with the glass - the ghost stands right behind him, unnoticed
    sc = PF(2)
    face(m, sc + 4, (-3, 4), turn=8); face(m, sc + 26, (3, 4), turn=10); face(m, sc + 50, (0, -10), turn=8)
    f, s = sc + 56, 1
    while f < N:
        kz(m.head, f, 0.35 * s); f += 6; s = -s
    j, mx = jasienko((1.2, 3.6, 0.2), alpha=0.0); place(j, (1.2, 3.6), (0.4, 1.0))
    fade(mx, [(1, 0.0), (sc, 0.0), (sc + 10, 0.4)])
    hide(j.tag, [(1, True), (sc + 8, False)])
    cuts([(0, (0.9, -1.6, 2.1), (0.4, 1.0, 2.0), (0.8, -1.2, 2.1), (0.4, 1.0, 2.0)),
          (1, (0.4, -2.6, 1.8), (0.4, 1.8, 2.4), (0.4, -2.2, 1.8), (0.4, 1.8, 2.5)),
          (2, (2.2, -3.4, 2.2), (0.8, 2.2, 1.6), (2.0, -3.0, 2.2), (0.8, 2.2, 1.6))])

def shot6():   # Mickiewicz: the Enlightenment way of seeing is outdated
    village()
    m = medrzec(); place(m, (1.4, 1.6), (-1.4, 1.2)); idle(m, 1, N)
    g = magnifier(m); arm_fwd(m.armL, [(1, 1.75)]); ky(m.armL, 1, -0.25)
    mk = mickiewicz(); mk.root.location = (-5.0, -0.5, 0)
    arrive = int(PF(0) + (PF(1) - PF(0)) * 0.55)
    move(mk, [(1, (-5.0, -0.5)), (arrive, (-1.4, 1.2))], period=16)
    point_at(mk, arrive + 2, (1.4, 1.6))
    nod_talk(mk, arrive + 4, N, speed=9)
    drop = PF(1) + 10                       # the glass drops and breaks
    arm_fwd(m.armL, [(drop, 1.75), (drop + 6, 0.2)])
    hide(g, [(1, False), (drop + 6, True)])
    shards = mesh_obj("shards", [((x - 0.06, 1.0 + 0.1 * (i % 3), 0.0), (x + 0.06, 1.12 + 0.1 * (i % 3), 0.03)) for i, x in enumerate(np.arange(0.9, 2.0, 0.15))],
                      mat_emit("glass2", (0.75, 0.9, 1.0), 1.2, alpha=0.6))
    hide(shards, [(1, True), (drop + 8, False)])
    kx(m.head, drop + 6, 0); kx(m.head, drop + 14, 0.35)
    cuts([(0, (0.0, -5.0, 2.2), (-1.5, 1.0, 1.6), (0.0, -4.4, 2.2), (-0.4, 1.3, 1.7)),
          (1, (3.2, -1.4, 1.9), (0.0, 1.4, 1.8), (2.8, -1.0, 1.9), (0.0, 1.4, 1.7))])

def shot7():   # 'Miej serce i patrzaj w serce' - feel, don't only calculate
    village()
    mk = mickiewicz(); place(mk, (0, 2.0), (0, -10)); idle(mk, 1, N)
    hand_on_heart(mk, PF(1) - 6)
    pop_heart("mkheart", mk.root, PF(1) + 2, z=3.2)
    k = karusia(); place(k, (-2.2, 3.6), (0, 2.0)); idle(k, 1, N)
    vs = villagers(8, (0, 2.0), 3.2, start=20)
    for i, v in enumerate(vs + [k]):
        f = PF(2) + 4 + i * 4
        hand_on_heart(v, f)
        pop_heart(f"vheart{i}", v.root, f + 6, z=2.9)
    j, mx = jasienko((2.4, 4.4, 0.2), alpha=0.0); place(j, (2.4, 4.4), (-2.2, 3.6))
    fade(mx, [(1, 0.0), (PF(2) + 20, 0.0), (PF(2) + 40, 0.45)])
    hide(j.tag, [(1, True), (PF(2) + 30, False)])
    cuts([(0, (0.3, -1.8, 2.2), (0, 2.0, 2.2), (0.2, -1.4, 2.2), (0, 2.0, 2.3)),
          (2, (0, -6.0, 3.0), (0, 3.0, 1.8), (0, -9.0, 6.5), (0, 3.0, 1.6))])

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
