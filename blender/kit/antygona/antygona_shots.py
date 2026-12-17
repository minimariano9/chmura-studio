"""'Antygona' blocky animation (Thebes).  Reuses the blocky library + Lalka helpers.
  & "E:\\blender.exe" --background --python antygona_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python antygona_shots.py -- --shot 3                (whole shot)
FACING RULE: everything that moves goes through move(); it turns the body to face the direction of travel.
Facing angle for a direction (dx, dy) is atan2(dx, -dy)  (characters/horses look along local -Y).
"""
import os
_lalka = open(os.path.join(KIT, "lalka", "lalka_shots.py"), encoding="utf-8").read()
exec(_lalka[:_lalka.index("# ===================================================================== shots")])

_orig_lp = light_preset
_LP = [False]
def light_preset(mode):          # only the first set in a shot lights it (no double suns)
    if _LP[0]:
        return
    _LP[0] = True; _orig_lp(mode)

# ===================================================================== direction helpers
def ang_to(p, q):
    return math.atan2(q[0] - p[0], -(q[1] - p[1]))

def _near(a, ref):           # pick the equivalent angle closest to ref (no 300-degree spins)
    while a - ref > math.pi:
        a -= 2 * math.pi
    while a - ref < -math.pi:
        a += 2 * math.pi
    return a

