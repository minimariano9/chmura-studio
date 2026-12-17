"""'Lalka' blocky animation - builds and renders one shot (uses blocky_lib.py from the Wesele project).
  & "E:\\blender.exe" --background --python lalka_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python lalka_shots.py -- --shot 3                (whole shot)
"""
import os
exec(open(os.path.join(KIT, "blocky_lib.py"), encoding="utf-8-sig").read())

SH = TL["shots"][SHOT - 1]
PHR = SH.get("phrases") or [[SH["voice_start"], SH["voice_start"] + SH["voice_len"]]]
def PF(k):          # first frame of phrase k (speech between pauses) inside this shot
    return round((PHR[min(k, len(PHR) - 1)][0] - SH["start"]) * FPS) + 1

# ===================================================================== materials
COBBLE = mat_tex("cobble", 16, 16, None, 0.12, lambda x, y: C(70, 68, 66) if (x + (4 if (y // 4) % 2 else 0)) % 8 == 0 or y % 4 == 0 else C(128, 124, 116))
SLAB = mat_tex("slab", 16, 16, None, 0.06, lambda x, y: C(110, 108, 104) if x % 16 == 0 or y % 16 == 0 else C(170, 166, 158))
PARQUET = mat_tex("parquet", 16, 16, None, 0.08, lambda x, y: C(150, 96, 52) if ((x // 4) + (y // 8)) % 2 else C(118, 72, 38))
WALLPAPER = mat_tex("wallpaper", 8, 8, None, 0.04, lambda x, y: C(200, 170, 80) if (x % 4 == 1 and y % 4 == 1) else C(120, 30, 40))
WALLGREEN = mat_tex("wallgreen", 8, 8, None, 0.04, lambda x, y: C(210, 190, 120) if (x % 4 == 2 and y % 4 == 2) else C(40, 80, 60))
STONE = mat_tex("stone", 16, 16, None, 0.1, lambda x, y: C(80, 80, 84) if y % 4 == 0 or (x + (4 if (y // 4) % 2 else 0)) % 8 == 0 else C(140, 138, 132))
GRAVEL = mat_tex("gravel", 16, 16, None, 0.25, lambda x, y: C(110, 104, 96))
BLACK = mat_flat("black", C(25, 25, 28))
WHITE = mat_flat("white", C(240, 240, 236))
RED = mat_flat("red", C(170, 30, 40))
PAPER = mat_flat("paper", C(245, 240, 225), 0.02)
CANDLE = mat_flat("candle", C(255, 214, 140), 0.05, emit=6.0)
GLASS_LIT = mat_flat("glasslit", C(255, 200, 120), 0.08, emit=2.5)
GLASS_DARK = mat_flat("glassdark", C(40, 52, 70), 0.05)
PLASTERS = [mat_tex(f"plaster{i}", 8, 8, c, 0.05) for i, c in enumerate(
    [C(232, 214, 170), C(226, 190, 110), C(214, 164, 140), C(176, 186, 190), C(200, 200, 180)])]
TRIM = mat_flat("trim", C(236, 232, 220))
ROOF = mat_flat("roof", C(120, 70, 50), 0.1)
HEART = mat_flat("heart", C(255, 80, 130), 0.05, emit=2.0)
HEART_G = mat_flat("heartg", C(120, 110, 115), 0.05)

def text3d(name, body, loc, size=0.4, mat=None, rot=(math.pi / 2, 0, 0), parent=None):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.font = FONT; cu.size = size
    cu.align_x, cu.align_y = "CENTER", "CENTER"
    ob = link(bpy.data.objects.new(name, cu)); ob.data.materials.append(mat or mat_emit("txtw", (1, 1, 1), 1.0))
    ob.location = loc; ob.rotation_euler = rot
    if parent:
        ob.parent = parent
    return ob

# ===================================================================== outfits + accessories
OUTFITS.update({
    "gown":      dict(main=C(196, 168, 222), sleeve=C(196, 168, 222), pants=C(196, 168, 222), boots=C(240, 240, 240)),
    "greysuit":  dict(main=C(104, 104, 112), sleeve=C(104, 104, 112), pants=C(84, 84, 92), boots=C(25, 25, 25)),
    "lightsuit": dict(main=C(176, 150, 110), sleeve=C(176, 150, 110), pants=C(150, 128, 92), boots=C(50, 36, 28)),
    "richsuit":  dict(main=C(100, 30, 44), sleeve=C(100, 30, 44), pants=C(40, 30, 34), boots=C(20, 20, 20)),
    "uniform":   dict(main=C(40, 60, 110), sleeve=C(40, 60, 110), pants=C(30, 40, 80), boots=C(20, 20, 20)),
    "habit":     dict(main=C(24, 24, 28), sleeve=C(24, 24, 28), pants=C(24, 24, 28), boots=C(20, 20, 20)),
})

def top_hat(c):
    return mesh_obj(c.name + "_tophat", [((-0.36, -0.36, 0.48), (0.36, 0.36, 0.53), 0), ((-0.25, -0.25, 0.5), (0.25, 0.25, 0.98), 0),
                                        ((-0.26, -0.26, 0.55), (0.26, 0.26, 0.62), 1)], [BLACK, RED if c.name != "Wokulski" else mat_flat("band", C(60, 60, 64))], c.head)

def cap(c, col=C(30, 40, 80)):
    return mesh_obj(c.name + "_cap", [((-0.28, -0.28, 0.46), (0.28, 0.28, 0.66), 0), ((-0.26, -0.48, 0.46), (0.26, -0.28, 0.5), 1)],
                    [mat_flat(c.name + "_capc", col), BLACK], c.head)

def long_skirt(c, col):
    return mesh_obj(c.name + "_lskirt", [((-0.38, -0.3, 0.0), (0.38, 0.3, 0.86))], mat_tex(c.name + "_lsk", 8, 8, col, 0.06), c.root)

def bun(c, col):
    return mesh_obj(c.name + "_bun", [((-0.14, 0.12, 0.42), (0.14, 0.36, 0.66))], mat_flat(c.name + "_bunc", col), c.head)

def veil(c):
    w = mat_flat("wimple", C(245, 245, 245))
    return mesh_obj(c.name + "_veil", [((-0.3, -0.3, 0.44), (0.3, 0.31, 0.6), 0), ((-0.3, 0.22, -0.75), (0.3, 0.32, 0.6), 0),
                                       ((-0.31, -0.27, -0.2), (-0.25, 0.3, 0.6), 0), ((0.25, -0.27, -0.2), (0.31, 0.3, 0.6), 0),
                                       ((-0.27, -0.28, 0.38), (0.27, -0.25, 0.46), 1), ((-0.27, -0.28, -0.14), (0.27, -0.25, 0.06), 1)],
                    [BLACK, w], c.head)

def heart_obj(name, parent=None, loc=(0, 0, 0), mat=HEART, half=None):
    rows = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]
    boxes = []
    for r, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "1" and (half is None or (half == "L" and x <= 3) or (half == "R" and x >= 3)):
                boxes.append(((x * 0.1 - 0.35, -0.05, 0.5 - r * 0.1), (x * 0.1 - 0.25, 0.05, 0.6 - r * 0.1)))
    return mesh_obj(name, boxes, mat, parent, loc)

def pop_heart(name, parent, f_in, z=2.9, f_out=None):
    h = heart_obj(name, parent, (0, 0, z))
    for f, s in ((1, 0.0), (f_in, 0.0), (f_in + 6, 1.25), (f_in + 10, 1.0)):
        h.scale = (s, s, s); h.keyframe_insert("scale", frame=f)
    f = f_in + 10
    while f < N:
        h.scale = (1.1,) * 3; h.keyframe_insert("scale", frame=f + 7)
        h.scale = (1.0,) * 3; h.keyframe_insert("scale", frame=f + 14)
        f += 14
    if f_out:
        hide(h, [(1, False), (f_out, True)])
    con = h.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_NEGATIVE_Y"; con.up_axis = "UP_Z"
    return h

def gold_bag(name, parent=None, loc=(0, 0, 0)):
    return mesh_obj(name, [((-0.16, -0.16, 0), (0.16, 0.16, 0.3), 0), ((-0.06, -0.06, 0.3), (0.06, 0.06, 0.38), 1),
                           ((-0.09, -0.17, 0.08), (0.09, -0.16, 0.22), 2)],
                    [mat_flat("sack", C(170, 140, 90), 0.1), mat_flat("tie", C(120, 40, 40)), GOLD], parent, loc)

def pistol(name, parent, loc=(0, -0.05, -0.62)):
    return mesh_obj(name, [((-0.04, -0.4, -0.05), (0.04, 0.0, 0.03), 0), ((-0.05, -0.02, -0.15), (0.05, 0.08, 0.03), 1)],
                    [STEEL, WOOD], parent, loc)

# ===================================================================== cast
def wokulski(pos, rot=0, hat=True, **k):
    c = make_char("Wokulski", "suit", pos, rot, hair=C(46, 36, 28), eye=C(70, 90, 120), beard=C(46, 36, 28), tag="Wokulski", tag_z=3.15, **k)
    if hat:
        top_hat(c)
    return c
def izabela(pos, rot=0, nun=False, **k):
    if nun:
        c = make_char("Izabela", "habit", pos, rot, hair=C(24, 24, 28), eye=C(70, 120, 200), tag="Izabela", tag_z=2.85, **k)
        veil(c); long_skirt(c, C(24, 24, 28)); return c
    c = make_char("Izabela", "gown", pos, rot, hair=C(232, 200, 120), eye=C(70, 120, 200), long_hair=False, tag="Izabela", tag_z=2.85, **k)
    bun(c, C(232, 200, 120)); long_skirt(c, C(196, 168, 222))
    return c
def lecki(pos, rot=0, **k):
    return make_char("Lecki", "greysuit", pos, rot, hair=C(225, 225, 225), eye=C(90, 90, 110), beard=C(225, 225, 225), tag="Łęcki", **k)
def krzeszowski(pos, rot=0, **k):
    c = make_char("Krzeszowski", "suit", pos, rot, hair=C(150, 70, 40), eye=C(60, 60, 60), beard=C(150, 70, 40), tag="Krzeszowski", tag_z=3.15, **k)
    top_hat(c); return c
def helena(pos, rot=0, **k):
    return make_char("Helena", "dress", pos, rot, hair=C(60, 36, 24), eye=C(60, 110, 70), long_hair=True, tag="Helena", **k)
def geist(pos, rot=0, **k):
    return make_char("Geist", "white", pos, rot, hair=C(240, 240, 240), eye=C(60, 60, 60), glasses=True, tag="Geist", **k)
def starski(pos, rot=0, **k):
    return make_char("Starski", "lightsuit", pos, rot, hair=C(30, 25, 20), eye=C(60, 90, 140), grin=True, tag="Starski", **k)
def marszalek(pos, rot=0, **k):
    return make_char("Marszalek", "richsuit", pos, rot, hair=C(240, 240, 240), eye=C(90, 90, 90), bald=True,
                     beard=C(240, 240, 240), tag="Marszałek", **k)
def wysocki(pos, rot=0, **k):
    c = make_char("Wysocki", "uniform", pos, rot, hair=C(70, 50, 30), eye=C(70, 70, 70), beard=C(70, 50, 30), tag="Wysocki", tag_z=2.75, **k)
    cap(c); return c
def rzecki(pos, rot=0, **k):
    return make_char("Rzecki", "greysuit", pos, rot, hair=C(200, 200, 200), eye=C(80, 80, 80), glasses=True, tag="Rzecki", **k)
def teacher(pos, rot=0, **k):
    return make_char("Nauczyciel", "lightsuit", pos, rot, hair=C(200, 110, 50), eye=C(60, 100, 160), glasses=True, tag="Nauczyciel", **k)
def townsperson(i, pos, rot=0, **k):
    if random.random() < 0.4:
        c = make_char(f"Pani{i}", "dress", pos, rot, hair=random.choice([C(60, 36, 24), C(150, 100, 50), C(30, 24, 20)]), long_hair=True, **k)
        return c
    c = make_char(f"Pan{i}", random.choice(["suit", "greysuit", "lightsuit"]), pos, rot,
                  hair=random.choice([C(60, 40, 26), C(30, 24, 20), C(140, 100, 60)]),
                  beard=random.choice([None, C(60, 40, 26)]), hat=random.choice([None, "kapelusz"]), **k)
    if random.random() < 0.35:
        top_hat(c)
    return c

# ===================================================================== sets
def warsaw_street(mode="dusk", ox=0, oy=0, length=70):
    light_preset(mode)
    ground("cobble", COBBLE, 80, ox, oy)
    mesh_obj("sidewalks", [{"lo": (ox - length, oy + 4.5, 0), "hi": (ox + length, oy + 7, 0.15), "tile": 1},
                           {"lo": (ox - length, oy - 7, 0), "hi": (ox + length, oy - 4.5, 0.15), "tile": 1}], SLAB)
    random.seed(99)
    for side in (1, -1):
        x = ox - length
        while x < ox + length:
            w = random.choice([6, 7, 8]); fl = random.choice([3, 4, 4, 5]); h = fl * 3 + 0.6
            y0 = oy + 7 if side > 0 else oy - 15; y1 = oy + 15 if side > 0 else oy - 7
            fy = y0 if side > 0 else y1                    # facade plane
            pm = random.choice(PLASTERS)
            mesh_obj("kam", [{"lo": (x, y0, 0), "hi": (x + w - 0.1, y1, h), "tile": 1}], pm)
            trim = [((x - 0.05, fy - 0.2 * side, 3 * k - 0.15), (x + w - 0.05, fy + 0.0 * side + 0.001, 3 * k + 0.1)) for k in range(1, fl + 1)]
            trim += [((x - 0.1, fy - 0.35 * side, h - 0.1), (x + w, fy + 0.001, h + 0.35))]
            mesh_obj("cornice", [(tuple(min(a, b) for a, b in zip(lo, hi)), tuple(max(a, b) for a, b in zip(lo, hi))) for lo, hi in trim], TRIM)
            wins_lit, wins_dark = [], []
            for k in range(1, fl):
                for wx in np.arange(x + 1.0, x + w - 1.0, 1.8):
                    z0 = 3 * k + 0.6
                    b = ((wx, fy - 0.06 * side, z0), (wx + 0.8, fy - 0.01 * side, z0 + 1.6))
                    b = (tuple(min(a, c) for a, c in zip(*b)), tuple(max(a, c) for a, c in zip(*b)))
                    (wins_lit if random.random() < (0.45 if mode != "day" else 0.1) else wins_dark).append(b)
            if wins_lit:
                mesh_obj("winl", wins_lit, GLASS_LIT)
            if wins_dark:
                mesh_obj("wind", wins_dark, GLASS_DARK)
            shop = ((x + 1, fy - 0.06 * side, 0.4), (x + w - 1.2, fy - 0.01 * side, 2.4))
            shop = (tuple(min(a, c) for a, c in zip(*shop)), tuple(max(a, c) for a, c in zip(*shop)))
            mesh_obj("shopwin", [shop], GLASS_LIT if random.random() < 0.6 else GLASS_DARK)
            mesh_obj("roof", [{"lo": (x, y0 + 0.5, h), "hi": (x + w - 0.1, y1 - 0.5, h + 1.2), "tile": 1},
                              {"lo": (x + w * 0.3, (y0 + y1) / 2, h), "hi": (x + w * 0.3 + 0.6, (y0 + y1) / 2 + 0.6, h + 2.4), "tile": 1}], ROOF)
            x += w
    # gas lamps
    for side in (1, -1):
        for lx in range(int(ox - length) + 4, int(ox + length), 9):
            ly = oy + 4.9 * side
            mesh_obj("lamp", [((lx - 0.08, ly - 0.08, 0), (lx + 0.08, ly + 0.08, 3.4), 0), ((lx - 0.22, ly - 0.22, 3.4), (lx + 0.22, ly + 0.22, 3.85), 1),
                              ((lx - 0.26, ly - 0.26, 3.85), (lx + 0.26, ly + 0.26, 3.95), 0)], [BLACK, CANDLE])
            if abs(lx - ox) < 30:
                point((lx, ly - 0.4 * side, 3.5), 70 if mode != "day" else 10, (1.0, 0.75, 0.45), 0.3)
    # Wokulski's shop sign (planted)
    text3d("shopsign", "WOKULSKI", (ox + 2.5, oy + 6.75, 2.9), 0.55, mat_emit("signtxt", (1.0, 0.85, 0.4), 1.5))
    mesh_obj("signbg", [((ox + 0.3, oy + 6.8, 2.55), (ox + 4.7, oy + 6.95, 3.25))], BLACK)

def room(ox=0, oy=0, w=12, d=10, h=4.5, wall=WALLPAPER, floor=PARQUET, back_window=True, lights=True):
    mesh_obj("floor", [{"lo": (ox - w / 2, oy - d / 2, -0.3), "hi": (ox + w / 2, oy + d / 2, 0), "tile": 1}], floor)
    mesh_obj("walls", [{"lo": (ox - w / 2, oy + d / 2, 0), "hi": (ox + w / 2, oy + d / 2 + 0.3, h), "tile": 1},
                       {"lo": (ox - w / 2 - 0.3, oy - d / 2, 0), "hi": (ox - w / 2, oy + d / 2, h), "tile": 1},
                       {"lo": (ox + w / 2, oy - d / 2, 0), "hi": (ox + w / 2 + 0.3, oy + d / 2, h), "tile": 1}], wall)
    mesh_obj("ceil", [{"lo": (ox - w / 2 - 0.3, oy - d / 2, h), "hi": (ox + w / 2 + 0.3, oy + d / 2 + 0.3, h + 0.3), "tile": 1}], TRIM)
    mesh_obj("skirting", [((ox - w / 2, oy + d / 2 - 0.05, 0), (ox + w / 2, oy + d / 2, 0.3)),
                          ((ox - w / 2, oy + d / 2 - 0.05, h - 0.3), (ox + w / 2, oy + d / 2, h))], mat_flat("gold_trim", C(200, 160, 70)))
    if back_window:
        for wx in (ox - w / 4, ox + w / 4):
            mesh_obj("rwin", [((wx - 0.8, oy + d / 2 - 0.04, 1.0), (wx + 0.8, oy + d / 2 - 0.01, 3.5))], mat_flat("nightglass", C(40, 60, 110), 0.05, emit=0.5))
            mesh_obj("curtain", [((wx - 1.3, oy + d / 2 - 0.12, 0.2), (wx - 0.8, oy + d / 2 - 0.05, 3.9)),
                                 ((wx + 0.8, oy + d / 2 - 0.12, 0.2), (wx + 1.3, oy + d / 2 - 0.05, 3.9))], RED)
    if lights:
        point((ox, oy, h - 0.6), 300, (1, 0.78, 0.5), 1.0)
        point((ox, oy - d / 2 + 1, 2.8), 160, (1, 0.8, 0.6), 1.5)

def chandelier(x, y, z):
    mesh_obj("chand", [((x - 0.6, y - 0.6, z), (x + 0.6, y + 0.6, z + 0.1), 0), ((x - 0.05, y - 0.05, z), (x + 0.05, y + 0.05, z + 1.0), 0)] +
             [((x + dx - 0.05, y + dy - 0.05, z + 0.1), (x + dx + 0.05, y + dy + 0.05, z + 0.3), 1) for dx in (-0.5, 0, 0.5) for dy in (-0.5, 0.5)],
             [GOLD, CANDLE])
    point((x, y, z - 0.2), 220, (1, 0.8, 0.5), 0.6)

def desk(x, y, papers="TESTAMENT"):
    mesh_obj("desk", [((x - 1.2, y - 0.6, 0.85), (x + 1.2, y + 0.6, 0.95)), ((x - 1.1, y - 0.5, 0), (x - 0.9, y + 0.5, 0.85)),
                      ((x + 0.9, y - 0.5, 0), (x + 1.1, y + 0.5, 0.85))], WOOD)
    mesh_obj("paper", [((x - 0.3, y - 0.4, 0.95), (x + 0.3, y + 0.0, 0.96))], PAPER)
    if papers:
        text3d("papertxt", papers, (x, y - 0.2, 0.965), 0.09, mat_flat("ink", C(20, 20, 30)), rot=(0, 0, 0))
    mesh_obj("lampd", [((x + 0.7, y + 0.1, 0.95), (x + 0.9, y + 0.3, 1.35), 0)], [CANDLE])
    point((x + 0.8, y + 0.2, 1.6), 60, (1, 0.75, 0.45), 0.3)

def bookshelf(x, y, w=3):
    boxes = [((x - w / 2, y, 0), (x + w / 2, y + 0.5, 3.2), 0)]
    cols = [C(140, 30, 30), C(30, 70, 120), C(40, 100, 50), C(150, 120, 50), C(90, 50, 30)]
    for r in range(4):
        bx = x - w / 2 + 0.1
        while bx < x + w / 2 - 0.2:
            bw = random.uniform(0.08, 0.16); bh = random.uniform(0.45, 0.65)
            boxes.append(((bx, y - 0.02, 0.2 + r * 0.75), (bx + bw, y + 0.3, 0.2 + r * 0.75 + bh), 1 + random.randrange(5)))
            bx += bw + 0.01
    mesh_obj("shelf", boxes, [WOOD] + [mat_flat(f"book{i}", c) for i, c in enumerate(cols)])

def tracks(y=0, length=200, oz=0):
    mesh_obj("ballast", [{"lo": (-length, y - 1.6, oz - 0.3), "hi": (length, y + 1.6, oz + 0.12), "tile": 1}], GRAVEL)
    mesh_obj("sleepers", [((x - 0.2, y - 1.2, oz + 0.12), (x + 0.2, y + 1.2, oz + 0.22)) for x in np.arange(-length, length, 0.9)], WOOD)
    mesh_obj("rails", [((-length, y - 0.78, oz + 0.22), (length, y - 0.68, oz + 0.38)), ((-length, y + 0.68, oz + 0.22), (length, y + 0.78, oz + 0.38))], STEEL)

def train(name, pos, cars=2):
    root = link(bpy.data.objects.new(name, None)); root.location = pos
    body = mat_flat("loco", C(30, 32, 36)); redw = mat_flat("redwheel", C(150, 30, 30)); green = mat_flat("carriage", C(40, 90, 60))
    mesh_obj(name + "_loco", [((-3.2, -0.9, 0.9), (1.5, 0.9, 2.6), 0), ((1.5, -1.1, 0.9), (3.5, 1.1, 3.4), 0), ((1.4, -1.15, 3.4), (3.7, 1.15, 3.6), 0),
                              ((-2.6, -0.2, 2.6), (-2.0, 0.2, 3.8), 0), ((-2.8, -0.35, 3.8), (-1.8, 0.35, 4.1), 0),
                              ((-3.4, -0.6, 1.6), (-3.2, 0.6, 2.2), 2)] +
             [((x - 0.6, sy * 0.95 - 0.1, 0.25), (x + 0.6, sy * 0.95 + 0.1, 1.45), 1) for x in (-2.0, 0.0, 2.2) for sy in (-1, 1)],
             [body, redw, mat_flat("headlamp", C(255, 240, 180), emit=6)], root)
    for i in range(cars):
        cx = 5.0 + i * 8.2
        mesh_obj(f"{name}_car{i}", [((cx, -1.2, 0.8), (cx + 7.6, 1.2, 3.4), 0), ((cx - 0.1, -1.3, 3.4), (cx + 7.7, 1.3, 3.6), 3)] +
                 [((cx + 0.6 + 1.8 * k, -1.21, 1.9), (cx + 1.6 + 1.8 * k, 1.21, 2.9), 1) for k in range(4)] +
                 [((x - 0.45, sy * 1.0 - 0.1, 0.3), (x + 0.45, sy * 1.0 + 0.1, 1.0), 2) for x in (cx + 1.2, cx + 6.4) for sy in (-1, 1)],
                 [green, GLASS_LIT, BLACK, mat_flat("carroof", C(70, 70, 70))], root)
    puffs = []
    for i in range(6):
        p = mesh_obj(f"{name}_steam{i}", [((-0.5, -0.5, -0.5), (0.5, 0.5, 0.5))], mat_emit("steam", (0.92, 0.92, 0.95), 0.9, alpha=0.6), root, (-2.3, 0, 4.3))
        puffs.append(p)
    return root, puffs

def steam(puffs, f0, f1):
    for i, p in enumerate(puffs):
        f = f0 + i * 6
        while f < f1:
            p.location = (-2.3, 0, 4.3); p.scale = (0.4,) * 3; p.keyframe_insert("location", frame=f); p.keyframe_insert("scale", frame=f)
            p.location = (-1.0, random.uniform(-0.6, 0.6), 7.0); p.scale = (1.6,) * 3
            p.keyframe_insert("location", frame=f + 35); p.keyframe_insert("scale", frame=f + 35)
            f += 36

def carriage_cart(name, pos, gold=True):
    root = link(bpy.data.objects.new(name, None)); root.location = pos
    boxes = [((-1.8, -0.8, 0.6), (0.8, 0.8, 1.2), 0)]
    boxes += [((x - 0.45, y - 0.08, 0.05), (x + 0.45, y + 0.08, 0.95), 1) for x in (-1.3, 0.3) for y in (-0.88, 0.88)]
    if gold:
        for i in range(40):
            gx, gy = random.uniform(-1.6, 0.6), random.uniform(-0.6, 0.6)
            gz = 1.2 + 0.9 * (1 - (abs(gx + 0.5) / 1.2) ** 2) * random.random()
            boxes.append(((gx - 0.18, gy - 0.12, gz), (gx + 0.18, gy + 0.12, gz + 0.16), 2))
    mesh_obj(name + "_cart", boxes, [WOOD, BLACK, GOLD], root)
    return root

def phrase_cuts(segs):
    """segs: list of (cam_start, aim_start, cam_end, aim_end) per phrase -> hard cuts at phrase starts"""
    out = []
    for k, (c0, a0, c1, a1) in enumerate(segs):
        fs = 1 if k == 0 else PF(k) - 4
        fe = (PF(k + 1) - 5) if k + 1 < len(segs) else N
        out.append((fs, fe, c0, a0, c1, a1))
    cam_cut(out)

# ===================================================================== shots
def shot1():   # title: Warsaw street at dusk
    warsaw_street("dusk")
    for i in range(8):
        p = townsperson(i, (random.uniform(-14, 10), random.choice([-5.6, 5.6]) + random.uniform(-0.3, 0.3), 0.15), 0)
        d = 1 if random.random() < 0.5 else -1
        p.root.rotation_euler.z = math.pi / 2 * d
        x0 = p.root.location.x
        locs(p.root, [(1, (x0, p.root.location.y, 0.15)), (N, (x0 + 2.6 * d, p.root.location.y, 0.15))])
        walk_cycle(p, 1, N); hide(p.tag, [(1, True)]) if p.tag else None
    cam([(1, (-14, -1.0, 2.2), (6, 4, 3.2)), (N, (-11, -1.0, 2.6), (8, 4, 3.6))])

def shot2():   # 19th-century Warsaw: crane up over the roofs
    warsaw_street("dusk")
    h = horse("Kon", (-12, -1.5, 0), math.pi / 2); gallop(h, 1, N, period=16)
    cc = carriage_cart("dorozka", (-14.4, -1.5, 0), gold=False)
    locs(h.root, [(1, (-12, -1.5, 0)), (N, (-6, -1.5, 0))]); locs(cc, [(1, (-14.4, -1.5, 0)), (N, (-8.4, -1.5, 0))])
    for i in range(6):
        p = townsperson(10 + i, (random.uniform(-12, 4), random.choice([-5.6, 5.6]), 0.15), random.choice([-1.57, 1.57]))
        idle(p, 1, N)
        if p.tag:
            hide(p.tag, [(1, True)])
    cam([(1, (-16, -3.0, 4.0), (0, 2, 3.0)), (N, (-18, -4.0, 17.0), (4, 3, 2.0))])

def shot3():   # Wokulski back from the war with a mountain of gold
    warsaw_street("dusk")
    w = wokulski((-6, 0.0, 0), math.pi / 2)
    h = horse("Kon", (-4.5, 1.8, 0), math.pi / 2)
    cart = carriage_cart("zloto", (-6.9, 1.8, 0))
    gallop(h, 1, N, period=18)
    locs(h.root, [(1, (-4.5, 1.8, 0)), (N, (1.0, 1.8, 0))]); locs(cart, [(1, (-6.9, 1.8, 0)), (N, (-1.4, 1.8, 0))])
    locs(w.root, [(1, (-6.0, 0.0, 0)), (N, (-0.5, 0.0, 0))]); walk_cycle(w, 1, N)
    for i in range(4):
        p = townsperson(20 + i, (random.uniform(-2, 4), 5.4, 0.15), 0)
        p.head_z_locked = True; idle(p, 1, N); rotz(p.head, [(1, 0), (int(N * 0.5), -0.6)])
        if p.tag:
            hide(p.tag, [(1, True)])
    point((-2, -2, 3), 120, (1, 0.85, 0.5), 2)
    cam([(1, (-5.5, -4.3, 2.4), (-4.0, 1.2, 1.7)), (N, (0.0, -4.3, 2.4), (1.0, 1.2, 1.7))])

def shot4():   # he only wants to get close to Izabela
    warsaw_street("dusk")
    w = wokulski((-1.2, 0.6, 0), 0.5)
    iz = izabela((3.6, 1.2, 0), -math.pi / 2)
    locs(iz.root, [(1, (3.6, 1.2, 0)), (N, (1.2, 1.2, 0))]); walk_cycle(iz, 1, N, swing=0.3, arms=False)
    para = mesh_obj("parasol", [((-0.02, -0.02, -0.6), (0.02, 0.02, 0.9), 0), ((-0.6, -0.6, 0.9), (0.6, 0.6, 1.0), 1), ((-0.4, -0.4, 1.0), (0.4, 0.4, 1.08), 1)],
                    [WOOD, mat_flat("parasolc", C(240, 220, 235))], iz.armR, (0, -0.05, -0.6))
    rotx(iz.armR, [(1, 0.6)])
    w.head_z_locked = True; idle(w, 1, N)
    rotz(w.head, [(1, 0), (V(0.2), 0.8), (N, 0.9)])
    pop_heart("heart", w.root, V(0.5))
    cam([(1, (0.7, -4.3, 2.2), (0.7, 0.8, 1.8)), (N, (0.5, -3.8, 2.2), (0.4, 0.8, 1.9))])

def shot5():   # he does everything he can: busy at the shop counter
    room(0, 0, 12, 10, 4.5, WALLGREEN, PLANK, back_window=False)
    bookshelf(-3.5, 4.4, 4); bookshelf(3.5, 4.4, 4)
    mesh_obj("counter", [((-3, 0.6, 0), (3, 1.4, 1.1))], WOOD)
    bags = [gold_bag(f"bag{i}", None, (-2.4 + i * 0.6, 1.0, 1.1)) for i in range(8)]
    w = wokulski((0, 2.3, 0), 0, hat=False)
    r = rzecki((3.6, 1.6, 0), 0.5); idle(r, 1, N)
    f = 1; x = 0
    while f < N:   # hurrying back and forth
        x = -1.6 if x >= 0 else 1.6
        locs(w.root, [(f, w.root.location.copy()), (f + 14, (x, 2.3, 0))])
        f += 16
    walk_cycle(w, 1, N, period=10)
    nod_talk(r, 1, N)
    cam([(1, (0, -5.0, 2.4), (0, 2, 1.6)), (N, (0, -3.0, 2.2), (0, 2, 1.6))])

def shot6():   # learns English
    room(0, 0, 12, 10, 4.5, WALLGREEN, PLANK)
    mesh_obj("board", [((-2.2, 4.8, 1.2), (2.2, 4.95, 3.4), 0), ((-2.35, 4.78, 1.1), (2.35, 4.97, 1.2), 1)], [mat_flat("chalkboard", C(30, 60, 45)), WOOD])
    chalk = mat_emit("chalk", (0.95, 0.95, 0.95), 1.0)
    text3d("eng", "ENGLISH", (0, 4.75, 2.75), 0.5, chalk); text3d("eng2", "I love you", (0, 4.75, 1.9), 0.32, chalk)
    t = teacher((2.6, 3.3, 0), 0.6); idle(t, 1, N)
    rotx(t.armL, [(1, 0.2), (8, 1.7), (N, 1.7)]); nod_talk(t, 1, N)
    w = wokulski((-0.6, 1.0, 0), 0.25, hat=False); idle(w, 1, N)
    mesh_obj("book", [((-0.25, -0.18, -0.08), (0.25, 0.18, 0.0), 0), ((-0.23, -0.16, 0.0), (0.23, 0.16, 0.03), 1)],
             [mat_flat("bookcov", C(30, 70, 120)), PAPER], w.armR, (0.05, -0.45, -0.6)).rotation_euler.x = 1.2
    rotx(w.armR, [(1, 1.1)]); nod_talk(w, 10, N, speed=9)
    cam([(1, (-1.2, -3.6, 2.2), (0.3, 3.5, 2.0)), (N, (-1.0, -3.0, 2.2), (0.3, 3.5, 2.0))])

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

def ballroom():
    room(0, 0, 16, 12, 5.5, WALLPAPER, PARQUET)
    for x in (-4, 0, 4):
        chandelier(x, 0.5, 4.3)

def shot7():   # same parties as Izabela
    ballroom()
    iz = izabela((0, 0, 0)); st = starski((0, 0, 0))
    couple(iz, st, (0, 1.5), 1.6, 0.025, 1, N)
    others = [(townsperson(30 + i, (0, 0, 0)), townsperson(40 + i, (0, 0, 0))) for i in range(2)]
    for k, (a, b) in enumerate(others):
        couple(a, b, (0, 1.5), 1.6, 0.025, 1, N);
        for c in (a, b):
            if c.tag:
                hide(c.tag, [(1, True)])
    for k, (a, b) in enumerate(others):   # shift phase: re-key positions around the circle
        pass
    w = wokulski((-2.4, -2.2, 0), 2.6, hat=False)
    w.head_z_locked = True; idle(w, 1, N); rotz(w.head, [(1, -0.3), (N, 0.3)])
    mesh_obj("hat_in_hand", [((-0.3, -0.3, 0), (0.3, 0.3, 0.05)), ((-0.22, -0.22, 0.05), (0.22, 0.22, 0.5))], BLACK, w.armR, (0, -0.1, -0.75))
    cam([(1, (-1.2, -5.6, 2.6), (0.3, 1.5, 1.3)), (N, (-0.8, -5.2, 2.6), (0.3, 1.5, 1.3))])

def shot8():   # saves her father from debts
    room(0, 0, 12, 10, 4.5, WALLPAPER, PARQUET)
    mesh_obj("table", [((-1.4, 0.4, 0.85), (1.4, 1.8, 0.95)), ((-1.3, 0.5, 0), (-1.1, 1.7, 0.85)), ((1.1, 0.5, 0), (1.3, 1.7, 0.85))], WOOD)
    papers = [mesh_obj(f"bill{i}", [((-0.3, -0.2, 0), (0.3, 0.2, 0.012))], PAPER, None, (random.uniform(-0.6, 0.6), random.uniform(0.7, 1.5), 0.95 + i * 0.014)) for i in range(26)]
    text3d("dlugi", "DŁUGI", (0.0, 0.6, 1.5), 0.25, mat_flat("redink", C(180, 20, 20)))
    l = lecki((0.2, 2.4, 0), 0); seated(l); idle(l, 1, N)
    w = wokulski((-2.0, 0.2, 0), 0.9); idle(w, 1, N)
    give = V(0.35)
    bags = [gold_bag(f"bag{i}", None, (-0.6 + i * 0.4, 1.0, 0.95)) for i in range(4)]
    for i, b in enumerate(bags):
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=give + i * 4)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=give + i * 4 + 5)
    rotx(w.armR, [(1, 0), (give - 6, 1.2), (give + 18, 1.2), (give + 26, 0)])
    for i, p in enumerate(papers):   # bills fly away
        f0 = give + 10 + i
        p.keyframe_insert("location", frame=f0); p.keyframe_insert("rotation_euler", frame=f0)
        p.location = (p.location.x + random.uniform(-4, 4), p.location.y + random.uniform(1, 4), 4.2)
        p.rotation_euler = (random.uniform(0, 6), random.uniform(0, 6), 0)
        p.keyframe_insert("location", frame=f0 + 24); p.keyframe_insert("rotation_euler", frame=f0 + 24)
    hide(bpy.data.objects["dlugi"], [(1, False), (give + 12, True)])
    rotx(l.armL, [(give + 14, 0), (give + 22, 2.8)]); rotx(l.armR, [(give + 14, 0), (give + 22, 2.8)]); laugh(l, give + 14, N)
    cam([(1, (-0.7, -4.4, 2.6), (-0.6, 1.0, 1.2)), (N, (-0.6, -3.9, 2.5), (-0.6, 1.0, 1.2))])

def shot9():   # duel with Baron Krzeszowski
    light_preset("dawn"); ground("grass", GRASS, 80); mist()
    ring_trees(0, 0, 9, 30, 80); tall_grass(300, (-10, 10, -6, 8))
    w = wokulski((-2.4, 2.0, 0), math.pi / 2); k = krzeszowski((2.4, 2.0, 0), -math.pi / 2)
    for c in (w, k):
        idle(c, 1, N); pistol(c.name + "_pistol", c.armR)
    fire = V(0.55)
    rotx(w.armR, [(1, 0), (V(0.2), 0), (V(0.32), 1.55)]); rotx(k.armR, [(1, 0), (V(0.22), 0), (V(0.34), 1.55)])
    for nm, x in (("flash_w", -1.4), ("flash_k", 1.4)):
        fl = mesh_obj(nm, [((-0.15, -0.15, -0.15), (0.15, 0.15, 0.15))], mat_flat("muzzle", C(255, 220, 120), emit=12), None, (x * 1.05, 1.95, 1.4))
        hide(fl, [(1, True), (fire, False), (fire + 3, True)])
        sm = mesh_obj(nm + "_smoke", [((-0.3, -0.3, -0.3), (0.3, 0.3, 0.3))], mat_emit("smoke", (0.9, 0.9, 0.9), 0.8, alpha=0.5), None, (x * 1.1, 2.0, 1.4))
        sm.scale = (0, 0, 0); sm.keyframe_insert("scale", frame=1); sm.keyframe_insert("scale", frame=fire)
        sm.scale = (2.5, 2.5, 2.5); sm.location.z = 2.2; sm.keyframe_insert("scale", frame=fire + 30); sm.keyframe_insert("location", frame=fire + 30)
    hat = bpy.data.objects["Krzeszowski_tophat"]
    locs(hat, [(fire + 1, hat.location.copy()), (fire + 12, (0.3, 0.2, 1.4)), (fire + 28, (0.6, 0.6, -1.4))])
    roty(k.root, [(fire + 1, 0), (fire + 10, -0.35), (N, -0.25)])
    rotx(k.armL, [(fire + 1, 0), (fire + 8, 2.6)])
    cam([(1, (0, -5.6, 2.0), (0, 2.0, 1.6)), (N, (0, -5.0, 2.0), (0, 2.0, 1.6))])

def portrait(x, y, z, w=1.4, h=1.8):
    face = bpy.data.images.get("Izabela_face")
    pm = mat_img("portrait", face) if face else PAPER
    mesh_obj("frame", [((x - w / 2 - 0.12, y - 0.02, z - 0.12), (x + w / 2 + 0.12, y + 0.08, z + h + 0.12))], GOLD)
    mesh_obj("canvas", [((x - w / 2, y - 0.04, z + 0.4), (x + w / 2, y - 0.02, z + h - 0.1), 0, {"-Y": 0})], pm)
    mesh_obj("canvas_dress", [((x - w / 2, y - 0.04, z), (x + w / 2, y - 0.025, z + 0.4))], mat_flat("pdress", C(196, 168, 222)))

def lab(ox, oy):
    room(ox, oy, 12, 10, 4.5, STONE, STONE, back_window=False, lights=False)
    point((ox, oy, 3.6), 260, (0.7, 0.85, 1.0), 1.5); point((ox, oy - 3, 2.5), 160, (1, 0.85, 0.7), 1.5)
    mesh_obj("labtable", [((ox - 2.5, oy + 1.0, 0.9), (ox + 2.5, oy + 2.2, 1.0)), ((ox - 2.4, oy + 1.1, 0), (ox - 2.2, oy + 2.1, 0.9)),
                          ((ox + 2.2, oy + 1.1, 0), (ox + 2.4, oy + 2.1, 0.9))], WOOD)
    cols = [C(80, 255, 120), C(120, 160, 255), C(255, 120, 200), C(255, 220, 80)]
    mesh_obj("flasks", [((ox - 2.2 + i * 0.55, oy + 1.4, 1.0), (ox - 1.95 + i * 0.55, oy + 1.65, 1.35 + 0.1 * (i % 3)), i % 4) for i in range(9)],
             [mat_flat(f"flask{i}", c, emit=3) for i, c in enumerate(cols)])
    metal = mesh_obj("metal", [((-0.3, -0.3, -0.12), (0.3, 0.3, 0.12))], mat_flat("metal", C(200, 220, 255), emit=2.5), None, (ox + 0.5, oy + 1.6, 1.6))
    for f, z in ((1, 1.6), (40, 1.9), (80, 1.6), (120, 1.9), (160, 1.6), (200, 1.9), (240, 1.6), (280, 1.9)):
        metal.location.z = oy * 0 + z; metal.keyframe_insert("location", index=2, frame=f)
    rotz(metal, [(1, 0), (N, 4.0)])
    point((ox + 0.5, oy + 1.4, 1.8), 80, (0.6, 0.8, 1.0), 0.3)

def shot10():  # so in love he rejects Helena and Geist's invention
    random.seed(5)
    cut_c = PF(1) + round(0.49 * (PHR[1][1] - PHR[1][0]) * FPS)   # 'i pracę nad wynalazkiem' (no pause in the voice)
    ballroom()                                    # A: staring at her portrait
    iz_tmp = izabela((50, 50, 0)); hide(iz_tmp.root, [(1, True)])
    for ob in [o for o in bpy.data.objects if o.name.startswith("Izabela") or o.name.startswith("tag_Izabela")]:
        ob.hide_render = True
    portrait(1.0, 5.7, 1.6)
    w = wokulski((0.6, 2.8, 0), math.pi, hat=False); idle(w, 1, N)
    pop_heart("heartA", w.root, 8, f_out=PF(1) - 4)
    # B: Helena offers a rose, he turns away (set at x=40)
    room(40, 0, 12, 10, 4.5, WALLGREEN, PLANK)
    he = helena((40.9, 1.5, 0), -0.9); idle(he, 1, N)
    rose = mesh_obj("rose_h", [((-0.02, -0.02, -0.2), (0.02, 0.02, 0.3), 0), ((-0.08, -0.08, 0.3), (0.08, 0.08, 0.45), 1)],
                    [mat_flat("stem", C(50, 110, 40)), mat_flat("rose", C(200, 30, 60))], he.armR, (0, -0.1, -0.65))
    rotx(he.armR, [(1, 0.3), (PF(1) + 4, 1.3)])
    w2 = wokulski((39.2, 1.3, 0), 0.8, hat=False)
    w2.root.name = "WokulskiB"
    rotz(w2.root, [(PF(1) + 10, 0.8), (PF(1) + 22, -2.0)])
    # C: Geist's lab (set at x=80): Wokulski walks out
    lab(80, 0)
    g = geist((79.0, 2.5, 0), 1.08); idle(g, 1, N); rotx(g.armR, [(1, 1.2)]); nod_talk(g, cut_c, N)
    w3 = wokulski((81.8, 1.0, 0), -2.06)
    cut_c = PF(1) + round(0.49 * (PHR[1][1] - PHR[1][0]) * FPS)   # "i pracę nad wynalazkiem" (no pause in the voice)`n    locs(w3.root, [(cut_c + 10, (81.8, 1.0, 0)), (N, (83.6, -2.2, 0))]); rotz(w3.root, [(cut_c + 4, -2.06), (cut_c + 10, 0.5)])
    walk_cycle(w3, cut_c + 10, N)
    cam_cut([(1, PF(1) - 5, (2.6, -0.8, 2.0), (0.8, 5.5, 2.3), (2.2, 0.2, 2.0), (0.8, 5.5, 2.4)),
             (PF(1) - 4, cut_c - 1, (39.8, -2.6, 2.0), (40.0, 1.4, 1.7), (39.9, -2.1, 2.0), (40.0, 1.4, 1.7)),
             (cut_c, N, (80.4, -3.4, 2.4), (80.6, 1.5, 1.7), (80.6, -3.0, 2.4), (81.6, 0.5, 1.7))])

def shot11():  # old maid: rich old man or Wokulski's proposal
    room(0, 0, 12, 10, 4.5, WALLPAPER, PARQUET)
    mesh_obj("sofa", [((-1.6, 1.8, 0), (1.6, 2.6, 0.55)), ((-1.6, 2.4, 0.55), (1.6, 2.6, 1.3)), ((-1.7, 1.8, 0), (-1.5, 2.6, 0.9)), ((1.5, 1.8, 0), (1.7, 2.6, 0.9))], RED)
    mesh_obj("clock", [((2.6, 4.6, 0), (3.4, 4.9, 2.6), 0), ((2.7, 4.58, 1.7), (3.3, 4.6, 2.3), 1)], [WOOD, PAPER])
    iz = izabela((0, 2.0, 0.0)); seated(iz); idle(iz, 1, N)
    m = marszalek((1.6, 0.6, 0), -2.29); w = wokulski((-1.6, 0.6, 0), 2.29, hat=False)
    for c, k in ((m, 1), (w, 2)):
        c.root.location.z = 0
        hide(c.root, [(1, True), (PF(k) - 4, False)])
        for o in c.root.children_recursive:
            pass
        idle(c, 1, N)
        kx(c.legL, 1, 1.4); kx(c.legR, 1, 0)     # kneeling
        klz(c.root, 1, -0.45)
        ring = mesh_obj(c.name + "_ring", [((-0.08, -0.08, 0), (0.08, 0.08, 0.04), 0), ((-0.05, -0.05, 0.04), (0.05, 0.05, 0.1), 1)],
                        [GOLD, mat_flat("gem", C(160, 220, 255), emit=3)], c.armR, (0, -0.1, -0.7))
        rotx(c.armR, [(PF(k), 0.3), (PF(k) + 10, 1.4)])
    rotz(iz.head, [(PF(1), 0), (PF(1) + 8, 0.6), (PF(2) - 6, 0.6), (PF(2) + 4, -0.5)])
    rotx(iz.head, [(PF(1) + 10, 0), (PF(1) + 16, 0.25), (PF(1) + 26, 0)])
    phrase_cuts([((0, -3.2, 2.3), (0, 2.0, 1.4), (0, -2.6, 2.2), (0, 2.0, 1.4)),
                 ((2.6, -2.0, 1.8), (0.9, 1.4, 1.2), (2.4, -1.6, 1.8), (0.9, 1.4, 1.2)),
                 ((-2.6, -2.0, 1.8), (-0.9, 1.4, 1.2), (-2.4, -1.6, 1.8), (-0.9, 1.4, 1.2))])

def compartment(ox, oy):
    mesh_obj("cfloor", [{"lo": (ox - 2, oy - 2, -0.3), "hi": (ox + 2, oy + 2, 0), "tile": 1}], PLANK)
    mesh_obj("cwalls", [{"lo": (ox - 2.2, oy + 2, 0), "hi": (ox + 2.2, oy + 2.2, 3.2), "tile": 1},
                        {"lo": (ox - 2.2, oy - 2, 0), "hi": (ox - 2, oy + 2, 3.2), "tile": 1},
                        {"lo": (ox - 2.2, oy - 2.2, 3.0), "hi": (ox + 2.2, oy + 2.2, 3.3), "tile": 1}], PLANK)
    # window wall on +X with opening
    mesh_obj("cwin", [((ox + 2, oy - 2, 0), (ox + 2.2, oy + 2, 1.1)), ((ox + 2, oy - 2, 2.5), (ox + 2.2, oy + 2, 3.2)),
                      ((ox + 2, oy - 2, 1.1), (ox + 2.2, oy - 0.8, 2.5)), ((ox + 2, oy + 0.8, 1.1), (ox + 2.2, oy + 2, 2.5))], PLANK)
    mesh_obj("benches", [((ox - 2, oy - 1.9, 0), (ox + 2, oy - 1.1, 0.55)), ((ox - 2, oy - 2, 0.55), (ox + 2, oy - 1.8, 1.6)),
                         ((ox - 2, oy + 1.1, 0), (ox + 2, oy + 1.9, 0.55)), ((ox - 2, oy + 1.8, 0.55), (ox + 2, oy + 2, 1.6))], RED)
    point((ox, oy, 2.8), 90, (1, 0.8, 0.6), 0.8)
    # landscape rushing past outside
    pts = [(int(ox + 10 + random.uniform(0, 10)), int(oy + random.uniform(-30, 30)), random.randint(4, 6)) for _ in range(30)]
    bt, bl = [], []
    for (x, y, h) in pts:
        tree(bt, bl, x, y, h)
    tr = link(bpy.data.objects.new("passing", None))
    for o in (mesh_obj("ptr", [{"lo": a, "hi": b, "tile": 1} for a, b in bt], BARK), mesh_obj("plv", [{"lo": a, "hi": b, "tile": 1} for a, b in bl], LEAF)):
        o.parent = tr
    locs(tr, [(1, (0, 20, 0)), (N, (0, -20, 0))])
    ground("cgrass", GRASS, 60, ox + 30, oy, -0.6)

def shot12():  # on the train he hears Izabela mocking him with Starski
    light_preset("dusk")
    compartment(0, 0)
    w = wokulski((-0.8, -1.4, 0), math.pi, hat=False); seated(w); idle(w, 1, N)
    iz = izabela((-0.6, 1.4, 0), 0); st = starski((0.6, 1.4, 0), 0)
    for c in (iz, st):
        seated(c); idle(c, 1, N)
    h = pop_heart("heartW", w.root, 10, z=2.6, f_out=PF(2) + 20)
    for side, dx in (("L", -0.15), ("R", 0.15)):
        hh = heart_obj("broken" + side, w.root, (dx, 0, 2.6), HEART_G, side)
        hide(hh, [(1, True), (PF(2) + 20, False)])
        locs(hh, [(PF(2) + 20, (dx, 0, 2.6)), (PF(2) + 40, (dx * 4, 0, 1.2))])
        rotz(hh, [(PF(2) + 20, 0)]); roty(hh, [(PF(2) + 20, 0), (PF(2) + 40, 0.8 if side == "R" else -0.8)])
    laugh(iz, PF(2) + 2, N, speed=5); laugh(st, PF(2), N, speed=5)
    rotx(st.armR, [(PF(2), 0), (PF(2) + 8, 1.4)])
    haha = text3d("haha", "HA HA HA", (0, 1.0, 2.55), 0.26, mat_emit("hahat", (1, 1, 0.6), 1.5), rot=(math.pi / 2, 0, 0))
    hide(haha, [(1, True), (PF(2) + 6, False)])
    # exterior train for the middle phrase (far away)
    tracks(80, 200); ground("fgrass", GRASS, 80, 0, 80, -0.01); ring_trees(0, 80, 15, 50, 60)
    tr, puffs = train("train", (-40, 80, 0))
    locs(tr, [(1, (-40, 80, 0)), (N, (10, 80, 0))]); steam(puffs, 1, N)
    TX = lambda f: -40 + 50 * (f - 1) / (N - 1)
    phrase_cuts([((-1.8, 1.0, 1.9), (-0.8, -1.4, 1.5), (-1.6, 0.6, 1.9), (-0.8, -1.4, 1.5)),
                 ((TX(PF(1)) + 4, 68, 2.6), (TX(PF(1)) + 6, 80, 2.2), (TX(PF(2)) + 6, 68, 2.6), (TX(PF(2)) + 6, 80, 2.2)),
                 ((0.0, -0.9, 1.6), (0.0, 1.4, 1.5), (0.0, -0.7, 1.6), (0.0, 1.4, 1.5))])

def shot13():  # lies on the tracks, Wysocki saves him
    light_preset("night"); ground("grass", GRASS, 120); tracks(0, 200)
    ring_trees(0, 0, 12, 50, 80, keep_out=lambda x, y: abs(y) < 4)
    w = wokulski((0, 0, 0.4), 0, hat=False)
    w.root.rotation_euler = (0, math.pi / 2, math.pi / 2); w.root.keyframe_insert("rotation_euler", frame=1)
    w.root.location = (0, 0.9, 0.42); w.root.keyframe_insert("location", frame=1)
    beam = mesh_obj("trainlight", [((-0.4, -0.4, -0.4), (0.4, 0.4, 0.4))], mat_flat("tl", C(255, 240, 200), emit=20), None, (-60, 0, 2.0))
    L = bpy.data.lights.new("tlspot", "SPOT"); L.energy = 4000; L.spot_size = 0.6
    sp = link(bpy.data.objects.new("tlspot", L)); sp.parent = beam; sp.rotation_euler = (0, -math.pi / 2, 0)
    locs(beam, [(1, (-60, 0, 2.0)), (N, (-22, 0, 2.0))])
    ws = wysocki((3.0, -6.0, 0), math.pi * 0.8)
    lamp = mesh_obj("lantern", [((-0.12, -0.12, -0.3), (0.12, 0.12, 0.0))], CANDLE, ws.armL, (0, 0, -0.65))
    point((0, 0, 0), 0, (1, 0.7, 0.4)).parent = lamp
    pc = PF(1)
    locs(ws.root, [(1, (3.0, -6.0, 0)), (pc - 4, (3.0, -6.0, 0)), (pc + 14, (0.4, -1.2, 0)), (N, (0.4, -2.6, 0))])
    walk_cycle(ws, pc - 4, pc + 14, period=8)
    rotx(ws.armR, [(pc + 10, 0), (pc + 16, 1.3)])
    locs(w.root, [(pc + 16, (0, 0.9, 0.42)), (pc + 30, (0.2, -1.6, 0.0)), (N, (0.2, -2.0, 0.0))])
    w.root.keyframe_insert("rotation_euler", frame=pc + 16)
    w.root.rotation_euler = (0, 0, 0.6); w.root.keyframe_insert("rotation_euler", frame=pc + 30)
    point((0, -1, 3), 60, (0.6, 0.7, 1.0), 2)
    phrase_cuts([((4.5, -4.5, 1.2), (0, 0.4, 0.4), (3.5, -3.8, 1.0), (0, 0.4, 0.4)),
                 ((3.0, -6.5, 2.0), (0.6, -0.5, 1.0), (3.0, -6.0, 2.0), (0.6, -1.0, 1.0))])

def shot14():  # testament, gives the money away, leaves
    room(0, 0, 12, 10, 4.5, WALLGREEN, PLANK)
    bookshelf(-3.5, 4.4, 3); desk(0, 1.5)
    w = wokulski((0, 2.7, 0), math.pi, hat=False)
    w.root.rotation_euler.z = 0; seated(w); idle(w, 1, PF(1))
    quill = mesh_obj("quill", [((-0.02, -0.02, -0.3), (0.02, 0.02, 0.2))], PAPER, w.armR, (0, -0.15, -0.6))
    f = 1; s = 1
    while f < PF(1):
        kx(w.armR, f, 1.0 + 0.08 * s); ky(w.armR, f, 0.1 * s); f += 6; s = -s
    r = rzecki((-1.8, 1.2, 0), -1.9); ws = wysocki((1.8, 1.0, 0), 1.9); h = helena((2.4, 0.0, 0), 1.2)
    give = round(PF(0) + (PF(1) - PF(0)) * 0.45)
    for i, c in enumerate((r, ws, h)):
        idle(c, 1, N)
        b = gold_bag(c.name + "_bag", c.armR, (0, -0.1, -0.85)); b.rotation_euler.x = math.pi
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=give + i * 6)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=give + i * 6 + 6)
        rotx(c.armR, [(give + i * 6 - 4, 0), (give + i * 6 + 4, 0.8)])
    laugh(r, give + 10, PF(1) - 4, speed=8)
    # B: leaves Warsaw with a suitcase (street far away)
    warsaw_street("dusk", 0, 100)
    w2 = wokulski((-2, 100, 0), math.pi / 2)
    w2.root.name = "WokulskiB"
    suit = mesh_obj("suitcase", [((-0.1, -0.35, -1.0), (0.1, 0.35, -0.6))], mat_flat("suitc", C(110, 70, 40)), w2.armR)
    locs(w2.root, [(PF(1) - 4, (-2, 100, 0)), (N, (5, 100, 0))]); walk_cycle(w2, PF(1) - 4, N, arms=False)
    phrase_cuts([((0, -4.4, 2.6), (0, 1.4, 1.3), (0, -3.8, 2.5), (0, 1.4, 1.3)),
                 ((-8, 98.6, 1.8), (2, 100, 1.6), (-7, 98.6, 1.9), (6, 100, 1.8))])

def shot15():  # Izabela becomes a nun
    light_preset("interior")
    mesh_obj("cfloor", [{"lo": (-6, -6, -0.3), "hi": (6, 8, 0), "tile": 1}], STONE)
    mesh_obj("cwalls", [{"lo": (-6, 6, 0), "hi": (6, 6.5, 8), "tile": 1}, {"lo": (-6.5, -6, 0), "hi": (-6, 6.5, 8), "tile": 1},
                        {"lo": (6, -6, 0), "hi": (6.5, 6.5, 8), "tile": 1}], STONE)
    for x in (-3.5, 0, 3.5):   # tall arched windows
        mesh_obj("archwin", [((x - 0.7, 5.95, 2.0), (x + 0.7, 6.0, 5.0)), ((x - 0.5, 5.95, 5.0), (x + 0.5, 6.0, 5.4)), ((x - 0.25, 5.95, 5.4), (x + 0.25, 6.0, 5.7))],
                 mat_flat("stained", C(120, 150, 230), 0.25, emit=1.5))
    mesh_obj("candles", [((x - 0.06, 4.5, 1.0), (x + 0.06, 4.62, 1.45)) for x in np.arange(-1.5, 1.6, 0.5)], CANDLE)
    mesh_obj("altar", [((-2, 4.3, 0), (2, 5.0, 1.0))], mat_flat("altarcloth", C(240, 240, 236)))
    point((0, 4.0, 1.8), 120, (1, 0.75, 0.45), 0.8); point((0, 3, 5), 80, (0.6, 0.7, 1.0), 2)
    iz = izabela((0, 2.6, 0), 0, nun=True); idle(iz, 1, N)
    rotx(iz.armL, [(1, 1.3)]); rotx(iz.armR, [(1, 1.3)]); ky(iz.armL, 1, 0.35); ky(iz.armR, 1, -0.35)
    cam([(1, (0.8, -2.4, 2.2), (0, 2.6, 1.9)), (N, (0.4, -1.0, 2.1), (0, 2.6, 2.0))])

def shot16():  # Rzecki dies
    room(0, 0, 12, 10, 4.5, WALLGREEN, PLANK, back_window=False, lights=False)
    bookshelf(-3, 4.4, 4); bookshelf(3, 4.4, 4)
    mesh_obj("counter", [((-2.5, 0.6, 0), (2.5, 1.4, 1.1))], WOOD)
    mesh_obj("chair", [((-0.4, 2.0, 0), (0.4, 2.8, 0.5)), ((-0.4, 2.7, 0.5), (0.4, 2.8, 1.5))], WOOD)
    r = rzecki((0, 2.4, 0), 0); seated(r); r.head_z_locked = True; idle(r, 1, N)
    mesh_obj("lampc", [((0.9, 0.8, 1.1), (1.15, 1.05, 1.5))], CANDLE)
    lp = point((1.0, 0.9, 1.8), 140, (1, 0.72, 0.42), 0.3)
    end = N - 20
    lp.data.keyframe_insert("energy", frame=1); lp.data.keyframe_insert("energy", frame=int(N * 0.5))
    lp.data.energy = 0; lp.data.keyframe_insert("energy", frame=end)
    rotx(r.head, [(1, 0), (int(N * 0.45), 0), (int(N * 0.7), 0.55)]); rotx(r.armL, [(int(N * 0.5), 0.2), (int(N * 0.7), 0.0)])
    roty(r.body, [(int(N * 0.5), 0), (int(N * 0.7), 0.08)])
    point((0, -3, 3), 20, (0.5, 0.6, 0.9), 2)
    cam([(1, (0.4, -2.6, 2.0), (0, 2.4, 1.5)), (N, (0.3, -1.4, 1.8), (0, 2.4, 1.4))])

globals()[f"shot{SHOT}"]()
finish_tags()

# ===================================================================== render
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
