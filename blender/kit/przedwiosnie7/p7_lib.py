"""'Przedwiośnie' - long edition (Dec 2026). Kit: the La La Land/Hamlet/Latarnie chain + the 'grand' Przedwiośnie sets
(Baku on the Caspian, glass city, steppe, border village, Castle Square, 1920 battlefield, Nawłoć, Belweder)
+ new assets for this video: the Baryka flat in Baku, a grave, a steam train, Gajowiec's study, the Nawłoć salon,
a rose gazebo, a manor chapel, the Chłodek farm (czworaki, well sweep, haystacks), scales of inequality, a soldiers' cordon.
Loaded by p7_shots.py (exec)."""
import os, re as _re
_LLD = os.path.join(KIT, "lalaland")
for _f in ("ll_lib.py", "ll_props.py", "ll_sets.py"):
    exec(open(os.path.join(_LLD, _f), encoding="utf-8").read())
cam_data.clip_end = 9000

# --- dzuma: whitewashed street + palms (the Baku close-up street)
_dz = open(os.path.join(KIT, "dzuma", "dzuma_shots.py"), encoding="utf-8").read().split("\n")
exec("\n".join(l for l in _dz[10:16]))                           # WHITEWASH OCHRE SANDY SHUTTER TILE_W PALM
_dzs = "\n".join(_dz)
exec(_dzs[_dzs.index("def palm(x, y, h=5):"):_dzs.index("def city_gate(")])

# --- lalka's room(ox, oy, w, d, h, wall, floor, back_window, lights) as lroom (latarnie redefined room())
_lk = open(os.path.join(KIT, "lalka", "lalka_shots.py"), encoding="utf-8").read()
exec(_lk[_lk.index("def room(ox=0"):_lk.index("def chandelier(")].replace("def room(", "def lroom(", 1))

# --- the grand Przedwiośnie kit (renamed where it clashes with the chain)
_pz = open(os.path.join(KIT, "przedwiosnie", "przed_shots.py"), encoding="utf-8").read()
_pz = _pz[_pz.index("TAG_COL.update"):_pz.rindex("# ===================================================================== shots")]
for _a, _b in (("hut", "phut"), ("bare_tree", "pbare_tree"), ("flag", "pflag"), ("carried_flag", "pcarried_flag"), ("flash", "pflash"),
               ("soldier", "psoldier"), ("battlefield", "pbattlefield"), ("ftext", "pftext"), ("wide_sparkles", "pwide_sparkles"), ("room", "lroom")):
    _pz = _re.sub(r"\b" + _a + r"\(", _b + "(", _pz)
exec(_pz)

TAG_COL.update({"Cezary": (0.3, 0.9, 1.0), "Seweryn": (0.95, 0.8, 0.5), "Jadwiga": (1.0, 0.7, 0.85), "Gajowiec": (0.55, 0.75, 1.0),
                "Hipolit": (1.0, 0.85, 0.3), "Karolina": (1.0, 1.0, 0.6), "Laura": (0.85, 0.5, 1.0), "Wanda": (1.0, 0.4, 0.4),
                "Lulek": (1.0, 0.3, 0.25), "Barwicki": (0.75, 0.8, 0.85)})
OUTFITS.update({
    "boysuit":  dict(main=C(40, 60, 110), sleeve=C(40, 60, 110), pants=C(30, 30, 40), boots=C(30, 24, 20)),
    "rider":    dict(main=C(36, 36, 40), sleeve=C(36, 36, 40), pants=C(200, 190, 160), boots=C(20, 16, 14)),
    "farmhand": dict(main=C(140, 120, 90), sleeve=C(140, 120, 90), pants=C(90, 80, 66), boots=SKIN),
    "matkaw":   dict(main=C(100, 92, 80), sleeve=C(100, 92, 80), pants=C(100, 92, 80), boots=C(40, 30, 24)),
})
WALLBLUE = mat_tex("wallblue", 8, 8, None, 0.04, lambda x, y: C(220, 200, 140) if (x % 4 == 1 and y % 4 == 1) else C(40, 70, 110))
WALLCREAM = mat_tex("wallcream", 8, 8, None, 0.03, lambda x, y: C(200, 180, 140) if (x % 4 == 2 and y % 4 == 2) else C(236, 226, 200))
CRACKW = mat_tex("crackw", 16, 16, None, 0.08, lambda x, y: C(70, 60, 50) if (x == y or x == y + 1) and 3 < x < 13 else C(150, 136, 110))
DIRT = mat_tex("dirt", 16, 16, None, 0.15, lambda x, y: random.choice([C(96, 74, 50), C(82, 62, 42), C(110, 88, 60)]))
HAY = mat_tex("hay", 16, 16, None, 0.12, lambda x, y: C(214, 184, 96) if (x + y) % 3 else C(180, 150, 70))
ROSE = mat_tex("rose", 8, 8, None, 0.1, lambda x, y: C(210, 30, 60) if random.random() < 0.35 else C(50, 110, 40))
CREAM = mat_flat("cream", C(244, 238, 222))
BRASS = mat_flat("brass", C(210, 160, 60), 0.08)
CLOTHW = mat_flat("clothw", C(246, 244, 238))
QCOL = mat_emit("qmark", (1.0, 0.85, 0.25), 4.0)