def move(c, keys, walk=True, turn=5, period=14, swing=0.55, arms=True):
    """keys: [(frame, (x, y)), ...]. Keys location AND turns the root to face the travel direction."""
    root = c.root
    z = root.location.z
    cur = root.rotation_euler.z
    kz(root, keys[0][0], cur)
    for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
        if (p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2 > 1e-6:
            a = _near(ang_to(p0, p1), cur)
            kz(root, f0, cur); kz(root, min(f0 + turn, f1), a); kz(root, f1, a)
            cur = a
        root.location = (p0[0], p0[1], z); root.keyframe_insert("location", frame=f0)
        root.location = (p1[0], p1[1], z); root.keyframe_insert("location", frame=f1)
    if walk:
        walk_cycle(c, keys[0][0], keys[-1][0], period=period, swing=swing, arms=arms)
    c.facing = cur
    return cur

def face(c, f, target, turn=0):
    """turn the body towards a point at frame f"""
    p = c.root.location
    a = _near(ang_to((p.x, p.y), target), getattr(c, "facing", c.root.rotation_euler.z))
    if turn:
        kz(c.root, f, getattr(c, "facing", c.root.rotation_euler.z)); f += turn
    kz(c.root, f, a); c.facing = a; c.root.rotation_euler.z = a
    return a

def place(c, xy, look_at):
    """put a character at xy, facing look_at (static)"""
    c.root.location.x, c.root.location.y = xy
    a = ang_to(xy, look_at); c.root.rotation_euler.z = a; c.facing = a
    return a

def CF(k):        # cut frame: int = phrase index, float = fraction of the shot
    return round(k * N) + 1 if isinstance(k, float) else PF(k)

def cuts(segs):
    """segs: [(phrase_index_or_fraction, cam0, aim0, cam1, aim1), ...] -> hard cuts"""
    out = []
    for i, (k, c0, a0, c1, a1) in enumerate(segs):
        fs = 1 if i == 0 else CF(k) - 4
        fe = (CF(segs[i + 1][0]) - 5) if i + 1 < len(segs) else N
        out.append((fs, fe, c0, a0, c1, a1))
    cam_cut(out)

# ===================================================================== materials
MARBLE = mat_tex("marble", 16, 16, None, 0.04, lambda x, y: C(200, 196, 188) if x % 16 == 0 or y % 16 == 0 else C(236, 232, 224))
SANDSTONE = mat_tex("sandstone", 16, 16, None, 0.08, lambda x, y: C(170, 140, 96) if y % 4 == 0 or (x + (4 if (y // 4) % 2 else 0)) % 8 == 0 else C(214, 182, 132))
ROCK = mat_tex("rock", 16, 16, None, 0.2, lambda x, y: C(92, 84, 76) if random.random() > 0.3 else C(70, 64, 58))
DRYGRASS = mat_tex("drygrass", 16, 16, None, 0.12, lambda x, y: C(170, 160, 90) if random.random() > 0.25 else C(140, 130, 70))
SAND = mat_tex("sandg", 16, 16, C(214, 192, 146), 0.1)
OLIVE = mat_tex("oliveleaf", 8, 8, None, 0.15, lambda x, y: C(110, 130, 90) if random.random() > 0.3 else C(80, 100, 66))
BRONZE = mat_flat("bronze", C(186, 136, 62), 0.08)
PURPLE = mat_flat("purple", C(110, 40, 120))
FIRE = mat_flat("fire", C(255, 150, 50), 0.2, emit=8)
CREST_R = mat_flat("crest_r", C(190, 30, 36)); CREST_K = mat_flat("crest_k", C(30, 30, 30))

OUTFITS.update({
    "chiton_w":  dict(main=C(236, 232, 220), sleeve=SKIN, pants=SKIN, boots=C(130, 90, 50)),
    "chiton_b":  dict(main=C(70, 100, 170), sleeve=SKIN, pants=SKIN, boots=C(130, 90, 50)),
    "chiton_p":  dict(main=C(230, 170, 150), sleeve=SKIN, pants=SKIN, boots=C(130, 90, 50)),
    "royal":     dict(main=C(110, 40, 120), sleeve=C(110, 40, 120), pants=SKIN, boots=C(150, 110, 40)),
    "royal_r":   dict(main=C(150, 30, 40), sleeve=C(150, 30, 40), pants=SKIN, boots=C(150, 110, 40)),
    "armor":     dict(main=C(186, 136, 62), sleeve=SKIN, pants=SKIN, boots=C(110, 76, 40)),
    "armor_k":   dict(main=C(120, 110, 100), sleeve=SKIN, pants=SKIN, boots=C(110, 76, 40)),
})

# ===================================================================== accessories
def skirt_short(c, col):
    return mesh_obj(c.name + "_chiton", [((-0.3, -0.2, 0.42), (0.3, 0.2, 0.86))], mat_tex(c.name + "_cht", 8, 8, col, 0.05), c.root)
def belt(c, col=C(150, 110, 40)):
    return mesh_obj(c.name + "_belt", [((-0.27, -0.14, 0.0), (0.27, 0.14, 0.08))], mat_flat(c.name + "_beltc", col), c.body)
def crown(c, small=False):
    h = 0.12 if small else 0.2
    b = [((-0.27, -0.27, 0.46), (0.27, 0.27, 0.56))] + [((x - 0.05, y - 0.05, 0.56), (x + 0.05, y + 0.05, 0.56 + h)) for x in (-0.22, 0, 0.22) for y in (-0.22, 0.22)]
    return mesh_obj(c.name + "_crown", b, GOLD, c.head)
def helmet(c, crest=CREST_R):
    return mesh_obj(c.name + "_helmet", [((-0.29, -0.29, 0.3), (0.29, 0.29, 0.58), 0), ((-0.29, 0.1, -0.05), (0.29, 0.29, 0.3), 0),
                                        ((-0.3, -0.29, -0.05), (-0.22, 0.29, 0.3), 0), ((0.22, -0.29, -0.05), (0.3, 0.29, 0.3), 0),
                                        ((-0.06, -0.32, 0.55), (0.06, 0.4, 0.85), 1)], [BRONZE, crest], c.head)
def shield(c, col=C(150, 30, 40)):
    b = [((-0.07, -0.45, -0.75), (0.0, 0.45, 0.05), 0), ((-0.08, -0.35, -0.85), (0.0, 0.35, 0.15), 0), ((-0.1, -0.12, -0.45), (0.0, 0.12, -0.25), 1)]
    return mesh_obj(c.name + "_shield", b, [BRONZE, mat_flat(c.name + "_shc", col)], c.armL, (-0.14, 0, -0.1))
def sword(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_sword", [((-0.03, -0.9, -0.03), (0.03, -0.1, 0.03), 0), ((-0.12, -0.12, -0.04), (0.12, -0.06, 0.04), 1),
                                       ((-0.035, -0.06, -0.035), (0.035, 0.1, 0.035), 1)], [STEEL, GOLD], a, (0, -0.02, -0.62))
def spear(c):
    return mesh_obj(c.name + "_spear", [((-0.03, -0.03, -1.4), (0.03, 0.03, 1.5), 0), ((-0.06, -0.06, 1.5), (0.06, 0.06, 1.8), 1)],
                    [WOOD, BRONZE], c.armR, (0, -0.05, -0.62))
def staff(c):
    return mesh_obj(c.name + "_staff", [((-0.035, -0.035, -1.4), (0.035, 0.035, 0.9))], WOOD, c.armR, (0, -0.05, -0.62))
def bandage(c):
    return mesh_obj(c.name + "_bandage", [((-0.27, -0.27, 0.18), (0.27, 0.27, 0.3))], mat_flat("bandage", C(236, 232, 220)), c.head)
def laurel(c):
    return mesh_obj(c.name + "_laurel", [((x - 0.06, y - 0.06, 0.44), (x + 0.06, y + 0.06, 0.56)) for x, y in
                                         [(-0.27, -0.2), (-0.27, 0), (-0.27, 0.2), (0.27, -0.2), (0.27, 0), (0.27, 0.2), (-0.15, 0.27), (0, 0.27), (0.15, 0.27)]],
                    mat_flat("laurel", C(70, 130, 60)), c.head)
def scroll(c):
    return mesh_obj(c.name + "_scroll", [((-0.25, -0.08, -0.08), (0.25, 0.08, 0.08), 0), ((-0.2, -0.06, -0.3), (0.2, -0.05, 0.0), 0)],
                    [PAPER], c.armR, (0, -0.15, -0.62))
def cape(c, col):
    return mesh_obj(c.name + "_cape", [((-0.28, 0.13, -0.6), (0.28, 0.2, 0.75))], mat_flat(c.name + "_capec", col), c.body)
def exclaim(c, f, txt="!", col=(1, 0.2, 0.2), z=3.2):
    t = text3d(c.name + "_excl", txt, (0, 0, z), 0.8, mat_emit("excl", col, 2.0), parent=c.root)
    t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=1); t.keyframe_insert("scale", frame=f)
    t.scale = (1.2,) * 3; t.keyframe_insert("scale", frame=f + 5); t.scale = (1,) * 3; t.keyframe_insert("scale", frame=f + 9)
    con = t.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_Z"; con.up_axis = "UP_Y"
    return t

def ghost_all(c, tint=(0.8, 0.9, 1.0), alpha=0.5):
    """glowing see-through version of a finished character (incl. accessories); returns list of mix nodes"""
    mixes = []
    for ob in [c.root] + list(c.root.children_recursive):
        if ob.type == "MESH":
            for i, m in enumerate(ob.data.materials):
                if not m or not m.node_tree or not any(n.type == "TEX_IMAGE" for n in m.node_tree.nodes):
                    continue                     # e.g. name-tag background: leave as is
                mc = m.copy(); ob.data.materials[i] = mc
                mixes.append(ghostify(mc, tint, 1.4, alpha))
    c.ghost_mix = mixes
    return mixes

def kneel(c, f=1):
    kx(c.legL, f, 1.45); kx(c.legR, f, 0); klz(c.root, f, -0.42)

def lie(c, f=1, roll=0.0):
    c.root.rotation_euler.y = math.pi / 2; c.root.keyframe_insert("rotation_euler", index=1, frame=f)
    klz(c.root, f, 0.27)

# ===================================================================== cast
def edyp(pos=(0, 0, 0), name="Edyp", **k):
    c = make_char(name, "royal", pos, 0, hair=C(160, 160, 160), eye=C(70, 90, 120), beard=C(160, 160, 160), tag="Edyp", tag_z=2.95, **k)
    skirt_short(c, C(110, 40, 120)); belt(c); return c
def antygona(pos=(0, 0, 0), name="Antygona", **k):
    c = make_char(name, "chiton_w", pos, 0, hair=C(50, 32, 22), eye=C(90, 70, 40), long_hair=True, tag="Antygona", **k)
    long_skirt(c, C(236, 232, 220)); mesh_obj(name + "_sash", [((-0.27, -0.14, 0.05), (0.27, 0.14, 0.14))], mat_flat("sash_b", C(50, 80, 170)), c.body)
    return c
def ismena(pos=(0, 0, 0), name="Ismena", **k):
    c = make_char(name, "chiton_p", pos, 0, hair=C(150, 100, 50), eye=C(60, 110, 80), long_hair=True, tag="Ismena", **k)
    long_skirt(c, C(230, 170, 150)); return c
def eteokles(pos=(0, 0, 0), name="Eteokles", armed=True, **k):
    c = make_char(name, "armor", pos, 0, hair=C(60, 40, 26), eye=C(70, 90, 120), beard=C(60, 40, 26), tag="Eteokles", tag_z=3.2, **k)
    skirt_short(c, C(70, 100, 170)); cape(c, C(50, 80, 170))
    if armed:
        helmet(c, CREST_R); shield(c, C(50, 80, 170))
    return c
def polinejkes(pos=(0, 0, 0), name="Polinejkes", armed=True, **k):
    c = make_char(name, "armor_k", pos, 0, hair=C(30, 24, 20), eye=C(70, 70, 70), beard=C(30, 24, 20), tag="Polinejkes", tag_z=3.2, **k)
    skirt_short(c, C(40, 40, 40)); cape(c, C(60, 110, 60))
    if armed:
        helmet(c, CREST_K); shield(c, C(60, 110, 60))
    return c
def kreon(pos=(0, 0, 0), name="Kreon", crowned=True, **k):
    c = make_char(name, "royal_r", pos, 0, hair=C(30, 26, 24), eye=C(60, 60, 60), beard=C(30, 26, 24), tag="Kreon", tag_z=2.95, **k)
    skirt_short(c, C(150, 30, 40)); belt(c, C(220, 180, 60))
    if crowned:
        crown(c)
    return c
def hajmon(pos=(0, 0, 0), name="Hajmon", **k):
    c = make_char(name, "chiton_b", pos, 0, hair=C(120, 80, 40), eye=C(60, 110, 190), tag="Hajmon", **k)
    skirt_short(c, C(70, 100, 170)); belt(c); return c
def tejrezjasz(pos=(0, 0, 0), name="Tejrezjasz", **k):
    c = make_char(name, "chiton_w", pos, 0, hair=C(240, 240, 240), eye=C(220, 220, 220), beard=C(240, 240, 240), sleepy=True, tag="Tejrezjasz", **k)
    long_skirt(c, C(236, 232, 220)); staff(c); return c
def eurydyka(pos=(0, 0, 0), name="Eurydyka", **k):
    c = make_char(name, "royal", pos, 0, hair=C(40, 30, 24), eye=C(90, 70, 40), long_hair=True, tag="Eurydyka", tag_z=2.85, **k)
    long_skirt(c, C(110, 40, 120)); crown(c, small=True); return c
def straznik(pos=(0, 0, 0), name="Straznik", tag="Strażnik", **k):
    c = make_char(name, "armor", pos, 0, hair=C(60, 40, 26), eye=C(70, 70, 70), tag=tag, tag_z=3.2, **k)
    skirt_short(c, C(150, 30, 40)); helmet(c, CREST_R); spear(c); return c
def sofokles(pos=(0, 0, 0), name="Sofokles", **k):
    c = make_char(name, "chiton_w", pos, 0, hair=C(230, 230, 230), eye=C(70, 90, 120), beard=C(240, 240, 240), tag="Sofokles", **k)
    long_skirt(c, C(236, 232, 220)); laurel(c); scroll(c); return c
CIT = [("chiton_w", C(236, 232, 220)), ("chiton_b", C(70, 100, 170)), ("chiton_p", C(230, 170, 150))]
def citizen(i, pos=(0, 0, 0), **k):
    o, col = random.choice(CIT)
    if random.random() < 0.45:
        c = make_char(f"Teb{i}", o, pos, 0, hair=random.choice([C(50, 32, 22), C(150, 100, 50), C(30, 24, 20)]), long_hair=True, **k)
        long_skirt(c, col)
    else:
        c = make_char(f"Teb{i}", o, pos, 0, hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(140, 100, 60)]),
                      beard=random.choice([None, C(60, 40, 26)]), **k)
        skirt_short(c, col)
    return c
def soldier(i, pos=(0, 0, 0), foreign=False, **k):
    c = make_char(f"Wojownik{i}", "armor_k" if foreign else "armor", pos, 0, hair=C(50, 36, 26), eye=C(70, 70, 70), **k)
    skirt_short(c, C(40, 40, 40) if foreign else C(150, 30, 40)); helmet(c, CREST_K if foreign else CREST_R)
    shield(c, C(60, 110, 60) if foreign else C(50, 80, 170)); spear(c)
    return c

def dog(name, pos, rot=0):
    root = link(bpy.data.objects.new(name, None)); root.location = pos; root.rotation_euler.z = rot
    g = mat_flat("dogc", C(110, 100, 90))
    mesh_obj(name + "_b", [((-0.2, -0.45, 0.35), (0.2, 0.45, 0.7)), ((-0.17, -0.8, 0.5), (0.17, -0.42, 0.85)), ((-0.08, -0.95, 0.55), (0.08, -0.8, 0.7)),
                           ((-0.15, -0.65, 0.85), (-0.06, -0.55, 0.98)), ((0.06, -0.65, 0.85), (0.15, -0.55, 0.98)), ((-0.04, 0.45, 0.6), (0.04, 0.8, 0.7))] +
             [((x - 0.07, y - 0.07, 0), (x + 0.07, y + 0.07, 0.36)) for x in (-0.13, 0.13) for y in (-0.35, 0.35)], g, root)
    return root

def crows(name, center, n, r, z, f0=1):
    pivot = link(bpy.data.objects.new(name, None)); pivot.location = center
    rotz(pivot, [(f0, 0), (N, 0.02 * N)])      # circling counter-clockwise = the way the birds face
    blk = mat_flat("crow", C(20, 20, 24))
    for i in range(n):
        a = i / n * 2 * math.pi
        b = link(bpy.data.objects.new(f"{name}{i}", None)); b.parent = pivot
        b.location = (r * math.cos(a), r * math.sin(a), z + 0.6 * math.sin(i * 1.7))
        b.rotation_euler.z = a + math.pi            # body along the circle tangent (flight direction)
        mesh_obj(f"{name}{i}_body", [((-0.08, -0.25, -0.06), (0.08, 0.2, 0.06)), ((-0.04, -0.34, -0.02), (0.04, -0.25, 0.03))], blk, b)
        for s in (-1, 1):
            w = mesh_obj(f"{name}{i}_w{s}", [((0, -0.1, -0.01), (0.4 * s, 0.1, 0.01))], blk, b)
            f = f0 + i
            while f < N:
                ky(w, f, 0.6 * s); ky(w, f + 4, -0.4 * s); f += 8

# ===================================================================== sets
def olive(x, y):
    mesh_obj("olive_t", [((x - 0.2, y - 0.2, 0), (x + 0.2, y + 0.2, 1.4)), ((x - 0.15, y, 1.2), (x + 0.15, y + 0.6, 2.0))], BARK)
    mesh_obj("olive_l", [{"lo": (x - 1.4 + dx, y - 1.2 + dy, 1.9 + dz), "hi": (x - 0.4 + dx, y - 0.2 + dy, 2.7 + dz), "tile": 1}
                         for dx, dy, dz in [(0, 0, 0), (1, 0, 0.2), (0.5, 1, 0), (1.4, 1.2, 0.3), (0.6, 0.5, 0.7)]], OLIVE)

def temple(ox, oy, cols=6, w=12, d=8):
    mesh_obj("stylobate", [{"lo": (ox - w / 2 - 1 + i * 0.4, oy - 1 + i * 0.4, i * 0.35), "hi": (ox + w / 2 + 1 - i * 0.4, oy + d + 1 - i * 0.4, (i + 1) * 0.35), "tile": 1} for i in range(3)], MARBLE)
    b = []
    for i in range(cols):
        x = ox - w / 2 + 0.6 + i * (w - 1.2) / (cols - 1)
        for y in (oy + 0.4, oy + d - 0.4):
            b.append(((x - 0.3, y - 0.3, 1.05), (x + 0.3, y + 0.3, 5.0))); b.append(((x - 0.42, y - 0.42, 5.0), (x + 0.42, y + 0.42, 5.25)))
    mesh_obj("columns", b, MARBLE)
    mesh_obj("cella", [{"lo": (ox - w / 2 + 2, oy + 1.8, 1.05), "hi": (ox + w / 2 - 2, oy + d - 1.2, 5.0), "tile": 1}], SANDSTONE)
    mesh_obj("door_dark", [((ox - 1, oy + 1.75, 1.05), (ox + 1, oy + 1.8, 3.6))], BLACK)
    mesh_obj("entabl", [{"lo": (ox - w / 2 - 0.2, oy - 0.2, 5.25), "hi": (ox + w / 2 + 0.2, oy + d + 0.2, 6.0), "tile": 1}], MARBLE)
    mesh_obj("pediment", [{"lo": (ox - w / 2 + i * 1.2, oy - 0.2, 6.0 + i * 0.45), "hi": (ox + w / 2 - i * 1.2, oy + d + 0.2, 6.45 + i * 0.45), "tile": 1} for i in range(5)], MARBLE)
    mesh_obj("frieze", [((ox - w / 2 - 0.21, oy - 0.21, 5.5), (ox + w / 2 + 0.21, oy - 0.2, 5.75))], mat_flat("frieze", C(60, 90, 150)))

def house(x, y, w=4, d=4, h=3):
    mesh_obj("house", [{"lo": (x, y, 0), "hi": (x + w, y + d, h), "tile": 1}], mat_tex("whitewash", 8, 8, C(232, 226, 210), 0.05))
    mesh_obj("hroof", [{"lo": (x - 0.2, y - 0.2, h), "hi": (x + w + 0.2, y + d + 0.2, h + 0.25), "tile": 1}], mat_flat("terracotta", C(170, 90, 60)))
    mesh_obj("hdoor", [((x + w / 2 - 0.5, y - 0.03, 0), (x + w / 2 + 0.5, y, 2.0))], BLACK)

def city(ox=0, oy=0, mode="dusk"):
    light_preset(mode)
    ground("sand", SAND, 70, ox, oy, -0.01)
    mesh_obj("plaza", [{"lo": (ox - 9, oy - 6, -0.3), "hi": (ox + 9, oy + 8, 0.02), "tile": 1}], MARBLE)
    temple(ox, oy + 10)
    random.seed(7)
    for i in range(16):
        side = -1 if i % 2 else 1
        house(ox + side * random.uniform(11, 22) - 2, oy + random.uniform(-10, 24), random.choice([3, 4, 5]), random.choice([3, 4]), random.choice([3, 4, 5]))
    for (x, y) in ((-8, -4), (8, -4), (-8, 5), (8, 5)):
        olive(ox + x, oy + y)

def walls(ox=0, oy=0, mode="dusk", gate=True, ground_mat=None):
    """city wall along X at y=oy, the plain (outside) is towards -Y"""
    light_preset(mode)
    ground("plain", ground_mat or DRYGRASS, 90, ox, oy - 20, -0.02)
    b = []
    for x0, x1 in ((ox - 40, ox - 2.5), (ox + 2.5, ox + 40)) if gate else ((ox - 40, ox + 40),):
        b.append({"lo": (x0, oy, 0), "hi": (x1, oy + 2.5, 6), "tile": 1})
        for x in np.arange(x0, x1 - 0.6, 1.6):
            b.append({"lo": (x, oy, 6), "hi": (x + 0.8, oy + 2.5, 6.8), "tile": 1})
    for x in (ox - 3.8, ox + 3.8, ox - 18, ox + 18):
        b.append({"lo": (x - 1.3, oy - 0.6, 0), "hi": (x + 1.3, oy + 3.1, 8.0), "tile": 1})
    if gate:
        b.append({"lo": (ox - 2.5, oy, 4.2), "hi": (ox + 2.5, oy + 2.5, 6.8), "tile": 1})
    mesh_obj("wall", b, SANDSTONE)
    if gate:
        mesh_obj("gate", [((ox - 2.5, oy + 1.2, 0), (ox + 2.5, oy + 1.4, 4.2))], mat_flat("gatewood", C(90, 60, 36)))
    for (x, y) in ((-12, -10), (14, -14), (-22, -18), (6, -26)):
        olive(ox + x, oy + y)
    tall_grass(200, (ox - 20, ox + 20, oy - 25, oy - 1))

def palace(ox=0, oy=0, dark=False):
    room(ox, oy, 14, 12, 6.0, SANDSTONE, MARBLE, back_window=False, lights=not dark)
    b = []
    for x in (ox - 4.5, ox + 4.5):
        for y in (oy - 3, oy, oy + 3):
            b.append(((x - 0.35, y - 0.35, 0), (x + 0.35, y + 0.35, 6.0)))
    mesh_obj("pcols", b, MARBLE)
    mesh_obj("pfront", [{"lo": (ox - 7.3, oy - 6.3, 0), "hi": (ox - 1.5, oy - 6.0, 6.0), "tile": 1}, {"lo": (ox + 1.5, oy - 6.3, 0), "hi": (ox + 7.3, oy - 6.0, 6.0), "tile": 1},
                       {"lo": (ox - 1.5, oy - 6.3, 3.6), "hi": (ox + 1.5, oy - 6.0, 6.0), "tile": 1}], SANDSTONE)
    mesh_obj("dais", [((ox - 2.5, oy + 3.2, 0), (ox + 2.5, oy + 5.8, 0.4)), ((ox - 1.8, oy + 3.6, 0.4), (ox + 1.8, oy + 5.8, 0.7))], MARBLE)
    mesh_obj("throne", [((ox - 0.6, oy + 4.4, 0.7), (ox + 0.6, oy + 5.1, 1.25), 0), ((ox - 0.6, oy + 4.9, 1.25), (ox + 0.6, oy + 5.1, 3.0), 0),
                        ((ox - 0.7, oy + 4.4, 1.25), (ox - 0.55, oy + 5.1, 1.7), 0), ((ox + 0.55, oy + 4.4, 1.25), (ox + 0.7, oy + 5.1, 1.7), 0),
                        ((ox - 0.5, oy + 4.45, 1.25), (ox + 0.5, oy + 4.95, 1.32), 1)], [GOLD, mat_flat("cushion", C(150, 30, 40))])
    mesh_obj("banners", [((x - 0.6, oy + 5.85, 1.5), (x + 0.6, oy + 5.95, 5.4)) for x in (ox - 3.2, ox + 3.2)], mat_flat("banner", C(150, 30, 40)))
    for x in (ox - 2.8, ox + 2.8):
        mesh_obj("brazier", [((x - 0.3, oy + 2.4, 0), (x + 0.3, oy + 3.0, 1.0), 0), ((x - 0.25, oy + 2.45, 1.0), (x + 0.25, oy + 2.95, 1.35), 1)], [BRONZE, FIRE])
        point((x, oy + 2.7, 1.8), 0 if dark else 160, (1, 0.6, 0.3), 0.4)
    THRONE_SEAT[:] = [ox, oy + 4.75]
THRONE_SEAT = [0, 4.75]
def sit_throne(c):
    place(c, (THRONE_SEAT[0], THRONE_SEAT[1]), (THRONE_SEAT[0], -10)); c.root.location.z = 0.55; seated(c)

def cave(ox=0, oy=0, sealed=0.0):
    light_preset("night")
    ground("rockg", ROCK, 60, ox, oy, -0.015)
    random.seed(3)
    b = []
    for y in np.arange(oy, oy + 8, 1.0):
        for side in (-1, 1):
            b.append({"lo": (ox + side * 2.2 - 0.8 + random.uniform(-0.2, 0.2), y, 0), "hi": (ox + side * 2.2 + 0.8, y + 1.0, 3.2 + random.uniform(0, 0.6)), "tile": 1})
        b.append({"lo": (ox - 3, y, 3.0 + random.uniform(-0.2, 0.2)), "hi": (ox + 3, y + 1.0, 4.4), "tile": 1})
    b.append({"lo": (ox - 3, oy + 8, 0), "hi": (ox + 3, oy + 9, 4.4), "tile": 1})
    for _ in range(40):          # hill around the mouth
        x, y = ox + random.uniform(-14, 14), oy + random.uniform(-1, 12)
        if abs(x - ox) < 3.2 and y < oy + 9:
            continue
        b.append({"lo": (x - 1.5, y - 1.5, 0), "hi": (x + 1.5, y + 1.5, random.uniform(2, 7)), "tile": 1})
    mesh_obj("cave", b, ROCK)
    point((ox, oy + 4, 2.6), 25, (1, 0.7, 0.4), 0.6)

def wall_up(ox, oy, f0, f1):
    """stones appear one by one closing the cave mouth"""
    stones = [(x, z) for z in np.arange(0, 3.0, 0.5) for x in np.arange(ox - 1.4, ox + 1.4, 0.7)]
    n = len(stones)
    for i, (x, z) in enumerate(stones):
        s = mesh_obj(f"stone{i}", [{"lo": (x, oy - 0.2, z), "hi": (x + 0.68, oy + 0.4, z + 0.48), "tile": 1}], SANDSTONE)
        f = int(f0 + (f1 - f0) * i / n)
        s.scale = (1, 1, 0); s.keyframe_insert("scale", frame=1); s.keyframe_insert("scale", frame=f)
        s.scale = (1, 1, 1); s.keyframe_insert("scale", frame=f + 3)

def theater(ox=0, oy=0):
    light_preset("dusk"); ground("sand", SAND, 70, ox, oy)
    b = []
    for row in range(9):
        r = 6 + row * 1.0
        for k in range(28):
            a = math.pi * (0.05 + 0.9 * k / 27)
            x, y = ox + r * math.cos(a), oy + 2 + r * math.sin(a)
            b.append({"lo": (x - 0.6, y - 0.5, 0), "hi": (x + 0.6, y + 0.5, 0.45 * (row + 1)), "tile": 1})
    mesh_obj("seats", b, MARBLE)
    mesh_obj("orchestra", [{"lo": (ox - 5, oy - 3, -0.3), "hi": (ox + 5, oy + 6, 0.03), "tile": 1}], SANDSTONE)
    mesh_obj("skene", [{"lo": (ox - 7, oy - 5.5, 0), "hi": (ox + 7, oy - 4.5, 4), "tile": 1}], SANDSTONE)

def citizens_crowd(n, area, look_at, start=0):
    out = []
    for i in range(n):
        c = citizen(start + i, (random.uniform(area[0], area[1]), random.uniform(area[2], area[3]), 0))
        place(c, (c.root.location.x, c.root.location.y), look_at); idle(c, 1, N)
        if c.tag:
            hide(c.tag, [(1, True)])
        out.append(c)
    return out

# ===================================================================== shots
def shot1():   # title
    city()
    a = antygona(); place(a, (0, 1.0), (0, -10)); idle(a, 1, N)
    citizens_crowd(6, (-7, 7, 2, 7), (0, 0))
    cam([(1, (0.6, -6.0, 2.2), (0, 3, 2.6)), (N, (0.3, -4.2, 2.1), (0, 2, 2.2))])

def shot2():   # ancient Thebes
    city()
    citizens_crowd(10, (-8, 8, -5, 7), (0, 10))
    cam([(1, (-6, -12, 3.0), (0, 8, 4.0)), (N, (-8, -16, 14.0), (0, 8, 2.5))])

def shot3():   # Oedipus discovers the truth
    palace()
    e = edyp(); place(e, (0, 2.0), (0, -10)); idle(e, 1, N)
    j = make_char("Jokasta", "royal", (0, 0, 0), 0, hair=C(40, 30, 24), long_hair=True, tag="Jokasta"); long_skirt(j, C(110, 40, 120)); crown(j, True)
    place(j, (1.5, 2.2), (0, 2.0)); idle(j, 1, N)
    a = antygona(); place(a, (-1.5, 1.6), (0, 2.0)); idle(a, 1, N)
    shock = PF(2)
    exclaim(e, shock, "!?")
    rotx(e.armL, [(shock, 0), (shock + 6, 2.6)]); rotx(e.armR, [(shock, 0), (shock + 6, 2.6)])
    kx(e.head, shock, 0); kx(e.head, shock + 6, -0.2)
    cuts([(0, (0, -5.5, 2.6), (0, 2, 1.8), (0, -4.8, 2.6), (0, 2, 1.8)),
          (2, (0.3, -1.4, 2.2), (0, 2, 2.2), (0.3, -1.0, 2.2), (0, 2, 2.3))])

def shot4():   # blinds himself and leaves the city (shown with a bandage, walking out of the gate)
    walls(0, 0)
    e = edyp(); bandage(e); staff(e)
    bpy.data.objects.remove(bpy.data.objects["gate"])      # gate open, [(1, (0, 6)), (N, (0, -3.5))], period=22, swing=0.35, arms=False)
    rotx(e.armR, [(1, 0.5)])
    cam([(1, (0.0, -10, 2.0), (0, 2, 2.0)), (N, (0.0, -9, 1.9), (0, 0, 1.8))])

def shot5():   # two sons should rule in turns, Eteokles won't give back the throne
    palace()
    et = eteokles(armed=False); po = polinejkes(armed=False)
    sit_throne(et); idle(et, 1, N)
    place(po, (1.6, 2.6), (0, 4.75)); idle(po, 1, N)
    cr = crown(et)
    swap = PF(2)
    # the crown hops to Polinejkes and back (taking turns), then Eteokles keeps it
    locs(cr, [(1, (0, 0, 0)), (swap + 4, (0, 0, 0)), (swap + 14, (0.6, 1.4, 0.3)), (swap + 24, (0, 0, 0))])
    nope = PF(3)
    f, s = nope + 4, 1
    while f < N:
        kz(et.head, f, 0.35 * s); f += 6; s = -s
    rotx(po.armR, [(nope, 0), (nope + 8, 1.4)])
    rotx(et.armL, [(nope, 0), (nope + 6, 1.2)]); ky(et.armL, nope + 6, 0.8)
    cuts([(0, (0, -3.0, 2.6), (0.6, 4.0, 1.8), (0, -2.4, 2.6), (0.6, 4.0, 1.8)),
          (3, (0.4, 0.8, 1.8), (0.2, 4.75, 1.8), (0.4, 1.2, 1.8), (0.2, 4.75, 1.9))])

def shot6():   # Polynices brings a foreign army against Thebes
    walls(0, 0)
    po = polinejkes(); po.root.location = (-1, -26, 0)
    move(po, [(1, (-1, -26)), (N, (-1, -14))], period=12)
    sword(po); rotx(po.armR, [(1, 0.2), (PF(2), 0.2), (PF(2) + 6, 2.7)])
    for i in range(14):
        s = soldier(i, foreign=True)
        x, y = -6 + (i % 7) * 1.6, -30 - (i // 7) * 1.8
        s.root.location = (x, y, 0); move(s, [(1, (x, y)), (N, (x, y + 12))], period=12)
        if s.tag:
            hide(s.tag, [(1, True)])
    defenders = []
    for i in range(6):
        d = soldier(30 + i); d.root.location = (-8 + i * 3.2, 1.2, 6.0); place(d, (-8 + i * 3.2, 1.2), (0, -20)); idle(d, 1, N)
    cuts([(0, (12, -22, 2.6), (-1, -22, 1.8), (12, -17, 2.6), (-1, -17, 1.8)),
          (2, (-1, -6, 1.2), (-1, -14, 2.4), (-1, -6.5, 1.0), (-1, -14, 2.6))])

def shot7():   # the brothers kill each other in a duel
    walls(0, 0)
    et = eteokles(); po = polinejkes()
    place(et, (-1.2, -6), (1.2, -6)); place(po, (1.2, -6), (-1.2, -6))
    sword(et); sword(po)
    for c in (et, po):
        idle(c, 1, N)
        f, s = 1, 1
        while f < int(N * 0.65):
            kx(c.armR, f, 1.6 + 0.6 * s); f += 6; s = -s
    fall = int(N * 0.65)
    for c, side in ((et, -1), (po, 1)):
        c.root.keyframe_insert("rotation_euler", index=1, frame=fall)
        c.root.rotation_euler.y = side * math.pi / 2; c.root.keyframe_insert("rotation_euler", index=1, frame=fall + 10)
        klz(c.root, fall, 0); klz(c.root, fall + 10, 0.25)
    puffs_dust = [mesh_obj(f"dust{i}", [((-0.4, -0.4, -0.2), (0.4, 0.4, 0.2))], mat_emit("dust", (0.8, 0.7, 0.55), 0.6, alpha=0.4), None, (random.uniform(-2, 2), -6 + random.uniform(-1, 1), 0.2)) for i in range(6)]
    for p in puffs_dust:
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fall + 6)
        p.scale = (2.5, 2.5, 1.5); p.keyframe_insert("scale", frame=fall + 30)
    cam([(1, (0, -11.5, 2.0), (0, -6, 1.5)), (N, (0, -10.5, 1.8), (0, -6, 1.0))])

def shot8():   # uncle Kreon takes power
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    cr = bpy.data.objects["Kreon_crown"]
    locs(cr, [(1, (0, 0, 0.9)), (int(N * 0.5), (0, 0, 0))])
    rotx(k.armL, [(1, 2.8), (int(N * 0.5), 2.8), (int(N * 0.5) + 6, 0.4)]); rotx(k.armR, [(1, 2.8), (int(N * 0.5), 2.8), (int(N * 0.5) + 6, 0.4)])
    for i, x in enumerate((-3.5, 3.5)):
        g = straznik(name=f"Gw{i}", tag=None); place(g, (x, 3.3), (0, 0)); idle(g, 1, N)
    cam([(1, (0, -2.0, 2.0), (0, 4.75, 2.2)), (N, (0, -0.6, 2.0), (0, 4.75, 2.5))])

def body_outside(ox, oy):
    p = polinejkes(armed=False); p.root.location = (ox, oy, 0); lie(p); p.root.rotation_euler.z = 0.3
    if p.tag:
        p.tag.location.z = 1.2
    return p

def shot9():   # the decree: glorious funeral for one, the other left to dogs and birds
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    rotx(k.armR, [(1, 0), (8, 1.9), (PF(1) - 6, 1.9)])
    # B: funeral of Eteokles (at x=60)
    city(60, 0)
    bier = mesh_obj("bier", [((59, 1.0, 0), (61, 3.2, 0.8)), ((58.9, 0.9, 0.8), (61.1, 3.3, 0.9))], [WOOD])
    et = eteokles(armed=True); et.root.location = (60, 2.1, 0.9); lie(et); klz(et.root, 1, 1.15); et.root.rotation_euler.z = math.pi / 2
    flowers(40, (58.6, 61.4, 0.7, 3.5), z=0.9)
    mourners = citizens_crowd(8, (55, 65, 4, 7), (60, 2), start=40)
    for x in (57.5, 62.5):
        mesh_obj("torch", [((x - 0.06, 0.5, 0), (x + 0.06, 0.62, 1.8), 0), ((x - 0.12, 0.44, 1.8), (x + 0.12, 0.68, 2.1), 1)], [WOOD, FIRE])
        point((x, 0.56, 2.3), 80, (1, 0.6, 0.3), 0.3)
    # C: Polynices outside the walls, dogs and birds
    walls(120, 0)
    body_outside(120, -6)
    dog("dog1", (122.4, -5.0, 0), ang_to((122.4, -5.0), (120.6, -6)))
    dog("dog2", (118.0, -7.6, 0), ang_to((118.0, -7.6), (119.6, -6.2)))
    crows("crow", (120, -6, 0), 6, 2.2, 3.0)
    cuts([(0, (0, -1.6, 2.2), (0, 4.75, 2.2), (0, -1.0, 2.2), (0, 4.75, 2.3)),
          (1, (63, -4, 2.6), (60, 2, 1.2), (62, -3.6, 2.4), (60, 2, 1.2)),
          (2, (124, -12, 2.4), (120, -6, 1.0), (122, -11, 3.4), (120, -6, 1.2))])

def shot10():  # whoever buries him dies
    palace()
    k = kreon(); place(k, (0, 1.2), (0, -10)); idle(k, 1, N)
    rotx(k.armR, [(1, 0), (6, 1.55)])
    walls(120, 0)
    body_outside(120, -6)
    g = straznik(); place(g, (121.6, -4.6), (120, -10)); idle(g, 1, N)
    cuts([(0, (0, -1.6, 2.1), (0, 1.2, 2.2), (0, -1.2, 2.1), (0, 1.2, 2.2)),
          (1, (123.5, -11, 2.0), (120.6, -5.4, 1.6), (123.0, -10.4, 2.0), (120.6, -5.4, 1.6))])

def god_statue(x, y):
    mesh_obj("pedestal", [((x - 0.8, y - 0.8, 1.05), (x + 0.8, y + 0.8, 2.2))], MARBLE)
    s = make_char("Zeus", "chiton_w", (x, y, 2.2), 0, hair=C(236, 232, 220), skin=C(236, 232, 220), eye=C(236, 232, 220), beard=C(236, 232, 220))
    s.root.scale = (1.5, 1.5, 1.5); rotx(s.armR, [(1, 2.9)])
    mesh_obj("zbolt", [((-0.08, -0.08, -1.2), (0.08, 0.08, -0.6), 0)], mat_flat("zbolt", C(255, 240, 150), emit=6), s.armR)
    return s

def shot11():  # gods' laws are above the king's orders
    city(0, 0)
    god_statue(0, 13.0)
    point((0, 11, 6), 200, (1, 0.9, 0.6), 1.0)
    a = antygona(); place(a, (0, 6.0), (0, 13)); idle(a, 1, N)
    k = kreon(); place(k, (40, 0), (40, -10)); idle(k, 1, N)
    mesh_obj("lowstep", [((39, -1, 0), (41, 1, 0.01))], MARBLE)
    rotx(a.armL, [(PF(1), 0), (PF(1) + 8, 2.6)])
    cuts([(0, (2.5, 1.0, 1.6), (0, 11, 4.0), (2.0, 1.6, 1.6), (0, 11, 4.4)),
          (2, (0.7, 9.2, 1.8), (0, 6.0, 1.9), (0.6, 8.6, 1.8), (0, 6.0, 1.9))])

def shot12():  # asks Ismene for help; Ismene is scared and refuses
    city(0, 0)
    a = antygona(); i = ismena()
    place(a, (-0.7, 2.0), (0.7, 2.0)); place(i, (0.7, 2.0), (-0.7, 2.0))
    for c in (a, i):
        idle(c, 1, N)
    rotx(a.armR, [(1, 0), (8, 1.3)]); nod_talk(a, 1, PF(1))
    sc = PF(1)
    move(i, [(sc + 4, (0.7, 2.0)), (sc + 18, (1.6, 2.5))], walk=False)       # steps back...
    face(i, sc + 20, (-0.7, 2.0), turn=4)                                      # ...but keeps facing her sister
    rotx(i.armL, [(sc, 0), (sc + 8, 1.6)]); rotx(i.armR, [(sc, 0), (sc + 8, 1.6)])
    f, s = sc + 10, 1
    while f < N:
        kz(i.head, f, 0.35 * s); f += 6; s = -s
    cam([(1, (0.2, -2.4, 2.0), (0.2, 2.0, 1.9)), (N, (0.3, -1.8, 2.0), (0.4, 2.0, 1.9))])

def shot13():  # Antigone goes alone and covers her brother with earth
    walls(0, 0, mode="night")
    body_outside(0.4, -6)
    a = antygona(); a.root.location = (-6, -2, 0)
    arrive = PF(1)
    move(a, [(1, (-6, -2)), (arrive, (-0.6, -5.2))], period=14)
    kneel(a, arrive + 6)
    rotx(a.armR, [(arrive + 2, 0), (arrive + 8, 1.2)])
    for i in range(30):
        d = mesh_obj(f"earth{i}", [((-0.05, -0.05, -0.05), (0.05, 0.05, 0.05))], DIRT, None,
                     (random.uniform(-0.5, 1.3), -6 + random.uniform(-0.4, 0.4), 1.4))
        f0 = arrive + 8 + i
        d.keyframe_insert("location", frame=f0); d.location.z = 0.3; d.keyframe_insert("location", frame=f0 + 10)
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=f0 - 1)
        d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=f0)
    point((0, -6, 3), 60, (0.6, 0.7, 1.0), 2)
    cuts([(0, (-3, -12, 2.2), (-3, -3.5, 1.6), (-1.5, -12, 2.2), (-1.0, -4.5, 1.4)),
          (1, (1.8, -9.0, 1.4), (0, -5.6, 0.6), (1.6, -8.6, 1.4), (0, -5.6, 0.6))])

