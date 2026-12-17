"""'Dżuma' (full story) - same Oran world and cast as dzuma_shots.py.
  & "E:\\blender.exe" --background --python dzuma2_shots.py -- --shot 3 --frame 40     (one frame, half res)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction, seated() puts the thighs forward.
"""
import os
_d = open(os.path.join(KIT, "dzuma", "dzuma_shots.py"), encoding="utf-8").read()
exec(_d[:_d.rindex("# ===================================================================== shots")])

SEA = mat_tex("sea", 16, 16, None, 0.12, lambda x, y: C(40, 90, 160) if random.random() > 0.2 else C(70, 130, 200))

# ===================================================================== new cast & sets
def castel(pos=(0, 0, 0), **k):
    c = make_char("Castel", "doctor", pos, 0, hair=C(236, 236, 230), eye=C(80, 80, 80), glasses=True, beard=C(236, 236, 230), tag="Castel", **k)
    mesh_obj("Castel_coat", [((-0.29, -0.16, 0.25), (0.29, 0.16, 0.8))], WHITE, c.root); return c
def grand(pos=(0, 0, 0), **k):
    c = make_char("Grand", "suit_grey", pos, 0, hair=C(120, 110, 100), eye=C(70, 70, 70), bald=True, tag="Grand", **k)
    mustache(c, C(120, 110, 100)); armband(c); return c
def prefekt(pos=(0, 0, 0), **k):
    c = make_char("Prefekt", "suit_dark", pos, 0, hair=C(60, 50, 40), eye=C(60, 60, 60), tag="Władze", tag_z=2.95, **k)
    fedora(c, C(30, 30, 34)); mustache(c, C(60, 50, 40)); return c
def ukochana(pos=(0, 0, 0), **k):
    c = make_char("Ukochana", "dress", pos, 0, hair=C(150, 90, 40), eye=C(60, 110, 80), long_hair=True, tag="Ukochana", **k)
    return c
def townsfolk(i, pos=(0, 0, 0)):
    if random.random() < 0.4:
        return make_char(f"Mieszk{i}", "dress", pos, 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(150, 100, 50)]), long_hair=True)
    c = make_char(f"Mieszk{i}", random.choice(["suit_grey", "suit_tan", "suit_dark"]), pos, 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20)]))
    if random.random() < 0.5:
        fedora(c, random.choice([C(70, 60, 50), C(40, 36, 34), C(110, 90, 60)]))
    return c
def crowd(n, area, look_at, start=0, tags=False):
    out = []
    for i in range(n):
        c = townsfolk(start + i, (random.uniform(area[0], area[1]), random.uniform(area[2], area[3]), 0))
        place(c, (c.root.location.x, c.root.location.y), look_at); idle(c, 1, N)
        out.append(c)
    return out

def steamship(x, y, rot=0.0):
    root = link(bpy.data.objects.new("steamer", None)); root.location = (x, y, 0); root.rotation_euler.z = rot
    mesh_obj("steamer_b", [((-1.6, -6, -0.4), (1.6, 6, 1.6), 0), ((-1.2, -2, 1.6), (1.2, 3, 3.2), 1), ((-0.4, -0.6, 3.2), (0.4, 0.2, 5.4), 2),
                           ((-0.45, -0.65, 5.0), (0.45, 0.25, 5.4), 3)],
             [mat_flat("hullb", C(40, 40, 46)), WHITE, mat_flat("funnel", C(200, 60, 40)), BLACK], root)
def harbour(ox=0, oy=0, mode="dusk"):
    light_preset(mode)
    ground("quay", SLAB, 40, ox, oy - 20, -0.01)
    mesh_obj("sea_h", [{"lo": (ox - 80, oy + 2, -0.6), "hi": (ox + 80, oy + 120, -0.2), "tile": 2}], SEA)
    mesh_obj("quayedge", [{"lo": (ox - 40, oy, -0.6), "hi": (ox + 40, oy + 2, 0.0), "tile": 1}], STONE)
    steamship(ox - 6, oy + 9, math.pi / 2); steamship(ox + 10, oy + 14, math.pi / 2)
    mesh_obj("crates", [((ox + x - 0.5, oy - 3 + (x % 2), 0), (ox + x + 0.5, oy - 2 + (x % 2), 1.0)) for x in (-8, -7, 4, 5, 6)], WOOD)
    mesh_obj("crane", [((ox + 12, oy - 1, 0), (ox + 12.6, oy - 0.4, 8)), ((ox + 12, oy - 1, 7.6), (ox + 12.6, oy + 6, 8.1))], mat_flat("cranec", C(180, 120, 40)))
    for i in range(6):
        palm(ox - 16 + i * 6, oy - 6, random.randint(4, 6))
def stairs_entry(x, y):
    mesh_obj("steps", [((x - 1.2, y + 0.4 * i, 0.2 * i), (x + 1.2, y + 0.4 * i + 0.4, 0.2 * i + 0.2)) for i in range(5)], STONE)