_light_preset0 = light_preset
def light_preset(mode):
    if mode == "day":
        sky((0.32, 0.52, 0.92), (0.86, 0.9, 0.98), (0.3, 0.28, 0.26), 1.0)
        sun(4.6, (1.0, 0.94, 0.82), 48, -40)
    else:
        _light_preset0(mode)

# ===================================================================== small helpers
def say_q(name, c, f0, cam_xy, f1=None, txt="?", col=(1.0, 0.85, 0.25), z=3.55, size=0.5):
    p = c.root.location
    return title_text(name, txt, (p.x, p.y, z), size, col, f0, cam_xy, f1)

def think(name, txt, loc, f0, cam_xy, f1=None, col=(1.0, 1.0, 1.0), size=0.3):
    return title_text(name, txt, loc, size, col, f0, cam_xy, f1)

def bread_in_hand(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_bread", [((-0.12, -0.2, -0.82), (0.12, 0.0, -0.66))], mat_flat("breadc", C(196, 140, 80)), a)

def sack_on_back(c):
    return mesh_obj(c.name + "_sack", [((-0.28, 0.14, 0.95), (0.28, 0.5, 1.5))], mat_flat("sackc", C(170, 150, 110)), c.root)

def crop_in_hand(c, arm="R"):
    """the riding crop (szpicruta)"""
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_crop", [((-0.02, -0.02, -1.45), (0.02, 0.02, -0.62), 0), ((-0.035, -0.035, -0.74), (0.035, 0.035, -0.62), 1),
                                       ((-0.04, -0.01, -1.55), (0.04, 0.01, -1.45), 0)], [BLACK, mat_flat("cropgrip", C(110, 60, 30))], a)

def ring_obj(name, loc, f0):
    r = mesh_obj(name, [((-0.12, -0.02, -0.12), (0.12, 0.02, -0.08)), ((-0.12, -0.02, 0.08), (0.12, 0.02, 0.12)),
                        ((-0.12, -0.02, -0.12), (-0.08, 0.02, 0.12)), ((0.08, -0.02, -0.12), (0.12, 0.02, 0.12)),
                        ((-0.05, -0.03, 0.12), (0.05, 0.03, 0.2))], GOLD, None, loc)
    pop(r, f0)
    for f in range(f0, N + 1, 6):
        r.rotation_euler.z = (f - f0) * 0.08; r.keyframe_insert("rotation_euler", index=2, frame=f)
    return r

def candle_lit(name, x, y, z=0.0, energy=40):
    mesh_obj(name, [((x - 0.06, y - 0.06, z), (x + 0.06, y + 0.06, z + 0.3), 0), ((x - 0.025, y - 0.025, z + 0.3), (x + 0.025, y + 0.025, z + 0.38), 1)],
             [mat_flat("candlew", C(240, 230, 210)), FIRE_Y])
    L = point((x, y, z + 0.5), energy, (1, 0.7, 0.35), 0.1)
    for f in range(1, N + 1, 3):
        L.data.energy = energy * random.uniform(0.75, 1.2); L.data.keyframe_insert("energy", frame=f)
    return L

def mini(c, root, lx, lz=0.0, s=0.55, rz=0.0, ly=-0.12):
    c.root.parent = root; c.root.location = (lx, ly, lz); c.root.scale = (s, s, s); c.root.rotation_euler.z = rz
    if c.tag:
        hide(c.tag, [(1, True)])
    return c

def scoreboard_pole(*a, **k):
    pass