def shot14():  # a guard catches her and leads her to Kreon
    walls(0, 0, mode="night")
    body_outside(0.4, -6)
    a = antygona(); a.root.location = (-0.6, -5.2, 0); kneel(a, 1); place(a, (-0.6, -5.2), (0.4, -6))
    g = straznik(); g.root.location = (5, -9, 0)
    catch = int(N * 0.35)
    move(g, [(1, (5, -9)), (catch, (0.3, -4.6))], period=10)
    exclaim(g, 4, "!")
    kx(a.legL, catch + 2, 0); klz(a.root, catch + 2, -0.42); klz(a.root, catch + 8, 0)
    # both walk to the city gate (facing the gate as they go)
    move(a, [(catch + 10, (-0.6, -5.2)), (N, (-0.6, -1.0))], period=14)
    move(g, [(catch + 10, (0.3, -4.6)), (N, (0.4, -1.6))], period=14)
    rotx(g.armL, [(catch, 0), (catch + 6, 1.1)])
    point((0, -6, 3), 60, (0.6, 0.7, 1.0), 2)
    cam([(1, (4.5, -11.5, 2.2), (1.5, -5.5, 1.6)), (N, (3.0, -9.0, 2.2), (0.0, -2.5, 1.8))])

def shot15():  # she denies nothing and would do it again
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    a = antygona(); place(a, (0, 1.2), (0, 4.75)); idle(a, 1, N)
    g = straznik(); place(g, (1.4, 0.6), (0, 4.75)); idle(g, 1, N)
    nod_talk(a, 1, N, speed=8)
    rotx(k.armR, [(int(N * 0.5), 0), (int(N * 0.5) + 6, 1.5)])
    cuts([(0, (1.2, -1.4, 2.2), (0, 2.5, 1.8), (0.9, -1.0, 2.2), (0, 2.5, 1.8)),
          (0.55, (-1.0, 3.3, 2.2), (0, 1.2, 2.1), (-0.8, 3.0, 2.2), (0, 1.2, 2.1))])