def sea_night(ox=0, oy=0):
    light_preset("night")
    sky((0.02, 0.03, 0.08), (0.08, 0.1, 0.22), None, 1.0)
    mesh_obj("moon", [((-1.4, -0.2, -1.4), (1.4, 0.2, 1.4))], mat_flat("moonm", C(240, 240, 220), emit=3), None, (ox - 10, oy + 70, 14))
    mesh_obj("seaN", [{"lo": (ox - 100, oy - 4, -0.6), "hi": (ox + 100, oy + 150, -0.05), "tile": 2}], mat_tex("seaN", 16, 16, None, 0.15, lambda x, y: C(20, 40, 80) if random.random() > 0.2 else C(60, 90, 140), emit=0.2))
    mesh_obj("rocks", [{"lo": (ox + x - 1.0, oy - 6 + random.uniform(-1, 0), -0.6), "hi": (ox + x + 1.0, oy - 4.5, 0.6), "tile": 1} for x in range(-12, 13, 2)], STONE)
    point((ox, oy + 2, 4), 60, (0.6, 0.7, 1.0), 3)
def fireworks(center, f0, n=5):
    cols = [C(255, 80, 80), C(255, 220, 80), C(120, 200, 255), C(180, 255, 120), C(255, 140, 255)]
    for k in range(n):
        cx, cz = center[0] + random.uniform(-8, 8), center[2] + random.uniform(-2, 3)
        fk = f0 + k * 12
        m = mat_flat(f"fw{k}", cols[k % len(cols)], emit=8)
        for j in range(12):
            a = j / 12 * 2 * math.pi
            p = mesh_obj(f"fw{k}_{j}", [((-0.12, -0.12, -0.12), (0.12, 0.12, 0.12))], m, None, (cx, center[1], cz))
            p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fk)
            p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=fk + 1); p.keyframe_insert("location", frame=fk)
            p.location = (cx + 2.2 * math.cos(a), center[1], cz + 2.2 * math.sin(a)); p.keyframe_insert("location", frame=fk + 14)
            p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=fk + 18)
def halo(c, f0):
    h = mesh_obj(c.name + "_halo", [((-0.3, -0.3, 0.0), (0.3, -0.24, 0.04)), ((-0.3, 0.24, 0.0), (0.3, 0.3, 0.04)), ((-0.3, -0.3, 0.0), (-0.24, 0.3, 0.04)), ((0.24, -0.3, 0.0), (0.3, 0.3, 0.04))],
                 mat_flat("halom", C(255, 220, 100), emit=5), c.head, (0, 0, 0.75))
    h.scale = (0, 0, 0); h.keyframe_insert("scale", frame=1); h.keyframe_insert("scale", frame=f0); h.scale = (1, 1, 1); h.keyframe_insert("scale", frame=f0 + 8)
    return h
def rats_run(n, x_range, y_range, f0, f1, start=0, alive=True):
    for i in range(n):
        y = random.uniform(*y_range); x0 = random.uniform(*x_range); d = random.choice([-1, 1])
        rat(f"rat{start + i}", [(f0 + random.randint(0, 10), (x0, y)), (f1, (x0 + d * random.uniform(5, 10), y + random.uniform(-1, 1)))])
def dead_rat(name, x, y, z=0.0):
    r = link(bpy.data.objects.new(name, None)); r.location = (x, y, z + 0.14); r.rotation_euler = (0, math.pi, random.uniform(0, 6))
    mesh_obj(name + "_b", [((-0.1, -0.2, 0.0), (0.1, 0.15, 0.14)), ((-0.06, -0.3, 0.02), (0.06, -0.2, 0.12)), ((-0.015, 0.15, 0.03), (0.015, 0.45, 0.05))], mat_flat("ratd", C(90, 84, 80)), r)
    return r

# ===================================================================== shots
def shot1():   # title
    harbour()
    cam([(1, (-14, -14, 4.0), (0, 8, 3.0)), (N, (-10, -12, 3.0), (2, 8, 2.6))])

def shot2():   # the 1940s, Oran, a dull port town in Algeria
    harbour()
    crowd(6, (-10, 8, -8, -4), (0, 10))
    float_text("year", "ORAN, LATA 40.", (-2, 1.0, 6.4), 0.6, (1, 0.85, 0.3), PF(0))
    cam([(1, (8, -16, 3.0), (-2, 6, 3.0)), (N, (4, -18, 9.0), (-2, 6, 2.0))])

def shot3():   # Rieux finds a dead rat on the stairs
    oran_street()
    stairs_entry(3.0, 4.0)
    dead_rat("ded", 3.0, 4.5, 0.4)
    r = rieux(); r.root.location = (0, 1.5, 0)
    stop = round(N * 0.45)
    move(r, [(1, (-1.5, 1.6)), (stop, (2.4, 3.2))], period=14)
    face(r, stop + 2, (3.0, 4.5), turn=4); kx(r.head, stop + 4, 0); kx(r.head, stop + 10, 0.45)
    exclaim(r, stop + 8, "!", (1, 0.85, 0.3), z=3.0)
    cam([(1, (0.6, -2.4, 1.8), (1.6, 3.2, 1.4)), (N, (1.4, -1.0, 1.6), (2.8, 4.2, 0.8))])