# ===================================================================== new sets
def baku_home(ox=0, oy=0, worn=False, night=False):
    """the Baryka flat in Baku: arched windows onto the Caspian, carpets, samovar, divan, family portrait"""
    lroom(ox, oy, 11, 9, 4.4, CRACKW if worn else WALLBLUE, PARQUET, back_window=False, lights=not worn)
    for wx in (-3.0, 0.0, 3.0):     # arched windows in the back wall with the sea behind
        b = [((ox + wx - 0.9, oy + 4.45, 0.9), (ox + wx + 0.9, oy + 4.55, 1.0)), ((ox + wx - 0.9, oy + 4.45, 0.9), (ox + wx - 0.8, oy + 4.55, 3.2)),
             ((ox + wx + 0.8, oy + 4.45, 0.9), (ox + wx + 0.9, oy + 4.55, 3.2)), ((ox + wx - 0.8, oy + 4.45, 3.2), (ox + wx - 0.5, oy + 4.55, 3.5)),
             ((ox + wx + 0.5, oy + 4.45, 3.2), (ox + wx + 0.8, oy + 4.55, 3.5)), ((ox + wx - 0.5, oy + 4.45, 3.5), (ox + wx + 0.5, oy + 4.55, 3.7)),
             ((ox + wx - 0.04, oy + 4.45, 1.0), (ox + wx + 0.04, oy + 4.55, 3.6))]
        mesh_obj(f"bkwin{wx}", b, CREAM)
        mesh_obj(f"bkglass{wx}", [((ox + wx - 0.8, oy + 4.52, 1.0), (ox + wx + 0.8, oy + 4.54, 3.5))],
                 mat_emit("bkskyw", (0.25, 0.3, 0.5) if night else (0.75, 0.85, 1.0), 1.2 if not night else 0.6))
    mesh_obj("bk_rug", [((ox - 3.2, oy - 2.0, 0.0), (ox + 3.2, oy + 2.6, 0.03))], RUG)
    mesh_obj("bk_divan", [((ox - 4.9, oy - 1.6, 0), (ox - 3.9, oy + 2.4, 0.5), 0), ((ox - 5.2, oy - 1.6, 0.5), (ox - 4.9, oy + 2.4, 1.2), 0),
                          ((ox - 4.85, oy - 1.2, 0.5), (ox - 4.2, oy - 0.4, 0.8), 1), ((ox - 4.85, oy + 1.2, 0.5), (ox - 4.2, oy + 2.0, 0.8), 2)],
             [mat_flat("divan", C(150, 40, 50)), GOLD, mat_flat("cushb", C(40, 90, 150))])
    mesh_obj("bk_table", [((ox + 1.6, oy + 0.6, 0.7), (ox + 3.4, oy + 1.8, 0.8), 0), ((ox + 2.4, oy + 1.1, 0), (ox + 2.6, oy + 1.3, 0.7), 0),
                          ((ox + 1.5, oy + 0.5, 0.8), (ox + 3.5, oy + 1.9, 0.82), 1)], [WOOD, CLOTHW])
    if not worn:
        # brass samovar, fruit bowl, tea glasses
        mesh_obj("samovar", [((ox + 2.3, oy + 1.0, 0.82), (ox + 2.7, oy + 1.4, 1.3)), ((ox + 2.35, oy + 1.05, 1.3), (ox + 2.65, oy + 1.35, 1.45)),
                             ((ox + 2.42, oy + 1.12, 1.45), (ox + 2.58, oy + 1.28, 1.55)), ((ox + 2.15, oy + 1.15, 1.05), (ox + 2.3, oy + 1.25, 1.1))], BRASS)
        mesh_obj("fruit", [((ox + 1.8 + i * 0.12, oy + 1.4, 0.82), (ox + 1.9 + i * 0.12, oy + 1.5, 0.92)) for i in range(4)], mat_flat("pomeg", C(190, 40, 50)))
        mesh_obj("bk_portrait", [((ox + 3.2, oy + 4.4, 1.6), (ox + 4.8, oy + 4.48, 3.0), 0), ((ox + 3.35, oy + 4.38, 1.75), (ox + 4.65, oy + 4.4, 2.85), 1)],
                 [GILT, mat_flat("portr", C(70, 60, 50))])
        chandelier(ox, oy + 0.5, 3.8)
        mesh_obj("bk_plants", [((ox + x - 0.3, oy - 3.8, 0), (ox + x + 0.3, oy - 3.2, 0.6), 0) for x in (-4.6, 4.6)] +
                 [((ox + x - 0.5, oy - 4.0, 0.6), (ox + x + 0.5, oy - 3.0, 1.7), 1) for x in (-4.6, 4.6)], [mat_flat("potc2", C(160, 80, 50)), PALM])
    else:
        mesh_obj("bk_bucket", [((ox + 3.6, oy - 1.0, 0), (ox + 4.0, oy - 0.6, 0.45))], IRONB)
        mesh_obj("bk_broken", [((ox - 1.5, oy + 2.2, 0), (ox - 0.7, oy + 2.6, 0.12)), ((ox + 0.4, oy - 1.4, 0), (ox + 0.9, oy - 1.1, 0.1))], RUBBLE)
        point((ox + 2.5, oy + 1.2, 1.4), 60, (1, 0.6, 0.3), 0.1)
        candle_lit("bk_candle", ox + 2.5, oy + 1.2, 0.82, 35)
        point((ox - 1.0, oy - 2.5, 3.4), 520, (1.0, 0.72, 0.45), 1.5)          # warm fill so faces read
        point((ox - 2.0, oy + 3.6, 3.0), 260, (0.55, 0.65, 1.0), 1.5)          # cold moonlight from the windows
    # the sea outside the windows
    mesh_obj("bk_sea", [((ox - 40, oy + 12, -2), (ox + 40, oy + 60, -1.6))], WATER)

def grave(x, y, name="grave", fresh=True):
    mesh_obj(name + "_mound", [((x - 0.6, y - 1.1, 0), (x + 0.6, y + 1.1, 0.3)), ((x - 0.45, y - 0.95, 0.3), (x + 0.45, y + 0.95, 0.42))], DIRT if fresh else GRASS)
    mesh_obj(name + "_cross", [((x - 0.07, y + 1.05, 0), (x + 0.07, y + 1.2, 1.6)), ((x - 0.42, y + 1.05, 1.15), (x + 0.42, y + 1.2, 1.28))], WOOD)
    mesh_obj(name + "_fl", [((x - 0.3 + i * 0.15, y - 0.4 + (i % 2) * 0.3, 0.42), (x - 0.22 + i * 0.15, y - 0.32 + (i % 2) * 0.3, 0.52)) for i in range(5)],
             mat_flat("gflower", C(240, 240, 250)))
    candle_lit(name + "_c", x + 0.35, y + 1.0, 0.0, 30)