def shot16():  # Ismene wants to die with her, Antigone refuses
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    a = antygona(); place(a, (0, 1.2), (0, 4.75)); idle(a, 1, N)
    i = ismena(); i.root.location = (-5, -1, 0)
    arr = int(N * 0.35)
    move(i, [(1, (-5, -1)), (arr, (-1.1, 1.0))], period=10)
    face(i, arr + 2, (0, 1.2), turn=4)
    face(a, arr + 4, (-1.1, 1.0), turn=4)
    rotx(a.armR, [(arr + 10, 0), (arr + 16, 1.5)])            # pushes her away
    move(i, [(arr + 16, (-1.1, 1.0)), (arr + 28, (-1.8, 0.6))], walk=False)
    face(i, arr + 30, (0, 1.2), turn=4)
    f, s = arr + 18, 1
    while f < N:
        kz(a.head, f, 0.3 * s); f += 6; s = -s
    cam([(1, (-1.0, -3.2, 2.2), (-0.8, 1.2, 1.7)), (N, (-0.6, -2.6, 2.1), (-0.6, 1.2, 1.7))])

def shot17():  # Kreon sentences her to be walled up in a cave
    cave(0, 0)
    a = antygona(); place(a, (0, 2.0), (0, -10)); idle(a, 1, N)
    k = kreon(); place(k, (-3.4, -3.0), (0, 0)); idle(k, 1, N); rotx(k.armR, [(1, 0), (6, 1.5)])
    for j, x in enumerate((1.6, 2.6)):
        g = straznik(name=f"Gs{j}", tag=None); place(g, (x, -1.4), (0, 0.2)); idle(g, 1, N)
        rotx(g.armL, [(1, 0.2), (10, 1.2)])
    wall_up(0, 0.2, int(N * 0.25), N - 8)
    point((-1, -4, 3), 80, (1, 0.7, 0.4), 1.5)
    cam([(1, (1.2, -7.5, 2.4), (0, 0.5, 1.6)), (N, (0.8, -6.5, 2.2), (0, 0.5, 1.6))])