def shot4():   # the next day there are ten, then thousands
    oran_street()
    for i in range(10):
        dead_rat(f"d{i}", random.uniform(-3, 3), random.uniform(-2, 2))
    rats_run(40, (-12, 12), (-4, 4), PF(0) + round((PF(0) + N) * 0.35), N)
    float_text("tys", "TYSIĄCE", (0, 3.0, 4.0), 0.6, (1, 0.3, 0.3), round(N * 0.55))
    cam([(1, (0, -4.6, 2.6), (0, 0, 0.6)), (N, (0, -5.6, 7.5), (0, 0.5, 0.4))])

def shot5():   # people start to die; old Dr Castel says the word everyone fears
    beds = ward(0, 0); fill_beds(beds, 0)
    nr = nurse(0); place(nr, (-3.0, 1.0), (-4.5, 3.0)); idle(nr, 1, N)
    room(60, 0, 10, 8, 4.0, WHITEWASH, PLANK)
    ca = castel(); place(ca, (60.0, 1.6), (60, -10)); idle(ca, 1, N)
    r = rieux(); place(r, (61.6, 1.2), (60, 1.6)); idle(r, 1, N)
    float_text("dzuma", "DŻUMA", (60, 0.8, 3.3), 0.7, (1, 0.25, 0.2), PF(1) + round((N - PF(1)) * 0.6))
    nod_talk(ca, PF(1), N)
    cuts([(0, (0, -4.2, 2.6), (0, 2.6, 1.0), (0, -3.6, 2.6), (0, 2.6, 1.0)),
          (1, (60.6, -2.0, 2.1), (60.4, 1.4, 2.2), (60.5, -1.6, 2.1), (60.4, 1.4, 2.3))])

def shot6():   # the authorities pretend for a long time that nothing is happening
    room(0, 0, 12, 10, 4.5, WALLPAPER, PARQUET)
    desk(0, 1.4, papers="RAPORT")
    p = prefekt(); place(p, (0, 2.6), (0, -10)); seated(p); idle(p, 1, N)
    for i, x in enumerate((-2.2, 2.2)):
        o = prefekt(); o.root.name = f"Urz{i}"
        if o.tag:
            o.tag.data.body = "Urzędnik"
        place(o, (x, 1.6), (0, 2.6)); idle(o, 1, N)
        arm_fwd(o.armL, [(PF(1), 0), (PF(1) + 6, 2.3)]); arm_in(o, PF(1) + 6, 0.5)          # hands over the eyes
    rotz(p.head, [(1, 0), (PF(1), -0.8)])                                                   # looks away
    exclaim(p, PF(1) + 6, "?", (1, 0.85, 0.3), z=2.8)
    cam([(1, (0, -2.6, 2.2), (0, 2.0, 1.6)), (N, (0, -2.2, 2.2), (0, 2.0, 1.6))])

def shot7():   # the gates close; nobody in or out; the city becomes a prison
    city_gate(0, 0, mode="dusk")
    gate = bpy.data.objects.get("gate")
    if gate:
        gate.location.z = 4.2; gate.keyframe_insert("location", frame=1); gate.location.z = 0; gate.keyframe_insert("location", frame=PF(0) + 24)
    for i, x in enumerate((-1.6, 1.6)):
        s = policeman(); s.root.name = f"Straz{i}"
        if s.tag:
            s.tag.data.body = "Straż"
        place(s, (x, -2.4), (x, -10)); idle(s, 1, N)
    crowd(8, (-6, 6, -9, -5), (0, 0), start=10)
    float_text("wiezienie", "WIĘZIENIE", (0, -0.4, 7.6), 0.8, (1, 0.3, 0.3), PF(2))
    bars = mesh_obj("bars", [((x - 0.08, -9.5, 0), (x + 0.08, -9.4, 9)) for x in np.arange(-4, 4.1, 0.8)], IRON)
    hide(bars, [(1, True), (PF(2), False)])
    cuts([(0, (0, -10.5, 2.4), (0, 0, 3.0), (0, -9.8, 2.4), (0, 0, 3.0)),
          (2, (0, -12.0, 3.0), (0, 0, 4.0), (0, -12.0, 4.0), (0, 0, 4.4))])

def shot8():   # Rambert, a journalist from Paris, stuck by chance; looks for smugglers to get out
    oran_street()
    ra = rambert(); place(ra, (0, 1.4), (0, -10)); idle(ra, 1, N)
    mesh_obj("notebook", [((-0.15, -0.02, -0.2), (0.15, 0.0, 0.2))], PAPER, ra.armR, (0, -0.15, -0.7)).rotation_euler.x = -1.0
    arm_fwd(ra.armR, [(1, 1.0)])
    thought(ra, PF(1), "heart", z=3.4, f1=PF(3) - 2)
    # B: back alley at night - he meets a smuggler
    oran_street(80, 0, mode="night")
    ra2 = rambert(); ra2.root.name = "RambertB"; ra2.root.location = (75, -1.0, 0)
    arr = PF(3) + round((PF(4) - PF(3)) * 0.7)
    move(ra2, [(PF(3) - 4, (75, -1.0)), (arr, (79.2, 0.2))], period=14)
    sm = make_char("Przemytnik", "suit_dark", (0, 0, 0), 0, hair=C(30, 24, 20), tag="Przemytnik"); fedora(sm, C(30, 30, 30))
    place(sm, (80.6, 0.6), (79.2, 0.2)); idle(sm, 1, N)
    face(ra2, arr + 2, (80.6, 0.6), turn=4)
    gold_bag("bribe", ra2.armR, (0, -0.1, -0.85)).rotation_euler.x = math.pi
    arm_fwd(ra2.armR, [(arr + 4, 0), (arr + 10, 1.3)])
    point_at(sm, PF(4) + 4, (90, 8))                                       # points the way out over the walls
    point((79.6, -1, 3), 60, (1, 0.75, 0.45), 1.5)
    cuts([(0, (0.4, -1.8, 2.1), (0, 1.4, 2.1), (0.3, -1.4, 2.1), (0, 1.4, 2.2)),
          (3, (77, -4.0, 2.2), (78.5, 0.2, 1.7), (77.6, -3.6, 2.2), (79.8, 0.4, 1.7))])