def cemetery(ox=0, oy=0, mode="dusk"):
    light_preset(mode)
    ground("cemg", MUDGRASS, 120, ox, oy, -0.01)
    random.seed(41)
    for i in range(18):
        gx, gy = ox + random.choice([-1, 1]) * random.uniform(2.5, 14), oy + random.uniform(-4, 18)
        mesh_obj(f"oldcross{i}", [((gx - 0.06, gy - 0.06, 0), (gx + 0.06, gy + 0.06, 1.3)), ((gx - 0.35, gy - 0.06, 0.9), (gx + 0.35, gy + 0.06, 1.0))],
                 random.choice([WOOD, STONE, IRONB]))
    for i in range(6):
        pbare_tree(ox + random.uniform(-18, 18), oy + random.uniform(10, 26), random.randint(5, 7), name=f"cemtree{i}")
    mesh_obj("cemwall", [((ox - 20, oy + 24, 0), (ox + 20, oy + 24.6, 1.6))], STONE)
    random.seed()

def locomotive(name, x, y, rz=0.0, z=0.0):
    """a black steam engine pointing +X (local), red wheels and cow-catcher, brass bands, lit lamp"""
    r = root_at(name, (x, y, z), rz)
    blk = mat_flat("locob", C(26, 26, 30)); redw = mat_flat("locored", C(170, 30, 30))
    mesh_obj(name + "_boiler", [((-2.0, -0.85, 1.1), (3.2, 0.85, 2.7)), ((-3.6, -1.2, 0.9), (-1.8, 1.2, 3.6)), ((-3.8, -1.35, 3.6), (-1.6, 1.35, 3.8)),
                                ((2.2, -0.25, 2.7), (2.7, 0.25, 4.0)), ((2.05, -0.38, 4.0), (2.85, 0.38, 4.3)), ((0.4, -0.3, 2.7), (0.9, 0.3, 3.2)),
                                ((-4.0, -1.0, 0.6), (3.8, 1.0, 1.1))], blk, r)
    mesh_obj(name + "_bands", [((xb, -0.88, 1.08), (xb + 0.12, 0.88, 2.72)) for xb in (-1.0, 0.6, 2.2)] + [((3.2, -0.5, 1.5), (3.3, 0.5, 2.3))], BRASS, r)
    mesh_obj(name + "_wheels", [((wx - 0.5, sy * 1.0 - 0.1, 0.0), (wx + 0.5, sy * 1.0 + 0.1, 1.0)) for wx in (-2.6, -0.9, 0.8, 2.4) for sy in (-1, 1)] +
             [((3.8, -0.9, 0.1), (4.4, 0.9, 0.6))], redw, r)
    mesh_obj(name + "_lamp", [((3.25, -0.2, 2.3), (3.45, 0.2, 2.6))], mat_emit("locolamp", (1.0, 0.85, 0.5), 6), r)
    mesh_obj(name + "_cabwin", [((-3.62, sy * 1.21 - 0.01, 2.5), (-2.0, sy * 1.21 + 0.01, 3.3)) for sy in (-1, 1)], mat_emit("cabglow", (1.0, 0.6, 0.3), 1.5), r)
    return r

def carriage(name, x, y, rz=0.0, z=0.0, col=C(60, 90, 60)):
    r = root_at(name, (x, y, z), rz)
    body = mat_flat(name + "_c", col)
    mesh_obj(name + "_body", [((-3.6, -1.2, 0.8), (3.6, 1.2, 3.0)), ((-3.8, -1.35, 3.0), (3.8, 1.35, 3.25)), ((-3.9, -0.3, 0.9), (3.9, 0.3, 1.1))], body, r)
    mesh_obj(name + "_win", [((wx - 0.45, sy * 1.21 - 0.01, 1.8), (wx + 0.45, sy * 1.21 + 0.01, 2.6)) for wx in (-2.6, -1.3, 0.0, 1.3, 2.6) for sy in (-1, 1)],
             mat_emit("carwin", (1.0, 0.8, 0.5), 1.3), r)
    mesh_obj(name + "_wh", [((wx - 0.4, sy * 1.0 - 0.1, 0.0), (wx + 0.4, sy * 1.0 + 0.1, 0.8)) for wx in (-2.6, 2.6) for sy in (-1, 1)], BLACK, r)
    return r

def train(name, x, y, f0, f1, x1, n_cars=3, rz=0.0):
    """engine + carriages moving from x to x1 (along local X); returns the root"""
    tr = root_at(name, (x, y, 0), rz)
    e = locomotive(name + "_loco", 0, 0); e.parent = tr
    for i in range(n_cars):
        c = carriage(f"{name}_car{i}", -8.2 - i * 7.9, 0, col=random.choice([C(60, 90, 60), C(120, 40, 40), C(60, 70, 110)])); c.parent = tr
    locs(tr, [(f0, (x, y, 0)), (f1, (x1, y, 0))])
    return tr

def smoke_trail(name, tr_root, f0, f1, every=5, local=(2.45, 0, 4.4)):
    k = 0
    for f in range(f0, f1, every):
        scn.frame_set(f)
        p = tr_root.matrix_world @ Vector(local)
        puff(f"{name}{k}", tuple(p), f, n=1, size=0.9, rise=2.6, life=45); k += 1
    scn.frame_set(1)