def shot18():  # Haemon begs for mercy; the whole city is on her side
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    h = hajmon(); place(h, (0, 2.0), (0, 4.75)); kneel(h, 1); idle(h, 1, N)
    rotx(h.armL, [(1, 0), (8, 1.9)]); rotx(h.armR, [(1, 0), (8, 1.9)])
    pop_heart("hheart", h.root, 8, z=2.6)
    city(60, 0)
    crowd = citizens_crowd(18, (54, 66, -2, 6), (60, 12), start=60)
    for i, c in enumerate(crowd):
        f0 = PF(1) + random.randint(0, 14)
        rotx(c.armR, [(f0, 0), (f0 + 6, 2.8)])
        f, s = f0 + 6, 1
        while f < N:
            kx(c.armR, f, 2.6 + 0.3 * s); f += 8; s = -s
    cuts([(0, (1.4, -1.0, 1.8), (0, 3.4, 1.8), (1.2, -0.4, 1.8), (0, 3.4, 1.8)),
          (1, (60, -9, 3.0), (60, 2, 1.6), (60, -8, 3.2), (60, 2, 1.6))])

def shot19():  # Kreon listens to nobody: only power matters
    palace()
    k = kreon(); place(k, (0, 2.0), (0, -10)); idle(k, 1, N)
    h = hajmon(); place(h, (0.4, -0.2), (0, 2.0)); idle(h, 1, N)
    face(k, PF(0) + 6, (0, 10), turn=8)                       # turns his back
    cr = bpy.data.objects["Kreon_crown"]
    glow = point((0, 2.0, 2.6), 0, (1, 0.8, 0.3), 0.3)
    glow.data.keyframe_insert("energy", frame=1); glow.data.keyframe_insert("energy", frame=PF(1))
    glow.data.energy = 250; glow.data.keyframe_insert("energy", frame=PF(1) + 10)
    cuts([(0, (0.8, -2.6, 2.1), (0.2, 1.2, 1.9), (0.7, -2.2, 2.1), (0.2, 1.2, 1.9)),
          (1, (0.6, 4.2, 2.6), (0, 2.0, 2.2), (0.4, 3.6, 2.6), (0, 2.0, 2.3))])