def shot9():   # Paneloux's sermon: the plague is God's punishment, you deserved it
    church(0, 0)
    pa = paneloux(); place(pa, (3.8, 3.2), (0, -3)); pa.root.location.z = 1.1; idle(pa, 1, N)
    arm_fwd(pa.armL, [(4, 0), (10, 2.8)]); arm_fwd(pa.armR, [(4, 0), (10, 2.8)]); nod_talk(pa, 10, N, speed=7)
    for row in range(4):
        for i, x in enumerate((-3.6, -2.0, 1.4, 3.0)):
            c = townsfolk(40 + row * 10 + i); place(c, (x, -3.0 + row * 1.2 + 0.2), (3.8, 3.2)); seated(c); idle(c, 1, N)
            kx(c.head, PF(2), 0); kx(c.head, PF(2) + 8, 0.35)
    float_text("kara", "KARA OD BOGA", (2.0, 2.0, 4.6), 0.45, (1, 0.3, 0.2), PF(1))
    glow = point((3.8, 2.0, 4.0), 0, (1, 0.25, 0.15), 1.0)
    glow.data.keyframe_insert("energy", frame=PF(1) - 4); glow.data.energy = 250; glow.data.keyframe_insert("energy", frame=PF(1) + 8)
    cam([(1, (-1.0, -5.0, 2.6), (2.6, 2.6, 3.0)), (N, (0.0, -4.0, 2.8), (3.2, 2.8, 3.2))])

def shot10():  # Tarrou, a mysterious newcomer, won't wait; with Rieux he sets up volunteer teams
    oran_street()
    t = tarrou(); t.root.location = (-6, 1.0, 0)
    move(t, [(1, (-6, 1.0)), (PF(1) - 4, (-0.6, 1.0))], period=12)
    hide(bpy.data.objects["Tarrou_armband"], [(1, True), (PF(1), False)])
    r = rieux(); place(r, (1.0, 1.2), (-0.6, 1.0)); idle(r, 1, N)
    face(t, PF(1) - 2, (1.0, 1.2), turn=4)
    arm_fwd(t.armL, [(PF(1), 0), (PF(1) + 6, 1.4)]); arm_fwd(r.armR, [(PF(1), 0), (PF(1) + 6, 1.4)])
    for i in range(5):
        v = volunteer(i); x0 = -7 + i * 0.6; v.root.location = (x0, -3.5, 0)
        tx = -2.0 + i * 1.0
        move(v, [(PF(1) + i * 3, (x0, -3.5)), (PF(1) + 30 + i * 3, (tx, -1.6))], period=12)
        face(v, PF(1) + 32 + i * 3, (0.2, 1.1), turn=4)
    cuts([(0, (-2.0, -4.0, 2.0), (-3.0, 1.0, 1.8), (-0.8, -4.0, 2.0), (-0.6, 1.0, 1.8)),
          (1, (0.2, -6.0, 2.6), (0.0, 0.0, 1.5), (0.2, -5.4, 2.6), (0.0, 0.0, 1.5))])

def shot11():  # Grand, a modest clerk who has been rewriting the first sentence of his book for years
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK)
    desk(0, 1.4, papers=None)
    g = grand(); place(g, (0, 2.6), (0, -10)); seated(g); idle(g, 1, N)
    mesh_obj("papers", [((-0.5 + 0.2 * i, 1.1 + 0.05 * (i % 2), 0.96 + 0.01 * i), (-0.2 + 0.2 * i, 1.5 + 0.05 * (i % 2), 0.97 + 0.01 * i)) for i in range(5)], PAPER)
    float_text("zdanie", "W piękny poranek majowy...", (0, 0.9, 2.6), 0.18, (1, 1, 1), PF(2))
    f, s = PF(2), 1
    while f < N:
        arm_fwd(g.armR, [(f, 1.0 + 0.1 * s)]); f += 5; s = -s
    for k in range(3):
        crumpled = mesh_obj(f"crump{k}", [((-0.1, -0.1, -0.1), (0.1, 0.1, 0.1))], PAPER, None, (random.uniform(-0.8, 0.8), 0.4, 0.1))
        crumpled.scale = (0, 0, 0); crumpled.keyframe_insert("scale", frame=1); crumpled.keyframe_insert("scale", frame=PF(2) + 10 + k * 10)
        crumpled.scale = (1, 1, 1); crumpled.keyframe_insert("scale", frame=PF(2) + 12 + k * 10)
    cam([(1, (0.4, -1.4, 2.0), (0, 2.0, 1.7)), (N, (0.3, -1.0, 2.0), (0, 2.0, 1.6))])