def study(ox=0, oy=0):
    """Szymon Gajowiec's study: books, desk with a green lamp, map of Poland, flag, armchairs"""
    lroom(ox, oy, 10, 8, 4.2, WALLGREEN, PARQUET, back_window=True, lights=True)
    bookshelf(ox - 3.4, oy + 3.6, 2.8); bookshelf(ox + 3.4, oy + 3.6, 2.8)
    mesh_obj("desk", [((ox - 1.4, oy + 1.4, 0.75), (ox + 1.4, oy + 2.3, 0.85), 0), ((ox - 1.35, oy + 1.45, 0), (ox - 0.7, oy + 2.25, 0.75), 0),
                      ((ox + 0.7, oy + 1.45, 0), (ox + 1.35, oy + 2.25, 0.75), 0), ((ox - 0.6, oy + 1.6, 0.85), (ox - 0.1, oy + 1.9, 0.88), 1),
                      ((ox + 0.3, oy + 1.5, 0.85), (ox + 0.9, oy + 1.9, 0.87), 1)], [WOOD, PAPER])
    mesh_obj("lampg", [((ox + 1.0, oy + 2.0, 0.85), (ox + 1.1, oy + 2.1, 1.3), 0), ((ox + 0.85, oy + 1.85, 1.3), (ox + 1.25, oy + 2.25, 1.45), 1)],
             [BRASS, mat_emit("lampgreen", (0.3, 0.9, 0.4), 2.0)])
    point((ox + 1.05, oy + 2.05, 1.2), 50, (1, 0.9, 0.6), 0.1)
    # map of Poland on the back wall
    mesh_obj("map_frame", [((ox - 1.6, oy + 3.92, 1.7), (ox + 1.6, oy + 3.98, 3.7))], WOOD)
    mesh_obj("map_paper", [((ox - 1.45, oy + 3.9, 1.85), (ox + 1.45, oy + 3.92, 3.55))], mat_flat("mappaper", C(236, 222, 186)))
    mp = [((-0.9, 0, -0.5), (0.9, 0, 0.5)), ((-0.6, 0, 0.5), (0.7, 0, 0.75)), ((-1.1, 0, -0.2), (-0.9, 0, 0.3)), ((0.9, 0, -0.4), (1.15, 0, 0.35)), ((-0.4, 0, -0.75), (0.5, 0, -0.5))]
    mesh_obj("map_pl", [((ox + a[0], oy + 3.885, 2.7 + a[2]), (ox + b[0], oy + 3.895, 2.7 + b[2])) for a, b in mp], mat_flat("mappl", C(200, 70, 70)))
    text3d("map_t", "POLSKA", (ox, oy + 3.87, 2.62), 0.2, mat_flat("mapink", C(250, 245, 230)))
    pflag(ox + 4.3, oy + 2.6, 3.2, PLF, name="studyflag", rot=math.pi)
    for i, (x, rz) in enumerate(((ox - 2.6, -0.4), (ox + 2.6, 0.4))):
        chair(f"arm{i}", x, oy - 0.4, rz)

def salon(ox=0, oy=0):
    """the Nawłoć salon: cream walls, two chandeliers, piano, a long feast table with candles, ancestors on the walls"""
    lroom(ox, oy, 16, 11, 5.0, WALLCREAM, PARQUET, back_window=True, lights=True)
    chandelier(ox - 3.5, oy + 0.5, 4.3); chandelier(ox + 3.5, oy + 0.5, 4.3)
    mesh_obj("sal_table", [((ox - 5.5, oy + 2.4, 0.8), (ox + 5.5, oy + 3.6, 0.9), 0), ((ox - 5.6, oy + 2.3, 0.9), (ox + 5.6, oy + 3.7, 0.94), 1)] +
             [((ox + x - 0.1, oy + 2.5, 0), (ox + x + 0.1, oy + 3.5, 0.8), 0) for x in (-5.2, 0, 5.2)], [WOOD, CLOTHW])
    food = []
    for x in np.arange(ox - 5.0, ox + 5.1, 1.25):
        food += [((x - 0.25, oy + 2.75, 0.94), (x + 0.25, oy + 3.25, 1.1), 0), ((x + 0.35, oy + 2.6, 0.94), (x + 0.45, oy + 2.7, 1.2), 1),
                 ((x - 0.05, oy + 3.4, 0.94), (x + 0.05, oy + 3.5, 1.3), 2)]
    mesh_obj("sal_food", food, [mat_flat("roast2", C(160, 90, 40)), mat_flat("wine", C(120, 20, 40)), CANDLE])
    for x in np.arange(ox - 5.0, ox + 5.1, 2.5):
        point((x, oy + 3.0, 1.6), 50, (1, 0.75, 0.45), 0.2)
    grand_piano("sal_piano", ox + 6.0, oy - 2.6, 0.0, -2.4)
    for i, x in enumerate((ox - 6, ox - 2, ox + 2, ox + 6)):
        mesh_obj(f"sal_anc{i}", [((x - 0.7, oy + 5.4, 2.2), (x + 0.7, oy + 5.48, 4.0), 0), ((x - 0.55, oy + 5.38, 2.35), (x + 0.55, oy + 5.4, 3.85), 1)],
                 [GILT, mat_flat(f"salp{i}", random.choice([C(120, 40, 40), C(60, 50, 40), C(40, 60, 90), C(90, 70, 40)]))])
    mesh_obj("sal_rug", [((ox - 4, oy - 4.0, 0), (ox + 4, oy + 1.4, 0.03))], RUG)