def shot20():  # blind seer Tiresias arrives
    palace()
    k = kreon(); sit_throne(k); idle(k, 1, N)
    t = tejrezjasz(); t.root.location = (-1.5, -5.5, 0)
    boy = make_char("Chlopiec", "chiton_w", (0, 0, 0), 0, hair=C(150, 100, 50)); skirt_short(boy, C(236, 232, 220))
    boy.root.scale = (0.8, 0.8, 0.8); boy.root.location = (-0.8, -5.0, 0)
    move(t, [(1, (-1.5, -5.5)), (N, (-0.6, 0.4))], period=22, swing=0.3)
    move(boy, [(1, (-0.8, -5.0)), (N, (0.2, 0.9))], period=16, swing=0.4)
    rotx(t.armR, [(1, 0.5)])
    cam([(1, (2.6, -3.0, 2.0), (-1.2, -3.0, 1.7)), (N, (2.4, -1.0, 2.0), (-0.4, 0.6, 1.8))])

def lightning(x, y, f, name="bolt"):
    pts = [(x, y, 14)]
    for i in range(8):
        px, py, pz = pts[-1]; pts.append((px + random.uniform(-0.8, 0.8), py, pz - 1.6))
    b = [((min(a[0], c[0]) - 0.08, y - 0.08, c[2]), (max(a[0], c[0]) + 0.08, y + 0.08, a[2])) for a, c in zip(pts, pts[1:])]
    bo = mesh_obj(name, b, mat_flat("boltm", C(230, 240, 255), emit=15))
    hide(bo, [(1, True), (f, False), (f + 4, True), (f + 7, False), (f + 10, True)])
    L = point((x, y - 4, 8), 0, (0.8, 0.85, 1.0), 2)
    L.data.keyframe_insert("energy", frame=f - 1); L.data.energy = 6000; L.data.keyframe_insert("energy", frame=f)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=f + 10)