def shot12():  # Cottard used to fear the police; now everyone is as afraid as he is, and he profits from smuggling
    oran_street()
    c = cottard(); place(c, (0, 1.6), (0, -10)); idle(c, 1, N)
    hands_to_face(c, 4)
    for ob in (c.armL, c.armR):
        pass
    arm_fwd(c.armL, [(PF(1) - 4, 2.3), (PF(1) + 2, 1.1)]); arm_fwd(c.armR, [(PF(1) - 4, 2.3), (PF(1) + 2, 1.1)])
    others = crowd(6, (-5, 5, -2, 4), (0, 1.6), start=60)
    for o in others:
        o.root.location.x += 0
        hands_to_face(o, PF(1) + random.randint(0, 8))
    coins_pile(0.9, 0.6, 0.0, 30, 0.5)
    hide(bpy.data.objects["coins"], [(1, True), (PF(2), False)])
    laugh(c, PF(2) + 4, N)
    cuts([(0, (0.3, -1.2, 2.0), (0, 1.6, 2.1), (0.2, -0.8, 2.0), (0, 1.6, 2.1)),
          (1, (0, -6.0, 2.6), (0, 1.0, 1.5), (0, -5.4, 2.6), (0, 1.0, 1.5)),
          (2, (0.8, -1.4, 1.6), (0.4, 1.0, 1.2), (0.7, -1.1, 1.6), (0.4, 1.0, 1.2))])

def shot13():  # Rambert finally gets his chance to escape - but stays; he'd be ashamed to be happy alone
    city_gate(0, 0)
    ra = rambert(); ra.root.location = (-3.5, -7.0, 0)
    mesh_obj("suitcase", [((-0.1, -0.35, -1.0), (0.1, 0.35, -0.6))], mat_flat("suitc", C(110, 70, 40)), ra.armR)
    k = round(PF(0) + (PF(1) - PF(0)) * 0.55)
    move(ra, [(1, (-3.5, -7.0)), (k, (-0.4, -3.4))], period=14)
    face(ra, k + 4, (-0.4, -12), turn=8)
    hands_to_face(ra, PF(1) + 4)
    cam([(1, (-2.5, -11.0, 2.4), (-1.2, -3.6, 2.0)), (N, (-1.0, -8.0, 2.2), (-0.4, -3.4, 1.9))])

def shot14():  # August: the peak of the epidemic; people stop despairing; death becomes routine
    oran_street()
    float_text("sierpien", "SIERPIEŃ", (0, 3.0, 5.0), 0.7, (1, 0.6, 0.2), PF(0))
    ppl = crowd(8, (-5, 5, -3, 3), (0, -10), start=80)
    for p in ppl:
        kx(p.head, PF(1), 0); kx(p.head, PF(1) + 8, 0.3)
    for k in range(2):
        a, b = volunteer(90 + k * 2), volunteer(91 + k * 2)
        y = -1.0 - k * 2.2; a.root.location = (-8 + k * 2, y, 0); b.root.location = (-10.8 + k * 2, y, 0)
        move(a, [(PF(2) - 6, (-8 + k * 2, y)), (N, (4 + k * 2, y))], period=16); move(b, [(PF(2) - 6, (-10.8 + k * 2, y)), (N, (1.2 + k * 2, y))], period=16)
        stretcher(f"nosze{k}", a, b).location = (0, 1.4, 0.85)
    cuts([(0, (0, -8.0, 3.0), (0, 2, 3.6), (0, -7.4, 3.0), (0, 2, 3.4)),
          (1, (0.6, -4.6, 2.0), (0.0, 0.0, 1.8), (0.5, -4.2, 2.0), (0.0, 0.0, 1.8)),
          (2, (-2, -7.4, 2.4), (-2, -1.6, 1.4), (1, -7.4, 2.4), (1, -1.6, 1.4))])

def shot15():  # Castel makes a serum and tests it on the judge's little son; it only prolongs his suffering
    beds = ward(0, 0); fill_beds(beds, 0, skip=(1,))
    fx, fy = beds[1]
    f = filip(); patient_in_bed(f, fx, fy); f.root.location.z = 0.72
    ca = castel(); place(ca, (fx - 1.0, fy - 0.4), (fx, fy)); idle(ca, 1, N)
    syr = mesh_obj("syringe", [((-0.03, -0.25, -0.03), (0.03, 0.05, 0.03), 0), ((-0.02, -0.4, -0.02), (0.02, -0.25, 0.02), 1)],
                   [mat_flat("serum", C(140, 220, 255), emit=2), STEEL], ca.armR, (0, -0.05, -0.65))
    arm_fwd(ca.armR, [(6, 0.3), (14, 1.2)])
    o = othon(); place(o, (fx, fy - 1.9), (fx, fy)); idle(o, 1, N); kx(o.head, 1, 0.3)
    hands_to_face(o, PF(1) + 4)
    cuts([(0, (fx - 2.2, fy - 3.2, 2.0), (fx - 0.4, fy - 0.2, 1.4), (fx - 2.0, fy - 2.8, 2.0), (fx - 0.4, fy - 0.2, 1.4)),
          (1, (fx + 1.4, fy - 4.2, 2.0), (fx, fy - 1.0, 1.6), (fx + 1.2, fy - 3.8, 2.0), (fx, fy - 1.0, 1.6))])