def gazebo(x, y, name="gaz"):
    """white rose pergola in the park"""
    p = [((x + sx * 1.6 - 0.1, y + sy * 1.6 - 0.1, 0), (x + sx * 1.6 + 0.1, y + sy * 1.6 + 0.1, 2.6)) for sx in (-1, 1) for sy in (-1, 1)]
    p += [((x - 1.8, y + sy * 1.6 - 0.1, 2.6), (x + 1.8, y + sy * 1.6 + 0.1, 2.75)) for sy in (-1, 1)]
    p += [((x + sx * 1.6 - 0.1, y - 1.8, 2.75), (x + sx * 1.6 + 0.1, y + 1.8, 2.9)) for sx in (-1, 1)]
    p += [((x - 1.7, y + k * 0.5 - 0.04, 2.9), (x + 1.7, y + k * 0.5 + 0.04, 2.98)) for k in range(-3, 4)]
    mesh_obj(name, p, WHITE)
    mesh_obj(name + "_roses", [((x + sx * 1.6 - 0.25, y + sy * 1.6 - 0.25, 0.2 + k * 0.6), (x + sx * 1.6 + 0.25, y + sy * 1.6 + 0.25, 0.65 + k * 0.6))
                               for sx in (-1, 1) for sy in (-1, 1) for k in range(4)] +
             [((x - 1.8 + k * 0.6, y - 1.85, 2.6), (x - 1.4 + k * 0.6, y + 1.85, 3.05)) for k in range(0, 7, 2)], ROSE)
    mesh_obj(name + "_bench", [((x - 1.0, y + 0.9, 0.45), (x + 1.0, y + 1.3, 0.55)), ((x - 1.0, y + 1.25, 0.55), (x + 1.0, y + 1.35, 1.1)),
                               ((x - 0.95, y + 0.95, 0), (x - 0.85, y + 1.25, 0.45)), ((x + 0.85, y + 0.95, 0), (x + 0.95, y + 1.25, 0.45))], WHITE)

def chapel(x, y, name="chapel"):
    """small white manor church with a bell tower, front door towards -Y"""
    mesh_obj(name + "_body", [{"lo": (x - 4, y, 0), "hi": (x + 4, y + 12, 6), "tile": 1}, {"lo": (x - 1.8, y - 2.5, 0), "hi": (x + 1.8, y, 12), "tile": 1}], WHITEWALL)
    mesh_obj(name + "_roof", [{"lo": (x - 4.4 + k * 0.55, y - 0.2, 6 + k * 0.5), "hi": (x + 4.4 - k * 0.55, y + 12.2, 6.5 + k * 0.5), "tile": 1} for k in range(7)], ROOF)
    mesh_obj(name + "_spire", [((x - 2.0 + k * 0.35, y - 2.7 + k * 0.35, 12 + k * 0.8), (x + 2.0 - k * 0.35, y + 0.2 - k * 0.35, 12.8 + k * 0.8)) for k in range(5)] +
             [((x - 0.08, y - 1.3, 16), (x + 0.08, y - 1.1, 17.6)), ((x - 0.4, y - 1.3, 16.9), (x + 0.4, y - 1.1, 17.05))], COPPERD)
    mesh_obj(name + "_door", [((x - 0.8, y - 2.55, 0), (x + 0.8, y - 2.5, 2.8))], mat_flat("chdoor", C(90, 56, 30)))
    mesh_obj(name + "_rose", [((x - 0.6, y - 2.55, 7.2), (x + 0.6, y - 2.5, 8.4))], mat_flat("chrosew", C(120, 150, 230), emit=1.2))
    mesh_obj(name + "_steps", [((x - 1.6 - k * 0.3, y - 3.0 - k * 0.4, 0), (x + 1.6 + k * 0.3, y - 2.5, 0.3 - k * 0.1)) for k in range(3)], STONEW)

def well_sweep(x, y, name="zuraw"):
    """Polish well with a sweep (żuraw)"""
    mesh_obj(name, [((x - 0.6, y - 0.6, 0), (x + 0.6, y + 0.6, 0.8)), ((x + 1.6, y - 0.1, 0), (x + 1.8, y + 0.1, 3.2)),
                    ((x - 1.2, y - 0.06, 3.6), (x + 4.4, y + 0.06, 3.72)), ((x - 0.03, y - 0.03, 1.0), (x + 0.03, y + 0.03, 3.6)),
                    ((x - 0.2, y - 0.2, 0.8), (x + 0.2, y + 0.2, 1.1))], [WOOD])

def czworak(x, y, name="czw", w=14.0):
    """long workers' barrack (czworak): low walls, thatch, four doors, tiny windows"""
    mesh_obj(name + "_w", [{"lo": (x - w / 2, y, 0), "hi": (x + w / 2, y + 5, 2.4), "tile": 1}], mat_tex("czwall", 16, 16, None, 0.12,
             lambda u, v: C(190, 180, 160) if random.random() > 0.2 else C(150, 140, 120)))
    mesh_obj(name + "_r", [{"lo": (x - w / 2 - 0.4 + k * 0.05, y - 0.5 + k * 0.45, 2.4 + k * 0.42), "hi": (x + w / 2 + 0.4 - k * 0.05, y + 5.5 - k * 0.45, 2.82 + k * 0.42), "tile": 1}
                           for k in range(6)], THATCH)
    det = []
    for k in range(4):
        dx = x - w / 2 + w / 8 + k * w / 4
        det += [((dx - 0.45, y - 0.05, 0), (dx + 0.45, y + 0.01, 1.8), 0), ((dx + 0.9, y - 0.05, 1.0), (dx + 1.4, y + 0.01, 1.5), 1)]
    mesh_obj(name + "_d", det, [mat_flat("czdoor", C(70, 50, 34)), mat_emit("czwin", (1.0, 0.7, 0.35), 0.8)])