def shot21():  # the gods are furious; Kreon will pay with a death in his family
    city(0, 0, mode="night")
    lightning(-2, 14, 6); lightning(3, 16, 26, "bolt2")
    palace(60, 0)
    k = kreon(); place(k, (60.6, 2.4), (59.4, 0.6)); idle(k, 1, N)
    t = tejrezjasz(); place(t, (59.4, 0.6), (60.6, 2.4)); idle(t, 1, N)
    rotx(t.armL, [(PF(1), 0), (PF(1) + 6, 1.55)])
    move(k, [(PF(1) + 10, (60.6, 2.4)), (PF(1) + 22, (61.1, 3.0))], walk=False)
    face(k, PF(1) + 24, (59.4, 0.6), turn=4)
    cuts([(0, (0, -8, 2.0), (0, 10, 6.0), (0, -7, 2.0), (0, 10, 6.5)),
          (1, (58.6, -1.6, 2.2), (60.2, 1.8, 2.0), (58.9, -1.2, 2.2), (60.2, 1.8, 2.0))])

def shot22():  # Kreon finally breaks
    palace()
    k = kreon(); place(k, (0, 2.0), (0, -10)); idle(k, 1, N)
    kn = int(N * 0.3)
    kx(k.legL, kn, 0); kx(k.legL, kn + 8, 1.45); klz(k.root, kn, 0); klz(k.root, kn + 8, -0.42)
    kx(k.head, kn, 0); kx(k.head, kn + 8, 0.5)
    cr = bpy.data.objects["Kreon_crown"]
    locs(cr, [(kn + 4, (0, 0, 0)), (kn + 16, (0.5, -0.8, -1.9))]); rotx(cr, [(kn + 4, 0), (kn + 16, 1.2)])
    cam([(1, (0.6, -2.2, 2.0), (0, 2.0, 1.6)), (N, (0.4, -1.6, 1.6), (0, 2.0, 1.2))])

def shot23():  # first: bury Polynices; then he runs to free Antigone
    walls(0, 0)
    mesh_obj("mound", [{"lo": (-1.5, -7, 0), "hi": (1.5, -5, 0.6), "tile": 1}, {"lo": (-1, -6.6, 0.6), "hi": (1, -5.4, 0.9), "tile": 1}], DIRT)
    flowers(20, (-1.4, 1.4, -6.9, -5.1), z=0.6)
    for j, x in enumerate((-2.4, 2.4)):
        g = straznik(name=f"Gb{j}", tag=None); place(g, (x, -6), (0, -6)); idle(g, 1, N)
    cave(80, 0)
    k = kreon(); k.root.location = (80, -14, 0)
    move(k, [(PF(1) - 4, (80, -14)), (N, (80, -3))], period=10, swing=0.75)
    cuts([(0, (3.5, -12, 2.2), (0, -6, 0.8), (3.0, -11, 2.2), (0, -6, 0.8)),
          (1, (81.5, -1.0, 1.8), (80, -12, 1.8), (81.4, -0.6, 1.8), (80, -6, 1.8))])

def shot24():  # too late
    cave(0, 0)
    k = kreon(); place(k, (0, -2.6), (0, 4)); idle(k, 1, N)
    mesh_obj("rubble", [{"lo": (x, y, 0), "hi": (x + 0.6, y + 0.5, 0.45), "tile": 1} for x, y in [(-1.8, -0.6), (1.3, -0.4), (-1.2, -1.2), (1.6, -1.1), (0.9, -1.6)]], SANDSTONE)
    cam([(1, (1.2, -6.4, 1.8), (0, 0, 1.6)), (N, (0.8, -5.6, 1.8), (0, 1.0, 1.5))])