def shot16():  # the boy dies in front of the doctor and the priest; soon Paneloux dies too (shown gently)
    beds = ward(0, 0); fill_beds(beds, 0, skip=(1,))
    fx, fy = beds[1]
    f = filip(); patient_in_bed(f, fx, fy); f.root.location.z = 0.72
    r = rieux(); place(r, (fx + 1.0, fy - 0.3), (fx, fy)); idle(r, 1, N)
    pa = paneloux(); place(pa, (fx - 1.0, fy - 0.3), (fx, fy)); kneel(pa, 1)
    arm_fwd(pa.armL, [(1, 1.3)]); arm_fwd(pa.armR, [(1, 1.3)]); arm_in(pa, 1, 0.35)
    kx(r.head, round(PF(0) + (PF(1) - PF(0)) * 0.6), 0); kx(r.head, round(PF(0) + (PF(1) - PF(0)) * 0.6) + 8, 0.45)
    # B: an empty church, one candle going out
    church(80, 0)
    cl = point((80, 5.4, 1.5), 120, (1, 0.7, 0.4), 0.2)
    mesh_obj("candle1", [((79.95, 5.35, 1.1), (80.05, 5.45, 1.45))], CANDLE)
    cl.data.keyframe_insert("energy", frame=PF(1)); cl.data.energy = 0; cl.data.keyframe_insert("energy", frame=N - 6)
    gh = paneloux(); gh.root.name = "PanelouxG"; place(gh, (80, 4.0), (80, -10)); mx = ghost_all(gh, (0.85, 0.9, 1.0), 0.5)
    fade(mx, [(PF(1), 0.5), (N - 4, 0.0)])
    cuts([(0, (fx, fy - 3.8, 2.4), (fx, fy, 1.1), (fx, fy - 3.4, 2.4), (fx, fy, 1.1)),
          (1, (80, -3.0, 2.4), (80, 4.0, 2.0), (80, -2.4, 2.4), (80, 4.0, 2.0))])

def shot17():  # at night Tarrou tells Rieux his story: his father, a prosecutor, demanded the death penalty
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK, back_window=True, lights=False)
    point((0, 1.0, 2.4), 80, (1, 0.7, 0.45), 0.5)
    t = tarrou(); r = rieux()
    place(t, (-0.8, 1.6), (0.8, 1.6)); place(r, (0.8, 1.6), (-0.8, 1.6))
    for c in (t, r):
        seated(c); idle(c, 1, N)
    nod_talk(t, 4, PF(1))
    courtroom(80, 0)
    boy = tarrou(name="TarrouM", young=True); place(boy, (77.0, -2.35), (80.0, 1.4)); seated(boy)
    pr = prokurator(); place(pr, (80.0, 1.4), (83.2, 1.1)); idle(pr, 1, N)
    os_ = oskarzony(); place(os_, (83.2, 1.1), (80.0, 1.4)); idle(os_, 1, N); kx(os_.head, 1, 0.35)
    point_at(pr, PF(1) + 4, (83.2, 1.1))
    cuts([(0, (0.0, -2.0, 1.8), (0.0, 1.6, 1.5), (0.0, -1.6, 1.8), (0.0, 1.6, 1.5)),
          (1, (78.4, -2.2, 2.0), (80.4, 1.4, 1.8), (78.6, -1.8, 2.0), (80.4, 1.4, 1.8))])

def shot18():  # since then Tarrou fights every kind of killing; he wants to be a saint without God
    oran_street()
    t = tarrou(); place(t, (0, 1.6), (0, -10)); idle(t, 1, N)
    hand_on_heart(t, 6)
    float_text("niezabijaj", "NIE ZABIJAJ", (0, 0.8, 3.4), 0.4, (1, 1, 1), 8, PF(1) - 2)
    halo(t, PF(1) + 6)
    pop_heart("thrt", t.root, PF(1) + 10, z=3.4) if False else None
    cam([(1, (0.3, -1.6, 2.1), (0, 1.6, 2.2)), (N, (0.2, -1.2, 2.1), (0, 1.6, 2.3))])

def shot19():  # then they both go swimming in the sea - the only moment of peace in the whole story
    sea_night(0, 0)
    t = tarrou(); r = rieux()
    for c, x0 in ((t, -0.8), (r, 0.8)):
        c.root.location = (x0, 2.0, -1.3)
        move(c, [(1, (x0, 2.0)), (N, (x0, 9.0))], walk=False)          # swim away from shore, facing the open sea
        f, s = 1, 1
        while f < N:
            arm_fwd(c.armL, [(f, 2.8 if s > 0 else 0.3)]); arm_fwd(c.armR, [(f, 0.3 if s > 0 else 2.8)]); f += 10; s = -s
    cuts([(0, (0, -3.0, 1.6), (0, 4.0, 0.2), (0, -2.0, 1.6), (0, 7.0, 0.2)),
          (1, (6, -2, 3.0), (0, 8, 0.0), (6, -2, 4.0), (0, 10, 0.0))])