def folwark(ox=0, oy=0, mode="dusk"):
    """Chłodek: a muddy yard, czworaki, barns, haystacks, a well sweep, a manager's house in the distance"""
    light_preset(mode)
    ground("folg", MUD, 160, ox, oy + 30, -0.01)
    mesh_obj("fol_puddles", [((ox + random.uniform(-10, 10) - 0.9, oy + random.uniform(-4, 14) - 0.5, 0.0), (ox + random.uniform(-10, 10) + 0.9, oy + random.uniform(-4, 14) + 0.5, 0.012))
                             for _ in range(14)], PUDDLE)
    czworak(ox - 9, oy + 8, "czwA"); czworak(ox + 9, oy + 9, "czwB")
    czworak(ox - 11, oy + 20, "czwC", 16); czworak(ox + 12, oy + 22, "czwD", 16)
    mesh_obj("barn", [{"lo": (ox - 6, oy + 30, 0), "hi": (ox + 6, oy + 38, 5), "tile": 1}], PLANK)
    mesh_obj("barnroof", [{"lo": (ox - 6.4 + k * 0.1, oy + 29.6 + k * 0.6, 5 + k * 0.6), "hi": (ox + 6.4 - k * 0.1, oy + 38.4 - k * 0.6, 5.6 + k * 0.6), "tile": 1} for k in range(7)], THATCH)
    mesh_obj("hay", [((ox + hx - 1.2, oy + hy - 1.2, k * 0.6), (ox + hx + 1.2 - k * 0.25, oy + hy + 1.2 - k * 0.25, 0.6 + k * 0.6)) for hx, hy in ((-16, 2), (15, 3), (-4, 26), (5, 27)) for k in range(4)], HAY)
    well_sweep(ox + 2.5, oy + 4.5)
    mesh_obj("fol_fence", [((ox + x - 0.06, oy - 6, 0), (ox + x + 0.06, oy - 5.9, 1.0)) for x in range(-20, 21, 2)] + [((ox - 20, oy - 6, 0.7), (ox + 20, oy - 5.95, 0.76))], WOOD)
    # the manager's manor far behind, warm windows
    mesh_obj("fol_manor", [{"lo": (ox - 5, oy + 70, 0), "hi": (ox + 5, oy + 76, 6), "tile": 1}], WHITEWALL)
    mesh_obj("fol_manorroof", [{"lo": (ox - 5.3 + k * 0.3, oy + 69.7 + k * 0.5, 6 + k * 0.5), "hi": (ox + 5.3 - k * 0.3, oy + 76.3 - k * 0.5, 6.5 + k * 0.5), "tile": 1} for k in range(5)], SHINGLE)
    mesh_obj("fol_manorwin", [((ox + wx - 0.4, oy + 69.95, 2), (ox + wx + 0.4, oy + 70, 3.5)) for wx in (-3.5, -1.5, 1.5, 3.5)], mat_emit("manorwin", (1.0, 0.8, 0.4), 3))
    for i in range(6):
        pbare_tree(ox + random.choice([-1, 1]) * random.uniform(20, 30), oy + random.uniform(0, 40), random.randint(5, 7), name=f"foltree{i}")
    forest([(int(ox + random.uniform(-60, 60)), int(oy + random.uniform(80, 110)), random.randint(5, 8)) for _ in range(40)])