def shot25():  # Antigone is dead (shown symbolically: her blue sash on the floor, her spirit rising)
    cave(0, 0)
    mesh_obj("sash_floor", [((-0.6, 3.8, 0.0), (0.7, 4.1, 0.05)), ((0.5, 3.7, 0.0), (0.8, 4.4, 0.05))], mat_flat("sash_b", C(50, 80, 170)))
    beam = point((0, 4, 3.6), 120, (0.8, 0.9, 1.0), 0.3)
    a = antygona(name="AntygonaG"); place(a, (0, 4.6), (0, -10))
    if a.tag:
        hide(a.tag, [(1, True)])
    mixes = ghost_all(a, (0.85, 0.92, 1.0), 0.0)
    fade(mixes, [(1, 0.0), (8, 0.55), (N - 8, 0.0)])
    locs(a.root, [(1, (0, 4.6, 0)), (N, (0, 4.6, 1.4))])
    cam([(1, (0.4, -1.0, 1.4), (0, 4.0, 1.2)), (N, (0.3, 0.4, 1.4), (0, 4.0, 1.4))])

def shot26():  # Haemon attacks his father with a sword, misses, then takes his own life (shown as his spirit fading)
    cave(0, 0)
    mesh_obj("sash_floor", [((-0.6, 3.8, 0.0), (0.7, 4.1, 0.05))], mat_flat("sash_b", C(50, 80, 170)))
    k = kreon(); place(k, (0.9, 1.2), (-0.6, 2.2)); idle(k, 1, N)
    h = hajmon(); place(h, (-0.6, 2.2), (0.9, 1.2)); sword(h)
    lunge = int(N * 0.2)
    move(h, [(lunge, (-0.6, 2.2)), (lunge + 8, (0.3, 1.7))], walk=False)
    rotx(h.armR, [(1, 0.3), (lunge, 0.3), (lunge + 4, 2.4), (lunge + 9, 0.9)])
    move(k, [(lunge + 2, (0.9, 1.2)), (lunge + 9, (1.6, 0.6))], walk=False)       # dodges
    face(k, lunge + 11, (0.3, 1.7), turn=3)
    exclaim(k, lunge + 9, "!")
    turn_f = int(N * 0.5)
    face(h, turn_f, (0, 3.9), turn=6)
    kneel(h, turn_f + 8)
    rotx(h.armR, [(turn_f + 8, 0.2)])
    fade_f = int(N * 0.7)
    hide(h.root, [(1, False), (fade_f, True)])
    hg = hajmon(name="HajmonG"); hg.root.location = (0.3, 1.7, 0); hg.root.rotation_euler.z = h.root.rotation_euler.z
    kneel(hg, 1)
    if hg.tag:
        hide(hg.tag, [(1, True)])
    hide(hg.root, [(1, True), (fade_f, False)])
    mixes = ghost_all(hg, (0.85, 0.92, 1.0), 0.6)
    fade(mixes, [(fade_f, 0.6), (N - 4, 0.0)])
    locs(hg.root, [(fade_f, (0.3, 1.7, 0)), (N, (0.3, 1.7, 1.0))])
    point((0.5, 0.0, 2.6), 60, (1, 0.75, 0.5), 0.8)
    cam([(1, (1.1, -0.6, 1.9), (0.1, 2.2, 1.4)), (N, (1.0, -0.2, 1.8), (0.1, 2.6, 1.2))])

def shot27():  # his wife Eurydice hears and also takes her life (candle goes out, she fades)
    palace()
    eu = eurydyka(); place(eu, (0, 2.0), (-1.6, 0.4)); idle(eu, 1, N)
    m = citizen(90); place(m, (-1.6, 0.4), (0, 2.0)); idle(m, 1, N); nod_talk(m, 1, PF(1))
    rotx(eu.armL, [(int(N * 0.25), 0), (int(N * 0.25) + 6, 2.5)]); rotx(eu.armR, [(int(N * 0.25), 0), (int(N * 0.25) + 6, 2.5)])
    room(60, 0, 8, 8, 4, SANDSTONE, MARBLE, back_window=False, lights=False)
    mesh_obj("cstand", [((59.9, 1.9, 0), (60.1, 2.1, 1.2), 0), ((59.94, 1.94, 1.2), (60.06, 2.06, 1.45), 1)], [BRONZE, CANDLE])
    cl = point((60, 2.0, 1.7), 120, (1, 0.7, 0.4), 0.2)
    off = PF(1) + int((N - PF(1)) * 0.6)
    cl.data.keyframe_insert("energy", frame=PF(1)); cl.data.energy = 0; cl.data.keyframe_insert("energy", frame=off)
    e2 = eurydyka(name="EurydykaG"); place(e2, (61.0, 2.6), (60, -5))
    if e2.tag:
        hide(e2.tag, [(1, True)])
    mixes = ghost_all(e2, (0.85, 0.85, 1.0), 0.6)
    fade(mixes, [(PF(1), 0.6), (off, 0.0)])
    cuts([(0, (-0.6, -2.4, 2.1), (-0.6, 1.4, 1.9), (-0.5, -2.0, 2.1), (-0.6, 1.4, 1.9)),
          (1, (60.4, -1.8, 1.8), (60.4, 2.2, 1.5), (60.4, -1.4, 1.8), (60.4, 2.2, 1.5))])

def shot28():  # Kreon is left alone
    palace(dark=True)
    point((0, 4.5, 4.5), 120, (0.7, 0.75, 1.0), 1.0); point((0, 1.5, 2.5), 45, (0.7, 0.75, 1.0), 1.5)
    k = kreon(); sit_throne(k); idle(k, 1, N); kx(k.head, 1, 0.35)
    cam([(1, (0, 1.0, 1.8), (0, 4.75, 2.0)), (N, (0, -5.0, 3.2), (0, 4.75, 1.8))])

def shot29():  # he has power but lost everyone he loved
    palace(dark=True)
    point((0, 4.5, 4.5), 120, (0.7, 0.75, 1.0), 1.0); point((0, 1.5, 2.5), 45, (0.7, 0.75, 1.0), 1.5)
    k = kreon(); sit_throne(k); idle(k, 1, N); kx(k.head, 1, 0.35)
    glow = point((0, 4.6, 3.2), 0, (1, 0.8, 0.3), 0.3)
    glow.data.keyframe_insert("energy", frame=1); glow.data.energy = 160; glow.data.keyframe_insert("energy", frame=10)
    gh = []
    for c, x in ((antygona(name="AG"), -2.2), (hajmon(name="HG"), 2.2), (eurydyka(name="EG"), -3.6)):
        place(c, (x, 3.4), (0, -10))
        if c.tag:
            c.tag.location.z += 0.0
        mixes = ghost_all(c, (0.8, 0.88, 1.0), 0.0)
        fade(mixes, [(1, 0.0), (PF(1), 0.0), (PF(1) + 10, 0.5), (N - 6, 0.0)])
        if c.tag:
            hide(c.tag, [(1, True), (PF(1) + 6, False), (N - 10, True)])
    cuts([(0, (0.3, 1.6, 2.6), (0, 4.75, 2.5), (0.2, 2.0, 2.6), (0, 4.75, 2.6)),
          (1, (0, -3.0, 2.4), (0, 4.0, 2.0), (0, -3.6, 2.6), (0, 4.0, 2.0))])

def shot30():  # Sophocles: pride leads to a fall, conscience can matter more than orders
    theater(0, 0)
    s = sofokles(); place(s, (0, 1.5), (0, -10)); idle(s, 1, N)
    rotx(s.armR, [(1, 0.9)]); nod_talk(s, 1, PF(1))
    audience = citizens_crowd(26, (-10, 10, 9, 14), (0, 1.5), start=120)
    for c in audience:
        c.root.location.z = 0.45 * random.randint(1, 6)
    cuts([(0, (0.4, -3.2, 2.0), (0, 1.5, 2.0), (0.3, -2.4, 2.0), (0, 1.5, 2.1)),
          (1, (0, -2.0, 3.0), (0, 6, 2.0), (0, -9.0, 9.0), (0, 6, 1.5))])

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