def shot20():  # live rats again; the plague retreats
    oran_street()
    rats_run(6, (-8, 8), (-3, 3), 1, N, start=200)
    float_text("cofa", "ZARAZA SIĘ COFA", (0, 2.0, 4.0), 0.4, (0.6, 1, 0.6), PF(1))
    sunL = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    sunL.data.keyframe_insert("energy", frame=PF(1)); e = sunL.data.energy; sunL.data.energy = e * 1.8; sunL.data.keyframe_insert("energy", frame=N)
    cam([(1, (0, -4.6, 1.4), (0, 0, 0.4)), (N, (0, -5.6, 4.0), (0, 2, 2.4))])

def shot21():  # just before the end Tarrou dies, and a telegram: Rieux's wife died in the sanatorium
    beds = ward(0, 0, lights=True); fill_beds(beds, 0, skip=(2,))
    tx, ty = beds[2]
    t = tarrou(); patient_in_bed(t, tx, ty); t.root.location.z = 0.72
    r = rieux(); place(r, (tx - 1.0, ty - 0.4), (tx, ty)); kneel(r, 1); idle(r, 1, N)
    for L in [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "POINT"]:
        L.data.keyframe_insert("energy", frame=round(PF(0) + (PF(1) - PF(0)) * 0.4)); e = L.data.energy; L.data.energy = e * 0.3; L.data.keyframe_insert("energy", frame=PF(1) - 4)
    room(80, 0, 10, 8, 4.0, WHITEWASH, PLANK, back_window=True, lights=False)
    point((80.8, 0.0, 2.6), 70, (1, 0.75, 0.45), 0.4)
    r2 = rieux(name="RieuxT"); place(r2, (80, 1.2), (80, -10)); idle(r2, 1, N); telegram(r2); arm_fwd(r2.armR, [(1, 1.1)])
    kx(r2.head, PF(1), 0.1); kx(r2.head, PF(1) + 20, 0.45)
    float_text("telegram", "TELEGRAM", (80, 0.6, 3.0), 0.35, (1, 1, 1), PF(1) + 4)
    cuts([(0, (tx - 0.4, ty - 4.0, 2.4), (tx, ty, 1.1), (tx - 0.4, ty - 3.6, 2.4), (tx, ty, 1.1)),
          (1, (80.3, -1.8, 2.0), (79.8, 1.6, 1.9), (80.2, -1.2, 1.9), (79.8, 1.6, 1.9))])

def shot22():  # the gates open and the city celebrates; Rambert gets his love back
    city_gate(0, 0, mode="night")
    gate = bpy.data.objects.get("gate")
    if gate:
        gate.location.z = 0; gate.keyframe_insert("location", frame=1); gate.location.z = 4.2; gate.keyframe_insert("location", frame=24)
    ppl = crowd(14, (-7, 7, -10, -4), (0, 0), start=100)
    for p in ppl:
        f0 = random.randint(10, 30)
        arm_fwd(p.armL, [(f0, 0), (f0 + 6, 2.8)]); arm_fwd(p.armR, [(f0, 0), (f0 + 6, 2.8)])
        f = f0 + 6
        while f < N:
            klz(p.root, f, 0.0); klz(p.root, f + 5, 0.25); f += 10                     # jumping for joy
    fireworks((0, 6, 12), 10, 6)
    # B: Rambert and his beloved run to each other
    ra = rambert(); uk = ukochana()
    ra.root.location = (76, -6, 0); uk.root.location = (84, -6, 0)
    city_gate(80, 0, mode="night")
    meet = PF(1) + round((N - PF(1)) * 0.5)
    move(ra, [(PF(1) - 4, (76, -6)), (meet, (79.4, -6))], period=10); move(uk, [(PF(1) - 4, (84, -6)), (meet, (80.6, -6))], period=10)
    for c in (ra, uk):
        arm_fwd(c.armL, [(meet - 4, 0), (meet + 2, 1.5)]); arm_fwd(c.armR, [(meet - 4, 0), (meet + 2, 1.5)])
    pop_heart("rah", ra.root, meet + 2, z=3.4); pop_heart("ukh", uk.root, meet + 4, z=3.0)
    fireworks((80, 6, 12), PF(1), 4)
    cuts([(0, (0, -16, 3.0), (0, 0, 5.0), (0, -15, 3.0), (0, 0, 6.0)),
          (1, (80, -11.0, 2.2), (80, -6, 1.8), (80, -10.4, 2.2), (80, -6, 1.8))])