def scales(x, y, z=0.0, name="scales", f0=1, tilt=0.35):
    """a big balance: a pile of gold on the left (rich) outweighs a crust of bread on the right (poor)"""
    r = root_at(name, (x, y, z), 0)
    mesh_obj(name + "_post", [((-0.12, -0.12, 0), (0.12, 0.12, 2.6)), ((-0.6, -0.4, 0), (0.6, 0.4, 0.2))], BRASS, r)
    beam_ = root_at(name + "_beam", (0, 0, 2.6), 0); beam_.parent = r
    mesh_obj(name + "_bar", [((-1.6, -0.06, -0.06), (1.6, 0.06, 0.06))], BRASS, beam_)
    pans = []
    for sx in (-1, 1):
        pr = root_at(f"{name}_pan{sx}", (sx * 1.5, 0, 0), 0); pr.parent = beam_
        mesh_obj(f"{name}_str{sx}", [((-0.02, -0.02, -1.2), (0.02, 0.02, 0))], BRASS, pr)
        mesh_obj(f"{name}_dish{sx}", [((-0.55, -0.55, -1.3), (0.55, 0.55, -1.2))], BRASS, pr)
        pans.append(pr)
    mesh_obj(name + "_gold", [((-0.4 + (i % 4) * 0.2, -0.3 + (i // 4 % 3) * 0.2, -1.2 + (i // 12) * 0.12), (-0.24 + (i % 4) * 0.2, -0.14 + (i // 4 % 3) * 0.2, -1.1 + (i // 12) * 0.12))
                              for i in range(36)], GOLD, pans[0])
    mesh_obj(name + "_crust", [((-0.12, -0.08, -1.2), (0.12, 0.08, -1.12))], mat_flat("crust", C(170, 120, 70)), pans[1])
    beam_.rotation_euler.y = 0; beam_.keyframe_insert("rotation_euler", index=1, frame=max(1, f0))
    beam_.rotation_euler.y = -tilt; beam_.keyframe_insert("rotation_euler", index=1, frame=f0 + 20)
    for p in pans:      # pans stay level
        p.rotation_euler.y = 0; p.keyframe_insert("rotation_euler", index=1, frame=max(1, f0))
        p.rotation_euler.y = tilt; p.keyframe_insert("rotation_euler", index=1, frame=f0 + 20)
    return r

def cordon(x, y0, y1, face_to, n=10, name="kordon"):
    """a line of soldiers with rifles standing across the street"""
    out = []
    for i in range(n):
        s = psoldier(100 + i)
        yy = y0 + (y1 - y0) * i / max(1, n - 1)
        place(s, (x, yy), face_to); idle(s, 1, N, amp=0.02)
        arm_fwd(s.armR, [(1, 0.6)])
        out.append(s)
    return out

# ===================================================================== cast (new looks for the long edition)
def cezary(name="Cezary", young=False, outfit="greysuit", soldier=False, armband=False):
    c = make_char(name, "khaki" if soldier else ("boysuit" if young and outfit == "greysuit" else outfit), (0, 0, 0), 0,
                  hair=C(60, 40, 26), eye=C(60, 110, 190), tag="Cezary")
    if soldier:
        cap(c, C(100, 100, 66))
    if armband:
        armband_red(c)
    if young:
        c.root.scale = (0.82, 0.82, 0.82)
        if c.tag:
            c.tag.location.z = 3.0
    return c

def seweryn(name="Seweryn", worn=False, soldier=False):
    c = make_char(name, "rags" if worn else ("uniform" if soldier else "richsuit"), (0, 0, 0), 0, hair=C(150, 150, 150) if worn else C(80, 60, 40),
                  eye=C(70, 90, 120), beard=C(150, 150, 150) if worn else C(80, 60, 40), tag="Seweryn")
    if soldier:
        cap(c, C(70, 80, 60))
    return c

def jadwiga(name="Jadwiga", worn=False):
    c = make_char(name, "matkaw" if worn else "gown", (0, 0, 0), 0, hair=C(70, 46, 30), eye=C(70, 110, 80), long_hair=True, tag="Jadwiga")
    long_skirt(c, C(100, 92, 80) if worn else C(196, 168, 222))
    hair_long(c, C(70, 46, 30), 0.55)
    return c

def gajowiec(name="Gajowiec"):
    c = make_char(name, "suit", (0, 0, 0), 0, hair=C(200, 200, 200), eye=C(80, 80, 80), glasses=True, beard=C(200, 200, 200), tag="Gajowiec")
    return c

def hipolit(name="Hipolit", soldier=False):
    c = make_char(name, "khaki" if soldier else "lightsuit", (0, 0, 0), 0, hair=C(210, 170, 90), eye=C(70, 120, 200), tag="Hipolit")
    mustache(c, C(210, 170, 90))
    if soldier:
        cap(c, C(100, 100, 66))
    return c

def karolina(name="Karolina"):
    c = make_char(name, "whitedress", (0, 0, 0), 0, hair=C(232, 204, 130), eye=C(70, 120, 200), long_hair=True, tag="Karolina")
    long_skirt(c, C(245, 245, 240)); hair_long(c, C(232, 204, 130), 0.7)
    return c

def laura(name="Laura"):
    c = make_char(name, "lauragown", (0, 0, 0), 0, hair=C(40, 28, 22), eye=C(60, 60, 60), long_hair=True, tag="Laura")
    long_skirt(c, C(120, 40, 110)); hair_long(c, C(40, 28, 22), 0.6); lips(c)
    return c

def wanda(name="Wanda"):
    c = make_char(name, "wandadress", (0, 0, 0), 0, hair=C(20, 18, 18), eye=C(60, 60, 60), long_hair=True, tag="Wanda")
    long_skirt(c, C(40, 40, 50)); hair_long(c, C(20, 18, 18), 0.5)
    return c

def barwicki(name="Barwicki"):
    c = make_char(name, "rider", (0, 0, 0), 0, hair=C(30, 26, 22), eye=C(60, 60, 60), tag="Barwicki")
    mustache(c, C(30, 26, 22))
    return c

def farmhand(i):
    c = make_char(f"Parobek{i}", "farmhand", (0, 0, 0), 0, hair=random.choice([C(90, 70, 50), C(60, 40, 26), C(170, 160, 150)]), sleepy=True)
    return c

def peasant_w(i):
    c = make_char(f"Chlopka{i}", "matkaw", (0, 0, 0), 0, hair=C(90, 70, 50), long_hair=True)
    long_skirt(c, C(110, 90, 70)); return c

def guest(i):
    if i % 2:
        c = make_char(f"Gosc{i}", random.choice(["suit", "richsuit", "lightsuit"]), (0, 0, 0), 0,
                      hair=random.choice([C(60, 40, 26), C(150, 150, 150), C(200, 160, 90)]), beard=random.choice([None, C(120, 100, 80)]))
    else:
        c = make_char(f"Gosc{i}", random.choice(["gown", "dress"]), (0, 0, 0), 0, hair=random.choice([C(60, 40, 26), C(200, 160, 90), C(30, 24, 20)]), long_hair=True)
        long_skirt(c, random.choice([C(196, 168, 222), C(150, 190, 230), C(230, 200, 160)]))
    return c
