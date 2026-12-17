"""'Skąpiec' blocky animation - old Paris (stone townhouses, mansard roofs, French garden, powdered wigs).
  & "E:\\blender.exe" --background --python skapiec_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python skapiec_shots.py -- --shot 3                (whole shot)
DIRECTION RULES: move()/move_horse() face the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction.
"""
import os
_b = open(os.path.join(KIT, "bovary", "bovary_shots.py"), encoding="utf-8").read()
exec(_b[:_b.rindex("# ===================================================================== shots")])

# ===================================================================== Paris materials
LIMESTONE = mat_tex("limestone", 16, 16, None, 0.05, lambda x, y: C(206, 194, 170) if y % 8 == 0 or (x + (8 if (y // 8) % 2 else 0)) % 16 == 0 else C(232, 222, 198))
SLATE = mat_tex("slate", 8, 8, None, 0.08, lambda x, y: C(80, 92, 110) if y % 2 else C(100, 114, 134))
IRON = mat_flat("iron", C(30, 32, 36))
GRAVEL_W = mat_tex("gravelw", 16, 16, C(226, 218, 200), 0.1)
BOXWOOD = mat_tex("boxwood", 8, 8, None, 0.12, lambda x, y: C(46, 96, 46) if random.random() > 0.25 else C(32, 72, 34))
WATER = mat_flat("water", C(90, 150, 210), 0.1, emit=0.5)
PASTEL = mat_tex("pastelwall", 8, 8, None, 0.03, lambda x, y: C(210, 190, 120) if (x % 4 == 0 and y % 4 == 0) else C(170, 196, 210))
GILT = mat_flat("gilt", C(220, 180, 70), 0.06)

OUTFITS.update({
    "frock_brown": dict(main=C(110, 80, 50), sleeve=C(110, 80, 50), pants=C(80, 60, 40), boots=C(20, 20, 20)),
    "frock_blue":  dict(main=C(60, 90, 160), sleeve=C(60, 90, 160), pants=C(240, 240, 236), boots=C(20, 20, 20)),
    "frock_pink":  dict(main=C(200, 100, 120), sleeve=C(200, 100, 120), pants=C(240, 240, 236), boots=C(20, 20, 20)),
    "frock_purple": dict(main=C(100, 50, 120), sleeve=C(100, 50, 120), pants=C(240, 240, 236), boots=C(20, 20, 20)),
    "frock_black": dict(main=C(30, 30, 34), sleeve=C(30, 30, 34), pants=C(30, 30, 34), boots=C(20, 20, 20)),
    "frock_red":   dict(main=C(160, 30, 40), sleeve=C(160, 30, 40), pants=C(240, 240, 236), boots=C(20, 20, 20)),
    "servant":     dict(main=C(120, 100, 70), sleeve=C(236, 232, 222), pants=C(80, 70, 56), boots=C(40, 30, 24)),
    "stripes":     dict(main=C(236, 232, 222), sleeve=C(236, 232, 222), pants=C(60, 60, 80), boots=C(40, 30, 24)),
    "gown_blue":   dict(main=C(150, 190, 230), sleeve=C(150, 190, 230), pants=C(150, 190, 230), boots=C(240, 240, 240)),
    "gown_plain":  dict(main=C(140, 120, 100), sleeve=C(220, 210, 190), pants=C(140, 120, 100), boots=C(80, 60, 40)),
    "gown_black":  dict(main=C(24, 24, 28), sleeve=C(24, 24, 28), pants=C(24, 24, 28), boots=C(20, 20, 20)),
})

# ===================================================================== costume pieces
def wig(c, col=C(240, 240, 236)):
    m = mat_flat(c.name + "_wig", col)
    b = [((-0.28, -0.24, 0.42), (0.28, 0.3, 0.62)), ((-0.32, -0.1, 0.05), (-0.24, 0.3, 0.45)), ((0.24, -0.1, 0.05), (0.32, 0.3, 0.45)),
         ((-0.36, -0.05, 0.12), (-0.28, 0.15, 0.24)), ((0.28, -0.05, 0.12), (0.36, 0.15, 0.24)), ((-0.08, 0.28, -0.25), (0.08, 0.36, 0.4))]
    mesh_obj(c.name + "_wigm", b, m, c.head)
    mesh_obj(c.name + "_bow", [((-0.12, 0.33, 0.0), (0.12, 0.38, 0.1))], BLACK, c.head)

def tricorn(c, col=C(25, 25, 28)):
    m = mat_flat(c.name + "_tric", col)
    b = [((-0.38, -0.38, 0.58), (0.38, 0.38, 0.64)), ((-0.24, -0.24, 0.6), (0.24, 0.24, 0.82)),
         ((-0.38, -0.4, 0.6), (0.38, -0.32, 0.78)), ((-0.4, -0.3, 0.6), (-0.32, 0.38, 0.78)), ((0.32, -0.3, 0.6), (0.4, 0.38, 0.78)),
         ((-0.39, -0.41, 0.76), (0.39, -0.37, 0.8))]
    mesh_obj(c.name + "_tricorn", b, [m], c.head)

def frock(c, col):
    mesh_obj(c.name + "_frock", [((-0.29, -0.16, 0.28), (0.29, 0.16, 0.8))], mat_flat(c.name + "_frc", col), c.root)
    mesh_obj(c.name + "_jabot", [((-0.08, -0.14, 0.45), (0.08, -0.12, 0.72))], WHITE, c.body)
    mesh_obj(c.name + "_buttons", [((-0.02, -0.135, 0.1 + 0.12 * i), (0.02, -0.125, 0.14 + 0.12 * i)) for i in range(3)], GILT, c.body)

def panier(c, col):
    m = mat_tex(c.name + "_pan", 8, 8, None, 0.04, lambda x, y: tuple(min(1, v * (1.12 if (x + y) % 4 == 0 else 1.0)) for v in col))
    mesh_obj(c.name + "_panier", [((-0.55, -0.36, 0.0), (0.55, 0.36, 0.86)), ((-0.42, -0.3, 0.86), (0.42, 0.3, 0.95))], m, c.root)
    mesh_obj(c.name + "_lace", [((-0.27, -0.14, 0.62), (0.27, -0.12, 0.72))], WHITE, c.body)

def updo(c, col, bow_col=C(230, 120, 150)):
    mesh_obj(c.name + "_updo", [((-0.24, -0.1, 0.46), (0.24, 0.26, 0.78)), ((-0.14, 0.0, 0.78), (0.14, 0.2, 0.92))], mat_flat(c.name + "_hair2", col), c.head)
    mesh_obj(c.name + "_hbow", [((-0.12, 0.2, 0.7), (0.12, 0.28, 0.82))], mat_flat(c.name + "_hb", bow_col), c.head)

def cane(c):
    return mesh_obj(c.name + "_cane", [((-0.03, -0.03, -1.25), (0.03, 0.03, 0.0), 0), ((-0.06, -0.06, 0.0), (0.06, 0.06, 0.1), 1)], [BLACK, GILT], c.armR, (0, -0.1, -0.62))

def casket(name, parent=None, loc=(0, 0, 0), glow=True):
    root = link(bpy.data.objects.new(name, None)); root.location = loc
    if parent:
        root.parent = parent
    mesh_obj(name + "_box", [((-0.3, -0.2, 0.0), (0.3, 0.2, 0.3), 0), ((-0.32, -0.22, 0.3), (0.32, 0.22, 0.38), 0),
                             ((-0.31, -0.21, 0.0), (-0.26, -0.16, 0.38), 1), ((0.26, -0.21, 0.0), (0.31, -0.16, 0.38), 1),
                             ((-0.06, -0.23, 0.18), (0.06, -0.21, 0.3), 1)], [mat_flat("casketw", C(110, 60, 30)), GOLD], root)
    if glow:
        g = point((0, 0, 0), 25, (1, 0.8, 0.3), 0.2); g.parent = root; g.location = (0, 0, 0.6)
    return root

def coins_pile(x, y, z=0, n=24, r=0.5):
    b = [((x + random.uniform(-r, r) - 0.06, y + random.uniform(-r, r) * 0.6 - 0.06, z + 0.03 * i * 0.4), (x + random.uniform(-r, r) * 0 + 0.0, 0, 0)) for i in range(0)]
    boxes = []
    for i in range(n):
        cx, cy = x + random.uniform(-r, r), y + random.uniform(-r * 0.6, r * 0.6)
        h = z + 0.035 * (n - i) / n * 6 * (1 - (abs(cx - x) / r) ** 2) * random.random()
        boxes.append(((cx - 0.07, cy - 0.07, h), (cx + 0.07, cy + 0.07, h + 0.03)))
    return mesh_obj("coins", boxes, GOLD)

def shovel(c):
    return mesh_obj(c.name + "_shovel", [((-0.03, -0.03, -1.1), (0.03, 0.03, 0.3), 0), ((-0.14, -0.03, -1.45), (0.14, 0.03, -1.1), 1)], [WOOD, STEEL], c.armR, (0, -0.1, -0.62))

def thought(c, f0, kind="heart", z=3.2, f1=None):
    """thought bubble above the head with a heart or a casket inside"""
    root = link(bpy.data.objects.new(c.name + "_thought", None)); root.parent = c.root; root.location = (0.5, 0, z)
    cl = mat_flat("bubble", C(250, 250, 250), emit=0.6)
    mesh_obj(c.name + "_bub", [((-0.6, -0.1, -0.35), (0.6, 0.1, 0.45)), ((-0.45, -0.12, -0.45), (0.45, 0.12, 0.55)),
                               ((-0.55, -0.05, -0.75), (-0.4, 0.05, -0.6)), ((-0.65, -0.04, -0.95), (-0.57, 0.04, -0.87))], cl, root)
    if kind == "heart":
        h = heart_obj(c.name + "_thh", root, (0, -0.15, -0.25)); h.scale = (0.9, 0.9, 0.9)
    else:
        casket(c.name + "_thc", root, (0, -0.25, -0.2), glow=False).scale = (1.1, 1.1, 1.1)
    root.scale = (0, 0, 0); root.keyframe_insert("scale", frame=1); root.keyframe_insert("scale", frame=f0)
    root.scale = (1, 1, 1); root.keyframe_insert("scale", frame=f0 + 6)
    if f1:
        root.keyframe_insert("scale", frame=f1); root.scale = (0, 0, 0); root.keyframe_insert("scale", frame=f1 + 5)
    con = root.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_NEGATIVE_Y"; con.up_axis = "UP_Z"
    return root

def float_text(name, txt, loc, size, col, f0=1, f1=None):
    t = text3d(name, txt, loc, size, mat_emit(name + "m", col, 1.8))
    hide(t, [(1, True), (f0, False)] + ([(f1, True)] if f1 else []))
    return t

# ===================================================================== Paris sets
def townhouse(x, y_face, side, w, floors, mat_wall):
    """side +1: building north of the street (facade faces -Y); -1: south (facade faces +Y)"""
    d = 8
    y0, y1 = (y_face, y_face + d) if side > 0 else (y_face - d, y_face)
    h = floors * 3.2 + 0.6
    mesh_obj("th", [{"lo": (x, y0, 0), "hi": (x + w - 0.1, y1, h), "tile": 1}], mat_wall)
    sgn = -side
    def fb(lo, hi):
        return (tuple(min(a, b) for a, b in zip(lo, hi)), tuple(max(a, b) for a, b in zip(lo, hi)))
    trims, wins, rails = [], [], []
    for k in range(1, floors + 1):
        z = 3.2 * k
        trims.append(fb((x - 0.05, y_face, z - 0.12), (x + w - 0.05, y_face + 0.25 * sgn, z + 0.08)))
    trims.append(fb((x - 0.1, y_face, h - 0.1), (x + w, y_face + 0.4 * sgn, h + 0.3)))
    for k in range(floors):
        for wx in np.arange(x + 0.9, x + w - 1.0, 1.7):
            z0 = 3.2 * k + 0.7
            wins.append(fb((wx, y_face, z0), (wx + 0.8, y_face + 0.04 * sgn, z0 + 2.0)))
            trims.append(fb((wx - 0.1, y_face, z0 + 2.0), (wx + 0.9, y_face + 0.12 * sgn, z0 + 2.2)))
            if k >= 1:
                rails.append(fb((wx - 0.15, y_face, z0 - 0.05), (wx + 0.95, y_face + 0.45 * sgn, z0 + 0.05)))
                rails.append(fb((wx - 0.15, y_face + 0.4 * sgn, z0), (wx + 0.95, y_face + 0.45 * sgn, z0 + 0.7)))
    mesh_obj("trims", trims, mat_flat("whitestone", C(244, 238, 222)))
    mesh_obj("wins", wins, GLASS_LIT if random.random() < 0.5 else GLASS_DARK)
    mesh_obj("balconies", rails, IRON)
    # mansard roof: steep slate with dormers
    yy0, yy1 = y0, y1
    mesh_obj("mansard", [{"lo": (x + i * 0.15, yy0 + 0.6 * i, h + 0.3 + i * 0.6), "hi": (x + w - 0.1 - i * 0.15, yy1 - 0.6 * i, h + 0.9 + i * 0.6), "tile": 1} for i in range(4)], SLATE)
    for wx in np.arange(x + 1.2, x + w - 1.2, 2.4):
        yd = y_face + (0.5 if side > 0 else -1.3)
        mesh_obj("dormer", [{"lo": (wx, yd, h + 0.6), "hi": (wx + 1.0, yd + 0.8, h + 2.0), "tile": 1}], LIMESTONE)
        mesh_obj("dwin", [fb((wx + 0.25, yd + (0 if side > 0 else 0.8), h + 0.8), (wx + 0.75, yd + (-0.02 if side > 0 else 0.82), h + 1.7))], GLASS_DARK)
    for cx in (x + 0.8, x + w - 1.4):
        mesh_obj("chimney", [{"lo": (cx, (y0 + y1) / 2, h + 1.5), "hi": (cx + 0.6, (y0 + y1) / 2 + 0.6, h + 3.4), "tile": 1}], LIMESTONE)

def notre_dame(x, y):
    b = [((x - 7, y, 0), (x + 7, y + 6, 16))]
    for tx in (x - 5, x + 5):
        b.append(((tx - 2.2, y - 0.4, 16), (tx + 2.2, y + 4, 24)))
    mesh_obj("nd", [{"lo": a, "hi": c, "tile": 1} for a, c in b], LIMESTONE)
    mesh_obj("nd_rose", [((x - 2, y - 0.05, 9), (x + 2, y, 13))], mat_flat("ndrose", C(120, 90, 200), 0.3, emit=1.2))
    mesh_obj("nd_portals", [((x + dx - 1.2, y - 0.05, 0), (x + dx + 1.2, y, 5)) for dx in (-4.5, 0, 4.5)], BLACK)
    mesh_obj("nd_spire", [((x - 0.3, y + 10, 16), (x + 0.3, y + 10.6, 30))], SLATE)

def paris_street(ox=0, oy=0, mode="dusk", length=50, nd=True):
    light_preset(mode)
    ground("cobble", COBBLE, 80, ox, oy, -0.01)
    mesh_obj("sidewalks", [{"lo": (ox - length, oy + 4.5, -0.3), "hi": (ox + length, oy + 7, 0.12), "tile": 1},
                           {"lo": (ox - length, oy - 7, -0.3), "hi": (ox + length, oy - 4.5, 0.12), "tile": 1}], SLAB)
    random.seed(41)
    for side in (1, -1):
        x = ox - length
        while x < ox + length:
            w = random.choice([7, 8, 9])
            townhouse(x, oy + 7 if side > 0 else oy - 7, side, w, random.choice([3, 4]), LIMESTONE)
            x += w
    for side in (1, -1):
        for lx in range(int(ox - length) + 3, int(ox + length), 8):
            ly = oy + 6.8 * side
            mesh_obj("wlamp", [((lx - 0.05, ly - 0.6 * side - 0.05, 3.0), (lx + 0.05, ly, 3.1), 0),
                               ((lx - 0.2, ly - 0.75 * side - 0.2, 2.6), (lx + 0.2, ly - 0.75 * side + 0.2, 3.0), 1)], [IRON, CANDLE])
            if abs(lx - ox) < 26:
                point((lx, ly - 0.9 * side, 2.7), 50, (1.0, 0.75, 0.45), 0.3)
    if nd:
        notre_dame(ox + 55, oy + 2)

def french_garden(ox=0, oy=0, mode="dusk"):
    light_preset(mode)
    ground("lawn", GRASS, 60, ox, oy, -0.01)
    mesh_obj("paths", [{"lo": (ox - 1.2, oy - 20, -0.3), "hi": (ox + 1.2, oy + 14, 0.03), "tile": 1},
                       {"lo": (ox - 14, oy - 1.2, -0.3), "hi": (ox + 14, oy + 1.2, 0.03), "tile": 1}], GRAVEL_W)
    hedges = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = ox + sx * 2.0, oy + sy * 2.0
            x1, y1 = ox + sx * 11.0, oy + sy * 11.0
            hedges.append({"lo": (min(x0, x1), min(y0, y0 + sy * 0.6), 0), "hi": (max(x0, x1), max(y0, y0 + sy * 0.6), 0.7), "tile": 1})
            hedges.append({"lo": (min(x0, x0 + sx * 0.6), min(y0, y1), 0), "hi": (max(x0, x0 + sx * 0.6), max(y0, y1), 0.7), "tile": 1})
            for k in range(3):
                cx, cy = ox + sx * (4 + 2.5 * k), oy + sy * (4 + 2.5 * k)
                for j, r in enumerate((0.6, 0.45, 0.3, 0.15)):
                    hedges.append({"lo": (cx - r, cy - r, j * 0.5), "hi": (cx + r, cy + r, j * 0.5 + 0.5), "tile": 1})
    mesh_obj("hedges", hedges, BOXWOOD)
    mesh_obj("fountain", [{"lo": (ox - 2.2, oy + 6.8, 0), "hi": (ox + 2.2, oy + 11.2, 0.6), "tile": 1},
                          {"lo": (ox - 0.3, oy + 8.7, 0.6), "hi": (ox + 0.3, oy + 9.3, 1.8), "tile": 1}], LIMESTONE)
    mesh_obj("water", [((ox - 1.9, oy + 7.1, 0.5), (ox + 1.9, oy + 10.9, 0.55)), ((ox - 0.15, oy + 8.85, 1.8), (ox + 0.15, oy + 9.15, 2.6))], WATER)
    townhouse(ox - 12, oy + 16, 1, 24, 3, LIMESTONE)          # the mansion behind the garden

def salon_fr(ox=0, oy=0, lights=True):
    room(ox, oy, 12, 10, 5.0, PASTEL, PARQUET, lights=lights)
    chandelier(ox, oy + 0.5, 4.0)
    for px in (ox - 3, ox + 3):
        mesh_obj("frame", [((px - 0.7, oy + 4.9, 2.0), (px + 0.7, oy + 5.0, 3.6))], GILT)
        mesh_obj("canvasp", [((px - 0.55, oy + 4.88, 2.15), (px + 0.55, oy + 4.9, 3.45))], mat_flat("paint", C(90, 110, 80), 0.2))

def dig_spot(x, y, open_hole=False):
    mesh_obj("mound", [{"lo": (x - 0.6, y - 0.5, 0), "hi": (x + 0.6, y + 0.5, 0.25 if not open_hole else 0.04), "tile": 1}], DIRT)
    if open_hole:
        mesh_obj("hole", [((x - 0.45, y - 0.35, 0.04), (x + 0.45, y + 0.35, 0.05))], BLACK)
        mesh_obj("dirtpile", [{"lo": (x + 0.7, y - 0.4, 0), "hi": (x + 1.4, y + 0.4, 0.45), "tile": 1}], DIRT)

# ===================================================================== cast
def harpagon(pos=(0, 0, 0), name="Harpagon", **k):
    c = make_char(name, "frock_brown", pos, 0, hair=C(236, 236, 230), eye=C(70, 70, 70), glasses=True, grin=k.pop("grin", False), tag="Harpagon", tag_z=3.05, **k)
    wig(c, C(225, 225, 218)); frock(c, C(110, 80, 50)); return c
def eliza(pos=(0, 0, 0), **k):
    c = make_char("Eliza", "gown_blue", pos, 0, hair=C(240, 236, 226), eye=C(70, 120, 200), tag="Eliza", tag_z=3.05, **k)
    updo(c, C(240, 236, 226)); panier(c, C(150, 190, 230)); return c
def marianna(pos=(0, 0, 0), **k):
    c = make_char("Marianna", "gown_plain", pos, 0, hair=C(120, 80, 40), eye=C(60, 110, 80), long_hair=True, tag="Marianna", **k)
    long_skirt(c, C(140, 120, 100))
    mesh_obj("patch", [((-0.3, -0.31, 0.3), (-0.1, -0.3, 0.5)), ((0.1, -0.31, 0.15), (0.28, -0.3, 0.3))], mat_flat("patchc", C(110, 90, 70)), c.root)
    return c
def walery(pos=(0, 0, 0), servant=True, **k):
    c = make_char("Walery", "servant" if servant else "frock_blue", pos, 0, hair=C(60, 40, 26), eye=C(60, 110, 190), tag="Walery", **k)
    if servant:
        mesh_obj("Walery_apron", [((-0.27, -0.16, -0.35), (0.27, -0.13, 0.45))], WHITE, c.body)
    else:
        wig(c, C(60, 40, 26)); frock(c, C(60, 90, 160))
    return c
def kleant(pos=(0, 0, 0), **k):
    c = make_char("Kleant", "frock_pink", pos, 0, hair=C(200, 160, 90), eye=C(60, 110, 190), tag="Kleant", tag_z=3.05, **k)
    wig(c, C(200, 160, 90)); frock(c, C(200, 100, 120)); return c
def strzalka(pos=(0, 0, 0), **k):
    c = make_char("Strzalka", "stripes", pos, 0, hair=C(30, 24, 20), eye=C(70, 70, 70), grin=True, tag="Strzałka", tag_z=2.75, **k)
    mesh_obj("stripesv", [((-0.27, -0.14, 0.05 + 0.15 * i), (0.27, -0.13, 0.12 + 0.15 * i)) for i in range(5)], mat_flat("strp", C(60, 60, 80)), c.body)
    cap(c, C(160, 30, 40)); return c
def anzelm(pos=(0, 0, 0), **k):
    c = make_char("Anzelm", "frock_purple", pos, 0, hair=C(236, 236, 230), eye=C(80, 80, 80), beard=C(236, 236, 230), tag="Anzelm", tag_z=3.05, **k)
    wig(c); frock(c, C(100, 50, 120)); cane(c); return c
def komisarz(pos=(0, 0, 0), **k):
    c = make_char("Komisarz", "frock_black", pos, 0, hair=C(60, 50, 40), eye=C(60, 60, 60), tag="Komisarz", tag_z=3.2, **k)
    wig(c, C(200, 200, 196)); frock(c, C(30, 30, 34)); tricorn(c); return c
def wdowa(pos=(0, 0, 0), **k):
    c = make_char("Wdowa", "gown_black", pos, 0, hair=C(60, 40, 30), eye=C(80, 60, 40), tag="Wdowa", tag_z=3.05, **k)
    updo(c, C(60, 40, 30), C(20, 20, 24)); panier(c, C(24, 24, 28))
    mesh_obj("jewels", [((-0.2 + 0.08 * i, -0.14, 0.55), (-0.15 + 0.08 * i, -0.13, 0.6)) for i in range(6)], mat_flat("jewel", C(230, 230, 255), emit=2), c.body)
    return c
def molier(pos=(0, 0, 0), **k):
    c = make_char("Molier", "frock_red", pos, 0, hair=C(60, 36, 24), eye=C(70, 60, 40), long_hair=True, tag="Molier", tag_z=3.05, **k)
    wig(c, C(60, 36, 24)); frock(c, C(160, 30, 40))
    mesh_obj("quill", [((-0.02, -0.02, -0.35), (0.02, 0.02, 0.25))], WHITE, c.armR, (0, -0.12, -0.62))
    return c
def parisian(i, pos=(0, 0, 0)):
    if random.random() < 0.45:
        col = random.choice([C(230, 170, 190), C(190, 220, 170), C(240, 220, 150), C(180, 170, 230)])
        c = make_char(f"Paryzanka{i}", "gown_blue", pos, 0, hair=C(236, 232, 224))
        updo(c, C(236, 232, 224)); panier(c, col)
    else:
        col = random.choice([C(60, 90, 160), C(160, 30, 40), C(60, 110, 70), C(110, 80, 50)])
        c = make_char(f"Paryzanin{i}", "frock_blue", pos, 0, hair=C(236, 232, 224))
        wig(c); frock(c, col); tricorn(c)
    return c

def walkers(n, ox=0, oy=0, start=0):
    for i in range(n):
        p = parisian(start + i); y = oy + random.choice([-5.6, 5.6]); x0 = ox + random.uniform(-14, 10); d = random.choice([-1, 1])
        p.root.location = (x0, y, 0.12)
        move(p, [(1, (x0, y)), (N, (x0 + 3.0 * d, y))], period=16)

# ===================================================================== shots
def shot1():   # title: a Paris street
    paris_street()
    walkers(8)
    h = harpagon(); place(h, (2.0, 5.4), (2.0, -10)); h.root.location.z = 0.12; idle(h, 1, N)
    cam([(1, (-6, -3.2, 2.6), (6, 4, 4.0)), (N, (-4, -3.0, 2.4), (6, 4, 3.4))])

def shot2():   # Paris, 17th century - over the roofs towards Notre-Dame
    paris_street()
    walkers(10, start=20)
    cam([(1, (-10, -2.0, 6.0), (30, 2, 8)), (N, (-8, -2.0, 18.0), (40, 2, 10))])

def shot3():   # rich but so stingy he begrudges his family food
    salon_fr()
    h = harpagon(grin=True); place(h, (0, 2.6), (0, -10)); idle(h, 1, N)
    coins_pile(-0.9, 1.6, 0.85, 40); coins_pile(0.9, 1.6, 0.85, 40)
    mesh_obj("ctable", [((-1.6, 1.2, 0.8), (1.6, 2.0, 0.85)), ((-1.5, 1.3, 0), (-1.3, 1.9, 0.8)), ((1.3, 1.3, 0), (1.5, 1.9, 0.8))], WOOD)
    f, s = 6, 1
    while f < PF(1):
        arm_fwd(h.armR, [(f, 0.9 + 0.2 * s)]); f += 5; s = -s
    # B: the dinner table - nearly empty plates, a single crumb
    salon_fr(60, 0)
    mesh_obj("dtable", [((58.0, 1.0, 0.8), (62.0, 2.4, 0.9)), ((58.1, 1.1, 0), (58.3, 2.3, 0.8)), ((61.7, 1.1, 0), (61.9, 2.3, 0.8))], WOOD)
    mesh_obj("plates", [((x - 0.2, 1.3, 0.9), (x + 0.2, 1.6, 0.94)) for x in (58.8, 60, 61.2)], WHITE)
    crumb = mesh_obj("crumb", [((-0.05, -0.05, 0), (0.05, 0.05, 0.05))], mat_flat("bread", C(200, 150, 90)), None, (60.0, 1.45, 0.94))
    el, kl = eliza(), kleant()
    place(el, (58.8, 2.9), (58.8, -10)); place(kl, (61.2, 2.9), (61.2, -10))
    for c in (el, kl):
        seated(c); idle(c, 1, N); kx(c.head, PF(1) + 10, 0); kx(c.head, PF(1) + 18, 0.3)
    h2 = harpagon(name="HarpagonB"); place(h2, (60.0, 3.0), (60, -10)); idle(h2, 1, N)
    arm_fwd(h2.armR, [(PF(1) + 6, 0), (PF(1) + 14, 1.1), (PF(1) + 24, 0.2)])
    locs(crumb, [(PF(1) + 14, (60.0, 1.45, 0.94)), (PF(1) + 24, (60.3, 2.7, 1.0))])
    cuts([(0, (0.3, -1.6, 2.0), (0, 2.2, 1.6), (0.2, -1.2, 2.0), (0, 2.2, 1.6)),
          (1, (60, -2.6, 2.6), (60, 2.0, 1.2), (60, -2.2, 2.5), (60, 2.0, 1.2))])

def shot4():   # his greatest treasure: a casket with 10,000 thalers, buried in the garden
    salon_fr()
    cs = casket("szkatulka", None, (0, 1.5, 0.9))
    mesh_obj("stand", [((-0.6, 1.1, 0), (0.6, 1.9, 0.9))], GILT)
    coins_pile(0, 1.0, 0.9, 20, 0.4) if False else None
    rotz(cs, [(1, -0.3), (N, 0.3)])
    float_text("10000", "10 000 TALARÓW", (0, 1.3, 2.3), 0.32, (1, 0.85, 0.3), PF(1), PF(2) - 4)
    sparkles("csp", (0, 1.5, 1.0), 4, col=C(255, 215, 90))
    french_garden(80, 0)
    dig_spot(83.5, 3.5)
    h = harpagon(); place(h, (82.6, 2.6), (83.5, 3.5)); idle(h, 1, N); shovel(h)
    f = PF(2)
    for k in range(2):
        arm_fwd(h.armR, [(f, 0.4), (f + 5, 1.2), (f + 10, 0.4)]); f += 10
    h.head_z_locked = True
    face(h, f + 2, (82.6, -10), turn=6)
    g, s = f + 8, 1
    while g < N:
        kz(h.head, g, 0.6 * s); g += 9; s = -s                      # keeps looking around nervously
    cuts([(0, (0.5, -1.2, 1.6), (0, 1.5, 1.1), (0.4, -0.9, 1.5), (0, 1.5, 1.1)),
          (2, (80.6, -2.6, 2.4), (82.8, 3.0, 1.0), (80.9, -2.0, 2.3), (82.8, 3.0, 1.0))])

def shot5():   # he has two children
    salon_fr()
    h = harpagon(); place(h, (0, 2.2), (0, -10)); idle(h, 1, N)
    el = eliza(); place(el, (-1.6, 1.8), (0, -10)); idle(el, 1, N)
    kl = kleant(); place(kl, (1.6, 1.8), (0, -10)); idle(kl, 1, N)
    cam([(1, (0, -3.6, 2.2), (0, 2.0, 1.8)), (N, (0, -3.0, 2.2), (0, 2.0, 1.8))])

def shot6():   # Elise loves Valère, who works for Harpagon disguised as a servant
    french_garden(0, 0)
    el = eliza(); w = walery()
    place(el, (-0.7, -3.0), (0.7, -3.0)); place(w, (0.7, -3.0), (-0.7, -3.0))
    for c in (el, w):
        idle(c, 1, N)
    pop_heart("he", el.root, 8, z=3.3); pop_heart("hw", w.root, 12, z=3.0)
    tray = mesh_obj("tray", [((-0.35, -0.6, -0.68), (0.35, -0.1, -0.64), 0), ((-0.08, -0.4, -0.64), (0.08, -0.25, -0.4), 1)], [GILT, mat_flat("wine", C(150, 20, 40))], w.armR)
    arm_fwd(w.armR, [(1, 0.0), (PF(1), 0.0), (PF(1) + 6, 1.3)])
    h = harpagon(); place(h, (3.2, 2.0), (0.7, -3.0)); idle(h, 1, N)
    cuts([(0, (0, -6.4, 2.0), (0, -3.0, 2.0), (0, -6.0, 2.0), (0, -3.0, 2.0)),
          (1, (0.6, -6.2, 2.1), (0.4, -3.0, 1.8), (0.6, -5.8, 2.1), (0.4, -3.0, 1.8))])

def shot7():   # Cléante loves Mariane, a poor girl
    paris_street(nd=False)
    kl = kleant(); m = marianna()
    place(kl, (-0.7, 1.0), (0.7, 1.0)); place(m, (0.7, 1.0), (-0.7, 1.0))
    for c in (kl, m):
        idle(c, 1, N)
    pop_heart("hk", kl.root, 6, z=3.3); pop_heart("hm", m.root, 10, z=3.0)
    arm_fwd(kl.armR, [(6, 0), (14, 1.2)])
    cuts([(0, (0, -3.0, 2.2), (0, 1.0, 2.0), (0, -2.6, 2.2), (0, 1.0, 2.0)),
          (1, (1.2, -1.4, 1.6), (0.7, 1.0, 1.3), (1.1, -1.1, 1.6), (0.7, 1.0, 1.3))])

def shot8():   # Harpagon has his own plans
    salon_fr()
    h = harpagon(grin=True); place(h, (0, 2.0), (0, -10)); idle(h, 1, N)
    arm_fwd(h.armL, [(1, 0), (6, 1.1)]); arm_fwd(h.armR, [(1, 0), (6, 1.1)])
    f, s = 6, 1
    while f < N:
        ky(h.armL, f, -0.45 - 0.15 * s); ky(h.armR, f, 0.45 - 0.15 * s); f += 4; s = -s     # rubs his hands
    exclaim(h, 8, "!", (1, 0.85, 0.3), z=3.3)
    cam([(1, (0.4, -1.4, 2.2), (0, 2.0, 2.3)), (N, (0.3, -1.0, 2.2), (0, 2.0, 2.3))])

def shot9():   # he wants to marry Mariane himself
    paris_street(nd=False)
    m = marianna(); place(m, (1.4, 1.2), (-2.0, 1.0)); idle(m, 1, N)
    h = harpagon(grin=True); h.root.location = (-4.0, 1.0, 0)
    arr = PF(1) + 4
    move(h, [(1, (-4.0, 1.0)), (arr, (0.3, 1.1))], period=14)
    pop_heart("hh", h.root, PF(1), z=3.4)
    ring = mesh_obj("ring", [((-0.08, -0.08, 0), (0.08, 0.08, 0.04), 0), ((-0.05, -0.05, 0.04), (0.05, 0.05, 0.1), 1)],
                    [GOLD, mat_flat("gem", C(160, 220, 255), emit=3)], h.armR, (0, -0.1, -0.7))
    arm_fwd(h.armR, [(arr, 0), (arr + 6, 1.4)])
    move(m, [(arr + 4, (1.4, 1.2)), (arr + 16, (2.2, 1.6))], walk=False)
    face(m, arr + 18, (0.3, 1.1), turn=3)
    cam([(1, (-0.6, -3.4, 2.2), (-0.6, 1.0, 1.9)), (N, (0.4, -3.0, 2.2), (0.8, 1.1, 1.9))])

def shot10():  # Elise to rich old Anselme, because he takes her without a dowry
    salon_fr()
    a = anzelm(); place(a, (1.8, 2.0), (-0.6, 1.6)); idle(a, 1, N)
    el = eliza(); place(el, (-0.6, 1.6), (1.8, 2.0)); idle(el, 1, N)
    h = harpagon(grin=True); place(h, (-2.0, 1.0), (-0.6, 1.6)); idle(h, 1, N)
    arm_fwd(h.armR, [(PF(0) + 6, 0), (PF(0) + 12, 1.3)])          # pushes her towards Anselme
    move(el, [(PF(0) + 12, (-0.6, 1.6)), (PF(1), (0.4, 1.8))], walk=True, period=16)
    face(el, PF(1) + 2, (-2.0, 1.0), turn=6)                        # looks back at her father in horror
    hands_to_face(el, PF(1) + 8)
    float_text("bezposagu", "BEZ POSAGU!", (0, 1.0, 3.6), 0.45, (1, 0.85, 0.3), PF(2))
    exclaim(h, PF(2) + 4, "$", (1, 0.85, 0.3), z=3.3)
    cam([(1, (0, -3.6, 2.4), (0, 1.6, 1.9)), (N, (0, -3.0, 2.4), (0, 1.6, 2.0))])

def shot11():  # Cléante to a rich widow
    salon_fr()
    kl = kleant(); place(kl, (-0.7, 1.6), (0.7, 1.8)); idle(kl, 1, N)
    wd = wdowa(); place(wd, (0.9, 1.8), (-0.7, 1.6)); idle(wd, 1, N)
    exclaim(kl, 10, "!?", (1, 0.3, 0.3), z=3.3)
    hands_to_face(kl, 12)
    cam([(1, (0, -2.6, 2.2), (0, 1.7, 2.0)), (N, (0, -2.2, 2.2), (0, 1.7, 2.0))])

def shot12():  # Cléante needs money, so he looks for a moneylender
    paris_street(nd=False)
    kl = kleant(); kl.root.location = (-6, 3.2, 0)
    move(kl, [(1, (-6, 3.2)), (N, (1.5, 3.2))], period=14)
    kl.head_z_locked = True
    for f, a in ((10, 0.7), (26, 0.7), (32, -0.2)):
        kz(kl.head, f, a)                                           # looks at the doors as he passes
    mesh_obj("lsign", [((2.0, 6.94, 2.6), (4.6, 7.0, 3.2))], BLACK)
    text3d("lichtxt", "LICHWIARZ", (3.3, 6.92, 2.9), 0.32, mat_emit("licht", (1, 0.85, 0.4), 1.5))
    doorway(3.3, 7.0)
    cam([(1, (-3.5, -3.0, 2.2), (-3.5, 3.2, 1.9)), (N, (0.5, -3.0, 2.4), (2.6, 5.0, 2.4))])

def shot13():  # the moneylender turns out to be his own father
    salon_fr()
    desk(0, 2.6, papers="WEKSEL")
    h = harpagon(); place(h, (0, 3.6), (0, -10)); seated(h); idle(h, 1, N)
    kl = kleant(); place(kl, (0, 0.2), (0, 3.6)); idle(kl, 1, N)
    rev = round(N * 0.45)
    exclaim(h, rev, "!", (1, 0.3, 0.3), z=3.0); exclaim(kl, rev + 3, "!", (1, 0.3, 0.3), z=3.3)
    arm_fwd(kl.armL, [(rev, 0), (rev + 5, 2.6)]); arm_fwd(kl.armR, [(rev, 0), (rev + 5, 2.6)])
    arm_fwd(h.armL, [(rev, 0), (rev + 5, 2.6)]); arm_fwd(h.armR, [(rev, 0), (rev + 5, 2.6)])
    cam([(1, (1.6, -1.0, 2.0), (0, 2.4, 1.8)), (N, (1.4, -0.6, 2.0), (0, 2.4, 1.8))])

def shot14():  # Cléante's servant La Flèche digs up the casket
    french_garden(0, 0, mode="night")
    dig_spot(3.5, 3.5, open_hole=True)
    s = strzalka(); place(s, (2.6, 2.6), (3.5, 3.5)); idle(s, 1, PF(1)); shovel(s)
    f = 4
    while f < PF(1) - 4:
        arm_fwd(s.armR, [(f, 0.4), (f + 5, 1.2), (f + 10, 0.4)]); f += 10
    cs = casket("szkatulka", s.armL, (0, -0.2, -0.75))
    hide(cs, [(1, True), (PF(1), False)])
    arm_fwd(s.armL, [(PF(1) - 4, 0), (PF(1) + 2, 1.0)])
    move(s, [(PF(1) + 6, (2.6, 2.6)), (N, (-4.0, -2.0))], period=8, swing=0.75)
    point((3, 2, 3), 70, (0.6, 0.7, 1.0), 1.5)
    cuts([(0, (4.6, -0.8, 1.8), (3.0, 3.0, 1.0), (4.4, -0.5, 1.8), (3.0, 3.0, 1.0)),
          (1, (-1.0, -6.0, 4.0), (1.0, 1.0, 1.0), (-1.5, -6.4, 4.0), (-3.0, -1.0, 1.0))])

def shot15():  # Harpagon goes mad, wants to hang everyone, himself included (shown: frantic, pointing at all)
    french_garden(0, 0)
    dig_spot(3.5, 3.5, open_hole=True)
    h = harpagon(); place(h, (3.5, 2.6), (3.5, 3.5))
    hands_to_face(h, 4)
    exclaim(h, 6, "!!!", (1, 0.2, 0.2), z=3.3)
    pts = [(3.5 + 2.2 * math.cos(a), 1.2 + 2.2 * math.sin(a)) for a in np.linspace(math.pi / 2, math.pi / 2 + 2 * math.pi, 9)]
    f0 = PF(1) - 6
    keys = [(f0 + int(i * (N - f0 - 8) / 8), p) for i, p in enumerate(pts)]
    move(h, [(f0 - 6, (3.5, 2.6))] + keys, period=8, swing=0.75, arms=False)       # runs in a circle facing his way
    arm_fwd(h.armR, [(f0, 0), (f0 + 6, 1.6)])                                       # points at everyone he passes
    for i, (x, y) in enumerate(((0.2, -1.0), (6.6, -0.8), (3.4, -2.4))):
        p = parisian(70 + i) if i < 2 else walery()
        place(p, (x, y), (3.5, 1.2)); idle(p, 1, N)
        if p.tag and i < 2:
            hide(p.tag, [(1, True)])
        hands_to_face(p, f0 + 10 + i * 6) if i < 2 else None
    cuts([(0, (4.2, -0.4, 2.0), (3.5, 2.8, 2.0), (4.0, -0.1, 2.0), (3.5, 2.8, 2.0)),
          (1, (3.5, -7.0, 4.0), (3.5, 1.2, 1.2), (3.5, -6.6, 4.0), (3.5, 1.2, 1.2))])

def shot16():  # he calls for the police commissioner
    paris_street(nd=False)
    h = harpagon(); place(h, (-1.2, 1.0), (4, 1.0)); idle(h, 1, N)
    arm_fwd(h.armR, [(1, 0), (6, 2.6)])                              # waves for help
    ko = komisarz(); ko.root.location = (6, 1.2, 0)
    arr = PF(1) + 10
    move(ko, [(PF(1) - 6, (6, 1.2)), (arr, (0.6, 1.2))], period=14)
    face(ko, arr + 2, (-1.2, 1.0), turn=4)
    cuts([(0, (-2.6, -2.0, 2.2), (-1.2, 1.0, 2.2), (-2.4, -1.6, 2.2), (-1.2, 1.0, 2.2)),
          (1, (0.4, -3.2, 2.2), (1.8, 1.2, 1.9), (0.2, -2.8, 2.2), (0.6, 1.2, 1.9))])

def shot17():  # Valère confesses 'everything' - he means Elise, Harpagon means the casket
    salon_fr()
    w = walery(); place(w, (-0.7, 1.6), (0.9, 1.8)); kneel(w, 1); idle(w, 1, N)
    h = harpagon(); place(h, (0.9, 1.8), (-0.7, 1.6)); idle(h, 1, N)
    ko = komisarz(); place(ko, (2.4, 2.8), (-0.7, 1.6)); idle(ko, 1, N)
    hand_on_heart(w, PF(0) + 4)
    thought(w, PF(1), "heart", z=2.9)
    thought(h, PF(2), "casket", z=3.4)
    point_at(h, PF(2) + 8, (-0.7, 1.6))
    cuts([(0, (-1.6, -1.6, 1.8), (-0.6, 1.6, 1.4), (-1.4, -1.2, 1.8), (-0.6, 1.6, 1.4)),
          (1, (0, -3.6, 2.8), (0, 1.8, 2.4), (0, -3.2, 2.8), (0, 1.8, 2.4))])

def shot18():  # Anselme arrives - he is the long-lost father of Valère and Mariane
    paris_street(nd=False)
    h = horse("KonA", (-12, 0.0, 0), 0); cart = carriage_cart("kareta", (0, 0, 0), gold=False)
    stop = round(N * 0.35)
    move_horse(h, [(1, (-12, 0.0)), (stop, (-2.5, 0.0))], cart=cart, period=12)
    a = anzelm(); a.root.location = (-4.6, 2.2, 0); hide(a.root, [(1, True), (stop + 2, False)])
    place(a, (-4.6, 2.2), (1.0, 2.6))
    w = walery(servant=False); m = marianna()
    w.root.location = (4.0, 3.6, 0); m.root.location = (4.4, 1.8, 0)
    hug = round(N * 0.7)
    move(w, [(stop + 8, (4.0, 3.6)), (hug, (-3.6, 2.5))], period=10)
    move(m, [(stop + 12, (4.4, 1.8)), (hug, (-3.6, 1.7))], period=10)
    for c in (w, m, a):
        arm_fwd(c.armL, [(hug - 6, 0), (hug, 1.5)]); arm_fwd(c.armR, [(hug - 6, 0), (hug, 1.5)])
    pop_heart("ha", a.root, hug + 2, z=3.4)
    cam([(1, (-0.4, -4.2, 2.8), (-5, 1.0, 1.6)), (N, (-1.0, -4.2, 2.8), (-3.6, 2.2, 1.6))])

def shot19():  # Cléante returns the casket if his father lets him marry Mariane
    salon_fr()
    kl = kleant(); place(kl, (-0.7, 1.6), (0.9, 1.8)); idle(kl, 1, N)
    m = marianna(); place(m, (-1.8, 2.0), (0.9, 1.8)); idle(m, 1, N)
    h = harpagon(); place(h, (0.9, 1.8), (-0.7, 1.6)); idle(h, 1, N)
    cs = casket("szkatulka", kl.armR, (0, -0.25, -0.75)); cs.rotation_euler.x = math.pi / 2 * 0
    arm_fwd(kl.armR, [(1, 1.1)])
    arm_fwd(h.armL, [(8, 0), (16, 1.4)]); arm_fwd(h.armR, [(8, 0), (16, 1.4)])          # reaches for it
    pop_heart("hk2", kl.root, round(N * 0.55), z=3.3); pop_heart("hm2", m.root, round(N * 0.6), z=3.0)
    cam([(1, (0, -2.8, 2.2), (0, 1.8, 1.8)), (N, (0, -2.4, 2.2), (0, 1.8, 1.8))])

def shot20():  # he agrees - if Anselme pays for both weddings
    salon_fr()
    h = harpagon(grin=True); place(h, (0, 2.4), (2.2, 1.6)); idle(h, 1, N)
    nod_talk(h, 2, 20)
    a = anzelm(); place(a, (2.2, 1.6), (0, 2.4)); idle(a, 1, N)
    point_at(h, 18, (2.2, 1.6))
    bags = [gold_bag(f"bag{i}", None, (1.2 + 0.35 * i, 1.6, 0)) for i in range(3)]
    for i, b in enumerate(bags):
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=30 + i * 5)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=36 + i * 5)
    pairs = [(kleant(), marianna(), -3.0), (walery(servant=False), eliza(), 4.6)]
    for p1, p2, x in pairs:
        place(p1, (x - 0.5, 3.6), (x + 0.5, 3.6)); place(p2, (x + 0.5, 3.6), (x - 0.5, 3.6))
        for c in (p1, p2):
            idle(c, 1, N)
        pop_heart(p1.name + "_hp", p1.root, 40, z=3.3)
    cam([(1, (0.6, -3.8, 2.6), (0.6, 2.4, 1.8)), (N, (0.6, -4.8, 3.0), (0.6, 2.4, 1.8))])

def shot21():  # then he runs to his beloved casket
    salon_fr()
    cs = casket("szkatulka", None, (2.2, 3.4, 0.9))
    mesh_obj("stand", [((1.6, 3.0, 0), (2.8, 3.8, 0.9))], GILT)
    h = harpagon(grin=True); h.root.location = (-4.0, -1.0, 0)
    arr = round(N * 0.55)
    move(h, [(1, (-4.0, -1.0)), (arr, (2.2, 2.4))], period=8, swing=0.75)
    arm_fwd(h.armL, [(arr, 0), (arr + 6, 1.3)]); arm_fwd(h.armR, [(arr, 0), (arr + 6, 1.3)]); arm_in(h, arr + 6, 0.4)
    for i in range(4):
        pop_heart(f"lovehp{i}", None, arr + 4 + i * 4, z=0) if False else None
    pop_heart("lovemoney", h.root, arr + 4, z=3.3)
    cam([(1, (-1.0, -3.6, 2.2), (-2.0, 0.6, 1.6)), (N, (1.0, -1.0, 2.2), (2.2, 3.0, 1.6))])

def shot22():  # Molière: greed destroys a man and his relationships with loved ones
    paris_street(nd=True)
    mo = molier(); place(mo, (0, 1.0), (0, -10)); idle(mo, 1, N)
    book = mesh_obj("mbook", [((-0.25, -0.18, -0.06), (0.25, 0.18, 0.0), 0), ((-0.23, -0.16, 0.0), (0.23, 0.16, 0.03), 1)],
                    [mat_flat("mcover", C(150, 30, 40)), PAPER], mo.armL, (0, -0.05, -0.65))
    arm_fwd(mo.armL, [(1, 1.2)]); nod_talk(mo, 2, PF(1))
    # B: Harpagon alone hugging his casket; his family walks away
    salon_fr(200, 0)
    h = harpagon(name="HarpagonE"); place(h, (200, 2.6), (200, -10)); idle(h, 1, N)
    casket("sz2", h.armR, (0, -0.25, -0.75)); arm_fwd(h.armL, [(1, 1.2)]); arm_fwd(h.armR, [(1, 1.2)]); arm_in(h, 1, 0.4)
    fam = [eliza(), kleant()]
    for i, c in enumerate(fam):
        x0 = 199 + 2 * i
        c.root.location = (x0, 1.0, 0)
        move(c, [(PF(1) + 6 + i * 6, (x0, 1.0)), (N, (x0 + (-3 if i == 0 else 3), -2.8))], period=16)
    cuts([(0, (0.4, -2.6, 2.2), (0, 1.0, 2.0), (0.3, -2.2, 2.2), (0, 1.0, 2.0)),
          (1, (200, -4.0, 2.6), (200, 2.0, 1.6), (200, -6.0, 3.6), (200, 2.0, 1.4))])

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