def shot23():  # Cottard shoots from his window and is arrested (muzzle flashes only, then the arrest)
    oran_street(mode="night")
    c = cottard(); place(c, (2.5, 6.3), (2.5, -10)); c.root.location.z = 3.0; idle(c, 1, N)
    karabela(c, in_hand=False) if False else None
    gun = pistol("gun", c.armR) if "pistol" in globals() else None
    arm_fwd(c.armR, [(1, 0), (6, 1.5)])
    for k in range(3):
        fl = mesh_obj(f"flash{k}", [((-0.12, -0.12, -0.12), (0.12, 0.12, 0.12))], mat_flat("muz", C(255, 220, 120), emit=12), None, (2.5, 5.5, 4.4))
        fk = 8 + k * 10
        hide(fl, [(1, True), (fk, False), (fk + 2, True)])
    arrest = PF(1) + round((N - PF(1)) * 0.3)
    pols = []
    for i, x0 in enumerate((-5, -6)):
        p = policeman(); p.root.name = f"Pol{i}"; p.root.location = (x0, -1.0 - i * 0.8, 0)
        move(p, [(PF(1) - 4, (x0, -1.0 - i * 0.8)), (arrest, (1.6 + i * 1.2, 4.6))], period=10)
        face(p, arrest + 2, (2.5, 6.3), turn=4)
        pols.append(p)
    c2 = cottard(); c2.root.name = "CottardB"; place(c2, (2.2, 5.2), (0, -10)); idle(c2, 1, N)
    hide(c2.root, [(1, True), (arrest + 6, False)]); hide(c.root, [(1, False), (arrest + 6, True)])
    arm_fwd(c2.armL, [(arrest + 6, 1.0)]); arm_fwd(c2.armR, [(arrest + 6, 1.0)]); arm_in(c2, arrest + 6, 0.6)      # hands together (cuffed)
    for p in pols:
        arm_fwd(p.armR, [(arrest + 6, 0), (arrest + 12, 1.2)])
    point((2.5, 3.0, 4.0), 80, (1, 0.75, 0.45), 1.0)
    cuts([(0, (2.0, -1.6, 3.4), (2.5, 6.3, 4.4), (2.2, -1.2, 3.4), (2.5, 6.3, 4.4)),
          (1, (-1.0, -3.8, 2.4), (1.6, 4.4, 1.8), (-0.6, -3.4, 2.4), (2.0, 4.8, 1.8))])

def shot24():  # who told this story? Doctor Rieux
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK)
    desk(0, 1.4, papers="KRONIKA")
    r = rieux(); place(r, (0, 2.6), (0, -10)); seated(r); idle(r, 1, N)
    float_text("kto", "?", (0, 0.8, 3.0), 0.9, (1, 0.85, 0.3), 4, PF(1) - 2)
    f, s = 1, 1
    while f < PF(1):
        arm_fwd(r.armR, [(f, 1.0 + 0.1 * s)]); f += 5; s = -s
    face(r, PF(1), (0, -10))
    cuts([(0, (0, -1.6, 2.6), (0, 1.6, 1.2), (0, -1.2, 2.6), (0, 1.6, 1.2)),
          (1, (0.2, -0.6, 2.0), (0, 2.6, 2.0), (0.2, -0.3, 2.0), (0, 2.6, 2.0))])

def shot25():  # he knows what the celebrating crowd doesn't: the plague bacillus never dies. It waits.
    city_gate(0, 0, mode="night")
    r = rieux(); place(r, (0, -3.0), (0, -10)); idle(r, 1, N)
    ppl = crowd(10, (-6, 6, -10, -6), (0, 0), start=140)
    fireworks((0, 6, 12), 4, 4)
    # B/C: a dark cellar - old linen, and glowing eyes in the dark
    room(80, 0, 8, 6, 3.0, STONE, STONE, back_window=False, lights=False)
    point((80, 0, 2.6), 15, (0.5, 0.55, 0.7), 1.0)
    mesh_obj("linen", [((78.2, 1.6, 0), (79.6, 2.6, 0.6)), ((80.4, 1.8, 0), (81.6, 2.8, 0.8))], mat_flat("linenc", C(200, 196, 180)))
    float_text("bakcyl", "BAKCYL NIGDY NIE UMIERA", (80, 0.9, 1.25), 0.12, (1, 0.3, 0.3), PF(1))
    eyes = mesh_obj("rateyes", [((79.9, 2.0, 0.25), (79.97, 2.02, 0.31)), ((80.03, 2.0, 0.25), (80.1, 2.02, 0.31))], mat_flat("redeyes", C(255, 30, 30), emit=10))
    hide(eyes, [(1, True), (PF(2), False)])
    cuts([(0, (0.6, -6.0, 2.0), (0, -3.0, 2.0), (0.5, -5.4, 2.0), (0, -3.0, 2.0)),
          (1, (80, -2.4, 1.6), (80, 2.0, 0.8), (80, -1.6, 1.2), (80, 2.0, 0.5))])

def shot26():  # Camus: evil can't be defeated forever, we can only fight it - together
    oran_street()
    cast = [rieux(), tarrou(), rambert(), grand(), castel()]
    for i, c in enumerate(cast):
        x = -3.2 + i * 1.6
        place(c, (x, 1.4), (x, -10)); idle(c, 1, N)
    for a, b in zip(cast, cast[1:]):
        ky(a.armR, PF(1) + 2, 0); ky(a.armR, PF(1) + 10, -1.5)        # arms round each other's shoulders
    halo(cast[1], 2) if False else None
    cam([(1, (0, -2.4, 2.2), (0, 1.4, 2.0)), (N, (0, -7.0, 3.6), (0, 1.4, 1.8))])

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
