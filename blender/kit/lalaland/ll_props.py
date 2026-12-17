"""La La Land kit, part 2: props (pianos, instruments, cars), vegetation, city pieces."""

def at(x, y, rz, lx, ly):
    """local (lx, ly) of a thing at (x, y) rotated by rz -> world xy"""
    return (x + lx * math.cos(rz) - ly * math.sin(rz), y + lx * math.sin(rz) + ly * math.cos(rz))

WKEYS = mat_tex("wkeys", 8, 2, None, 0.0, lambda x, y: C(150, 148, 144) if x == 0 else C(246, 244, 236))

def grand_piano(name, x, y, z=0.0, rz=0.0, lid=0.6, col=None):
    """keyboard on local -Y; the pianist sits at local (0, -1.32) facing +Y"""
    m = col or BLACKP
    r = root_at(name, (x, y, z), rz)
    body = [((-0.75, -0.74, 0.62), (0.75, 0.55, 0.98)), ((-0.15, 0.55, 0.62), (0.75, 1.12, 0.98)), ((0.25, 1.12, 0.62), (0.75, 1.55, 0.98)),
            ((-0.75, -0.96, 0.62), (0.75, -0.74, 0.72)), ((-0.8, -0.98, 0.62), (-0.7, -0.72, 0.84)), ((0.7, -0.98, 0.62), (0.8, -0.72, 0.84)),
            ((-0.55, -0.72, 0.98), (0.55, -0.66, 1.2)),
            ((-0.68, -0.68, 0), (-0.55, -0.55, 0.62)), ((0.55, -0.68, 0), (0.68, -0.55, 0.62)), ((0.48, 1.3, 0), (0.62, 1.44, 0.62)),
            ((-0.12, -0.4, 0.05), (0.12, -0.3, 0.62)), ((-0.16, -0.48, 0.03), (0.16, -0.3, 0.08))]
    mesh_obj(name + "_b", body, m, r)
    mesh_obj(name + "_k", [{"lo": (-0.7, -0.96, 0.72), "hi": (0.7, -0.75, 0.76), "tile": 0.22}], WKEYS, r)
    bk, w = [], 1.4 / 52
    for j in range(51):
        if j % 7 in (2, 6):
            continue
        cx = -0.7 + (j + 1) * w
        bk.append(((cx - w * 0.3, -0.86, 0.76), (cx + w * 0.3, -0.75, 0.785)))
    mesh_obj(name + "_bk", bk, mat_flat("blackkey", C(16, 16, 18)), r)
    mesh_obj(name + "_pb", [((-0.03, -0.42, 0.02), (0.03, -0.38, 0.06))], BRASS, r)
    if lid:
        piv = link(bpy.data.objects.new(name + "_lidp", None)); piv.parent = r; piv.location = (0.75, 0.3, 0.98); piv.rotation_euler.y = lid
        mesh_obj(name + "_lid", [((-1.5, -1.04, 0), (0, 0.25, 0.03)), ((-0.9, 0.25, 0), (0, 0.82, 0.03)), ((-0.5, 0.82, 0), (0, 1.25, 0.03))], m, piv)
        mesh_obj(name + "_stick", [((-0.9, -0.1, -0.02), (-0.86, -0.06, 0.0))], m, piv)
    bench_p = mesh_obj(name + "_bench", [((-0.45, -1.52, 0.42), (0.45, -1.16, 0.52)), ((-0.42, -1.5, 0), (-0.36, -1.18, 0.42)), ((0.36, -1.5, 0), (0.42, -1.18, 0.42))], m, r)
    return r

def pianist_at(c, piano_xy, rz, seat=0.52, z=0.0, play=None):
    sx, sy = at(piano_xy[0], piano_xy[1], rz, 0, -1.3)
    c.root.location = (sx, sy, z); c.root.rotation_euler.z = rz + math.pi; c.facing = rz + math.pi
    sit(c, seat, z)
    if play:
        play_piano(c, play[0], play[1])
    return (sx, sy)

def upright_piano(name, x, y, rz=0.0, m=None):
    m = m or WOOD_W
    r = root_at(name, (x, y, 0), rz)
    mesh_obj(name + "_b", [((-0.75, 0, 0), (0.75, 0.6, 1.35)), ((-0.75, -0.26, 0.66), (0.75, 0.0, 0.72)), ((-0.8, -0.28, 0.0), (-0.72, 0.0, 0.76)),
                           ((0.72, -0.28, 0.0), (0.8, 0.0, 0.76)), ((-0.7, -0.04, 0.92), (0.7, 0.0, 1.18)), ((-0.78, -0.02, 1.35), (0.78, 0.64, 1.4))], m, r)
    mesh_obj(name + "_k", [{"lo": (-0.7, -0.26, 0.72), "hi": (0.7, -0.05, 0.75), "tile": 0.22}], WKEYS, r)
    mesh_obj(name + "_bench", [((-0.45, -1.0, 0.42), (0.45, -0.66, 0.52)), ((-0.42, -0.98, 0), (-0.36, -0.7, 0.42)), ((0.36, -0.98, 0), (0.42, -0.7, 0.42))], m, r)
    return r

def keytar(c):
    piv = link(bpy.data.objects.new(c.name + "_kt", None)); piv.parent = c.body; piv.location = (0, -0.24, 0.42); piv.rotation_euler.y = 0.45
    mesh_obj(c.name + "_ktb", [((-0.55, -0.06, -0.1), (0.42, 0.04, 0.1)), ((0.42, -0.05, -0.05), (0.75, 0.03, 0.05))], mat_flat("ktbody", C(230, 230, 236)), piv)
    mesh_obj(c.name + "_ktk", [{"lo": (-0.5, -0.07, -0.06), "hi": (0.35, -0.06, 0.08), "tile": 0.1}], WKEYS, piv)
    mesh_obj(c.name + "_ktn", [((0.5, -0.07, -0.03), (0.72, -0.06, 0.03))], NEON_PK, piv)
    return piv

def trumpet(c):
    b = [((-0.03, -0.03, -1.05), (0.03, 0.03, -0.6), 0), ((-0.08, -0.08, -1.18), (0.08, 0.08, -1.05), 0), ((-0.11, -0.11, -1.24), (0.11, 0.11, -1.18), 0),
         ((-0.05, 0.03, -0.9), (0.05, 0.09, -0.72), 0)]
    return mesh_obj(c.name + "_tr", b, BRASS, c.armR, (0.0, 0.0, 0.0))

def sax(c):
    return mesh_obj(c.name + "_sax", [((-0.05, -0.32, -0.05), (0.05, -0.22, 0.6)), ((-0.11, -0.42, -0.1), (0.11, -0.26, 0.12)),
                                      ((-0.12, -0.46, 0.05), (0.12, -0.38, 0.2)), ((-0.03, -0.3, 0.6), (0.03, -0.18, 0.78))], BRASS, c.body)

def double_bass(name, x, y, rz=0.0):
    r = root_at(name, (x, y, 0), rz)
    mesh_obj(name + "_b", [((-0.34, -0.14, 0.2), (0.34, 0.14, 0.75)), ((-0.26, -0.14, 0.75), (0.26, 0.14, 1.0)), ((-0.3, -0.14, 1.0), (0.3, 0.14, 1.3)),
                           ((-0.05, -0.08, 1.3), (0.05, 0.02, 2.0)), ((-0.08, -0.1, 1.95), (0.08, 0.06, 2.12)), ((-0.02, -0.02, 0), (0.02, 0.02, 0.2))],
             mat_flat("bassw", C(120, 64, 30)), r)
    mesh_obj(name + "_s", [((-0.03, -0.16, 0.5), (0.03, -0.14, 1.95))], mat_flat("strings", C(220, 220, 220)), r)
    return r

def drum_kit(name, x, y, rz=0.0, logo_col=(1.0, 0.8, 0.3)):
    r = root_at(name, (x, y, 0), rz)
    shell = mat_flat("drumsh", C(140, 24, 30))
    mesh_obj(name + "_bd", [((-0.38, -0.25, 0.0), (0.38, 0.25, 0.72))], shell, r)
    mesh_obj(name + "_skin", [((-0.32, -0.27, 0.06), (0.32, -0.25, 0.66))], mat_flat("skin_d", C(236, 232, 220)), r)
    mesh_obj(name + "_t", [((-0.55, 0.05, 0.55), (-0.25, 0.35, 0.75)), ((0.25, 0.05, 0.55), (0.55, 0.35, 0.75)), ((-0.15, -0.05, 0.75), (0.15, 0.25, 0.92))], shell, r)
    mesh_obj(name + "_cy", [((-0.95, 0.0, 1.25), (-0.45, 0.5, 1.27)), ((0.45, 0.0, 1.35), (0.95, 0.5, 1.37)), ((-0.04, -0.04, 0), (0.04, 0.04, 1.3))], BRASS, r)
    mesh_obj(name + "_st", [((-0.72, 0.23, 0), (-0.68, 0.27, 1.25)), ((0.68, 0.23, 0), (0.72, 0.27, 1.35))], CHROME, r)
    mesh_obj(name + "_thr", [((-0.22, 0.6, 0.45), (0.22, 1.0, 0.55)), ((-0.04, 0.76, 0), (0.04, 0.84, 0.45))], BLACKP, r)
    return r

def mic_stand(name, x, y, z=0.0, h=1.55):
    return mesh_obj(name, [((x - 0.02, y - 0.02, z), (x + 0.02, y + 0.02, z + h)), ((x - 0.18, y - 0.18, z), (x + 0.18, y + 0.18, z + 0.03)),
                           ((x - 0.05, y - 0.12, z + h - 0.05), (x + 0.05, y + 0.02, z + h + 0.05))], [CHROME])

def candle_table(name, x, y, r=0.45, h=0.75, cloth=True, candle=True, light=True):
    b = [((x - r, y - r, h - 0.04), (x + r, y + r, h)), ((x - 0.05, y - 0.05, 0), (x + 0.05, y + 0.05, h)), ((x - 0.25, y - 0.25, 0), (x + 0.25, y + 0.25, 0.03))]
    mesh_obj(name, b, TABLECL if cloth else BLACKP)
    if candle:
        mesh_obj(name + "_c", [((x - 0.06, y - 0.06, h), (x + 0.06, y + 0.06, h + 0.12))], mat_r("glassc", C(200, 140, 80), 0.1), None)
        mesh_obj(name + "_f", [((x - 0.02, y - 0.02, h + 0.12), (x + 0.02, y + 0.02, h + 0.18))], CANDLE_F)
        if light:
            L = point((x, y, h + 0.3), 12, (1.0, 0.6, 0.3), 0.05); L.data.use_shadow = False
            return L

def chair(name, x, y, rz=0.0, m=None):
    r = root_at(name, (x, y, 0), rz); m = m or WOOD_W
    mesh_obj(name + "_c", [((-0.24, -0.24, 0.44), (0.24, 0.24, 0.5)), ((-0.24, 0.18, 0.5), (0.24, 0.24, 1.0)),
                           ((-0.22, -0.22, 0), (-0.17, -0.17, 0.44)), ((0.17, -0.22, 0), (0.22, -0.17, 0.44)),
                           ((-0.22, 0.17, 0), (-0.17, 0.22, 0.44)), ((0.17, 0.17, 0), (0.22, 0.22, 0.44))], m, r)
    return r

def seat_char(c, x, y, rz, seat=0.5, z=0.0):
    c.root.location = (x, y, z); c.root.rotation_euler.z = rz; c.facing = rz
    sit(c, seat, z)

def coffee_cup(name, parent=None, loc=(0, 0, 0)):
    return mesh_obj(name, [((-0.05, -0.05, 0), (0.05, 0.05, 0.12), 0), ((-0.055, -0.055, 0.12), (0.055, 0.055, 0.14), 1)],
                    [mat_flat("cupw", C(240, 236, 226)), mat_flat("lid", C(60, 40, 30))], parent, loc)

def cup_in_hand(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return coffee_cup(c.name + "_cup", a, (0, -0.1, -0.78))

def paper_in_hand(c, arm="R", col=None):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_paper", [((-0.16, -0.12, -0.9), (0.16, -0.1, -0.62))], col or PAPER, a)

# ===================================================================== cars
def convertible(name, x, y, rz=0.0, col=C(112, 24, 36), lights=False, top=False):
    """Sebastian's long early-80s convertible (top down). Forward = local -Y. Seats: front (+-0.42, 0.0), rear (+-0.42, 1.15), seat top 0.72."""
    r = root_at(name, (x, y, 0), rz)
    p = mat_r(name + "_paint", col, 0.25, 0.03)
    body = [((-0.95, -2.75, 0.32), (0.95, 2.75, 0.56)), ((-0.95, -2.75, 0.56), (0.95, -0.92, 0.86)), ((-0.95, 1.7, 0.56), (0.95, 2.75, 0.88)),
            ((-0.95, -0.92, 0.56), (-0.8, 1.7, 0.9)), ((0.8, -0.92, 0.56), (0.95, 1.7, 0.9)), ((-0.9, -2.7, 0.86), (0.9, -1.2, 0.9))]
    mesh_obj(name + "_b", body, p, r)
    mesh_obj(name + "_in", [((-0.8, -0.25, 0.56), (0.8, 0.2, 0.72)), ((-0.8, 0.12, 0.72), (0.8, 0.26, 1.12)),
                            ((-0.8, 0.9, 0.56), (0.8, 1.45, 0.72)), ((-0.8, 1.38, 0.72), (0.8, 1.52, 1.1)),
                            ((-0.8, -0.92, 0.56), (0.8, -0.8, 0.86))], CREAM, r)
    mesh_obj(name + "_ch", [((-1.0, -2.85, 0.32), (1.0, -2.72, 0.48)), ((-1.0, 2.72, 0.32), (1.0, 2.85, 0.48)),
                            ((-0.82, -0.98, 0.86), (-0.76, -0.86, 1.32)), ((0.76, -0.98, 0.86), (0.82, -0.86, 1.32)), ((-0.82, -1.0, 1.3), (0.82, -0.9, 1.34)),
                            ((-0.97, -1.5, 0.58), (-0.95, 1.4, 0.62)), ((0.95, -1.5, 0.58), (0.97, 1.4, 0.62))], CHROME, r)
    mesh_obj(name + "_gl", [((-0.76, -0.96, 0.88), (0.76, -0.9, 1.3))], mat_emit("windsh", (0.6, 0.7, 0.8), 0.25, alpha=0.25), r)
    mesh_obj(name + "_sw", [((-0.6, -0.72, 0.9), (-0.24, -0.66, 1.08))], BLACKP, r)
    mesh_obj(name + "_wh", [((sx - 0.14, wy - 0.38, 0), (sx + 0.14, wy + 0.38, 0.62)) for sx in (-0.86, 0.86) for wy in (-1.75, 1.75)], BLACK, r)
    mesh_obj(name + "_hub", [((sx - 0.16, wy - 0.14, 0.17), (sx + 0.16, wy + 0.14, 0.45)) for sx in (-0.86, 0.86) for wy in (-1.75, 1.75)], CHROME, r)
    mesh_obj(name + "_hl", [((sx - 0.22, -2.87, 0.6), (sx + 0.22, -2.75, 0.76)) for sx in (-0.6, 0.6)], HEADL if lights else mat_flat("hloff", C(230, 230, 220)), r)
    mesh_obj(name + "_tl", [((sx - 0.28, 2.75, 0.58), (sx + 0.28, 2.8, 0.74)) for sx in (-0.62, 0.62)], TAILL, r)
    if lights:
        for sx in (-0.6, 0.6):
            L = spot(at(x, y, rz, sx, -3.0) + (0.7,), at(x, y, rz, sx * 1.6, -14) + (0.0,), 250, (1.0, 0.92, 0.75), 40, 0.4, 0.1, False)
    if top:
        mesh_obj(name + "_top", [((-0.85, -0.6, 1.25), (0.85, 1.6, 1.35)), ((-0.85, 1.5, 0.88), (0.85, 1.6, 1.3))], mat_flat("cvtop", C(220, 210, 190)), r)
    return r

def in_car(c, car_xy, rz, seat="driver", z=0.0):
    lx, ly = {"driver": (-0.42, 0.0), "pass": (0.42, 0.0), "rearL": (-0.42, 1.15), "rearR": (0.42, 1.15)}[seat]
    wx, wy = at(car_xy[0], car_xy[1], rz, lx, ly)
    c.root.location = (wx, wy, z); c.root.rotation_euler.z = rz; c.facing = rz
    sit(c, 0.72, z)

def prius(name, x, y, rz=0.0, col=C(150, 156, 166)):
    r = root_at(name, (x, y, 0), rz)
    p = mat_r(name + "_paint", col, 0.2, 0.03)
    mesh_obj(name + "_b", [((-0.85, -2.1, 0.3), (0.85, 2.1, 0.9)), ((-0.8, -1.2, 0.9), (0.8, 1.6, 1.2)), ((-0.78, -0.6, 1.2), (0.78, 1.2, 1.45))], p, r)
    mesh_obj(name + "_g", [((-0.81, -1.15, 0.92), (0.81, 1.55, 1.18)), ((-0.79, -0.55, 1.2), (0.79, 1.15, 1.42))], GLASS_DARK, r)
    mesh_obj(name + "_wh", [((sx - 0.12, wy - 0.33, 0), (sx + 0.12, wy + 0.33, 0.6)) for sx in (-0.8, 0.8) for wy in (-1.35, 1.35)], BLACK, r)
    mesh_obj(name + "_tl", [((sx - 0.25, 2.1, 0.7), (sx + 0.25, 2.14, 0.85)) for sx in (-0.55, 0.55)], TAILL, r)
    return r

def tow_truck(name, x, y, rz=0.0, f_flash=1):
    r = root_at(name, (x, y, 0), rz)
    w = mat_r("towwhite", C(236, 236, 232), 0.3)
    mesh_obj(name + "_cab", [((-1.05, -3.4, 0.45), (1.05, -1.6, 2.4)), ((-1.05, -1.6, 0.45), (1.05, 3.2, 1.2))], w, r)
    mesh_obj(name + "_gl", [((-0.95, -3.42, 1.4), (0.95, -3.38, 2.2))], GLASS_DARK, r)
    mesh_obj(name + "_boom", [((-0.12, 1.0, 1.2), (0.12, 1.3, 2.9)), ((-0.1, 1.2, 2.6), (0.1, 3.9, 2.8)), ((-0.04, 3.8, 1.0), (0.04, 3.86, 2.7)),
                              ((-0.6, 3.6, 0.6), (0.6, 4.0, 0.9))], mat_flat("towyel", C(240, 190, 30)), r)
    mesh_obj(name + "_wh", [((sx - 0.15, wy - 0.45, 0), (sx + 0.15, wy + 0.45, 0.9)) for sx in (-0.95, 0.95) for wy in (-2.5, 1.8)], BLACK, r)
    bar = mesh_obj(name + "_bar", [((-0.9, -2.6, 2.4), (0.9, -2.3, 2.6))], mat_emit("amber", (1.0, 0.55, 0.05), 12), r)
    L = point((0, 0, 0), 0, (1.0, 0.55, 0.1), 0.2); L.parent = r; L.location = (0, -2.45, 3.0)
    for f in range(1, 400, 8):
        L.data.energy = 400 if (f // 8) % 2 else 20; L.data.keyframe_insert("energy", frame=f)
    return r

def la_car(name, x, y, rz=0.0, col=None, lit=False):
    return car(name, x, y, rz, col=col, lit=lit, snow=False)

def drive(root, keys):
    """move a car root along [(frame, (x, y))] keeping its heading"""
    for f, p in keys:
        root.location = (p[0], p[1], root.location.z); root.keyframe_insert("location", frame=f)

# ===================================================================== vegetation
def _palm_boxes(x, y, h, z0, rnd):
    tr, lf = [], []
    lx, ly = rnd.uniform(-0.7, 0.7), rnd.uniform(-0.7, 0.7)
    seg = 0.6; n = int(h / seg)
    for i in range(n):
        t = i / n; ox, oy = lx * t * t, ly * t * t; w = 0.26 - 0.08 * t
        tr.append(((x + ox - w, y + oy - w, z0 + i * seg), (x + ox + w, y + oy + w, z0 + (i + 1) * seg)))
    tx, ty, tz = x + lx, y + ly, z0 + h
    tr.append(((tx - 0.3, ty - 0.3, tz - 0.4), (tx + 0.3, ty + 0.3, tz)))
    lf.append(((tx - 0.38, ty - 0.38, tz - 0.1), (tx + 0.38, ty + 0.38, tz + 0.4)))
    for k in range(10):
        a = k / 10 * 2 * math.pi + rnd.uniform(-0.25, 0.25); L = rnd.uniform(2.3, 3.2); up = rnd.uniform(0.15, 0.45)
        for j in range(6):
            d = 0.35 + j * L / 6; dz = up - 0.055 * j * j
            px, py = tx + d * math.cos(a), ty + d * math.sin(a); s = 0.3 - j * 0.035
            lf.append(((px - s, py - s, tz + 0.2 + dz - 0.07), (px + s, py + s, tz + 0.2 + dz + 0.07)))
    return tr, lf

def palms(name, pts, h=(11, 16), seed=1, z0=0.0):
    rnd = random.Random(seed); T, L = [], []
    for p in pts:
        tr, lf = _palm_boxes(p[0], p[1], rnd.uniform(*h), p[2] if len(p) > 2 else z0, rnd)
        T += tr; L += lf
    a = mesh_obj(name + "_t", T, PALM_T) if T else None
    b = mesh_obj(name + "_l", L, PALM_L) if L else None
    return a, b

def bare_tree(name, x, y, h=6.0, z0=0.0, seed=2, mat=None):
    rnd = random.Random(seed); b = []
    def branch(p, az, el, L, w, depth):
        n = max(2, int(L / 0.22))
        dx, dy, dz = math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)
        for i in range(n):
            q = (p[0] + dx * L * i / n, p[1] + dy * L * i / n, p[2] + dz * L * i / n)
            b.append(((q[0] - w, q[1] - w, q[2] - w), (q[0] + w, q[1] + w, q[2] + w * 1.6)))
        e = (p[0] + dx * L, p[1] + dy * L, p[2] + dz * L)
        if depth:
            for _ in range(rnd.randint(2, 3)):
                branch(e, az + rnd.uniform(-0.9, 0.9), max(0.15, min(1.4, el + rnd.uniform(-0.45, 0.35))), L * rnd.uniform(0.55, 0.78), max(0.02, w * 0.62), depth - 1)
    b.append(((x - 0.17, y - 0.17, z0), (x + 0.17, y + 0.17, z0 + h * 0.35)))
    for k in range(3):
        branch((x, y, z0 + h * 0.33), rnd.uniform(0, 6.28), rnd.uniform(0.7, 1.2), h * 0.32, 0.1, 3)
    return mesh_obj(name, b, mat or TRUNK)

def leafy_tree(name, x, y, h=7.0, z0=0.0, seed=3, leaf=None, spread=1.0, clumps=14):
    rnd = random.Random(seed)
    tr = [((x - 0.22, y - 0.22, z0), (x + 0.22, y + 0.22, z0 + h * 0.55))]
    lf = []
    for i in range(clumps):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0.3, 2.4) * spread; z = z0 + h * rnd.uniform(0.5, 0.95)
        cx, cy = x + d * math.cos(a), y + d * math.sin(a); s = rnd.uniform(0.8, 1.5) * spread
        lf.append(((cx - s, cy - s, z - s * 0.6), (cx + s, cy + s, z + s * 0.6)))
        tr.append(((x + 0.4 * d * math.cos(a) - 0.08, y + 0.4 * d * math.sin(a) - 0.08, z0 + h * 0.45), (x + 0.4 * d * math.cos(a) + 0.08, y + 0.4 * d * math.sin(a) + 0.08, z - 0.3)))
    mesh_obj(name + "_t", tr, TRUNK)
    return mesh_obj(name + "_l", lf, leaf or OAK_L)

def pine(name, x, y, h=12.0, z0=0.0, seed=4, leaf=None):
    """irregular Mediterranean pine (Griffith Park): bare trunk, layered tufts"""
    rnd = random.Random(seed)
    tr = [((x - 0.25, y - 0.25, z0), (x + 0.25, y + 0.25, z0 + h * 0.9))]
    lf = []
    for k in range(9):
        z = z0 + h * (0.35 + 0.07 * k); w = (1.0 - k / 10) * h * 0.2 + 0.4
        for j in range(rnd.randint(2, 4)):
            a = rnd.uniform(0, 6.28); d = rnd.uniform(0.2, w)
            cx, cy = x + d * math.cos(a), y + d * math.sin(a); s = rnd.uniform(0.6, 1.2)
            lf.append(((cx - s * 1.4, cy - s * 1.4, z - 0.35), (cx + s * 1.4, cy + s * 1.4, z + 0.35)))
            tr.append(((x + d * 0.5 * math.cos(a) - 0.05, y + d * 0.5 * math.sin(a) - 0.05, z - 0.1), (x + d * 0.5 * math.cos(a) + 0.05, y + d * 0.5 * math.sin(a) + 0.05, z)))
    lf.append(((x - 0.8, y - 0.8, z0 + h * 0.95), (x + 0.8, y + 0.8, z0 + h * 1.05)))
    mesh_obj(name + "_t", tr, TRUNK)
    return mesh_obj(name + "_l", lf, leaf or PINE_L)

def cypress(name, x, y, h=9.0, z0=0.0):
    b = []
    for k in range(int(h / 0.5)):
        t = k / (h / 0.5); w = 0.55 * math.sin(math.pi * min(0.95, 0.1 + t * 0.9)) + 0.12
        b.append(((x - w, y - w, z0 + k * 0.5), (x + w, y + w, z0 + (k + 1) * 0.5)))
    return mesh_obj(name, b, PINE_L)

def shrubs(name, area, n=30, z=0.0, seed=6, mat=None, s=(0.4, 1.0)):
    rnd = random.Random(seed); b = []
    for i in range(n):
        x, y = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]); w = rnd.uniform(*s)
        b.append(((x - w, y - w, z), (x + w, y + w, z + w * rnd.uniform(0.7, 1.3))))
    return mesh_obj(name, b, mat or PINE_L)

# ===================================================================== city pieces
FAC_DAY = [facade_lit(f"lafd{i}", w, f, lit_p=0.0, cool_p=0.0, seed=10 + i, emit=0.0) for i, (w, f) in enumerate(
    [(C(236, 214, 180), C(246, 238, 226)), (C(226, 186, 170), C(240, 230, 220)), (C(200, 216, 214), C(236, 240, 240)), (C(240, 226, 196), C(250, 246, 236)), (C(214, 200, 230), C(240, 236, 246))])]
FAC_NIGHT = [facade_lit(f"lafn{i}", w, f, lit_p=0.42, cool_p=0.08, seed=20 + i, emit=3.0) for i, (w, f) in enumerate(
    [(C(120, 104, 90), C(150, 140, 130)), (C(110, 90, 86), C(140, 130, 124)), (C(96, 108, 110), C(130, 136, 140)), (C(130, 116, 96), C(150, 146, 136))])]
TOWER_D = mat_layers("towerd", 16, 32, lambda x, y: C(120, 150, 180) if x % 4 and y % 3 else C(200, 206, 214), None, rough=0.2)
TOWER_N = OFFICE

def la_city(name, x0, x1, y0, y1, step=36, seed=5, mode="day", tall=0.04, keep_out=(), palm_p=0.5, downtown=None):
    """grid of LA blocks: low stucco buildings, streets, palms; optional downtown towers (x, y, r)"""
    rnd = random.Random(seed)
    facs = FAC_DAY if mode == "day" else FAC_NIGHT
    acc = Acc(); P = []
    mesh_obj(name + "_ground", [{"lo": (x0, y0, -0.3), "hi": (x1, y1, 0.0), "tile": 8}], ASPH)
    gx = x0
    while gx < x1:
        gy = y0
        while gy < y1:
            bx0, by0, bx1, by1 = gx + 5, gy + 5, gx + step - 5, gy + step - 5
            cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
            if any(kx0 <= cx <= kx1 and ky0 <= cy <= ky1 for kx0, kx1, ky0, ky1 in keep_out):
                gy += step; continue
            acc.box(WALK, (bx0 - 1.5, by0 - 1.5, 0), (bx1 + 1.5, by1 + 1.5, 0.15))
            dt = downtown and math.hypot(cx - downtown[0], cy - downtown[1]) < downtown[2]
            if dt or rnd.random() < tall:
                h = rnd.uniform(60, 180) if dt else rnd.uniform(30, 70)
                acc.box(TOWER_D if mode == "day" else TOWER_N, (bx0 + 3, by0 + 3, 0), (bx1 - 3, by1 - 3, h), tile=24)
                acc.box(ROOF_F, (bx0 + 3.5, by0 + 3.5, h), (bx1 - 3.5, by1 - 3.5, h + 1.5))
            else:
                k = rnd.randint(1, 3)
                for j in range(k):
                    w = (bx1 - bx0) / k
                    h = rnd.choice([4, 5, 7, 8, 10, 12])
                    acc.box(rnd.choice(facs), (bx0 + j * w + 0.3, by0, 0), (bx0 + (j + 1) * w - 0.3, by1, h), tile=24)
                    acc.box(ROOF_F, (bx0 + j * w + 0.5, by0 + 0.2, h), (bx0 + (j + 1) * w - 0.5, by1 - 0.2, h + 0.5))
            if rnd.random() < palm_p:
                for t in range(0, int(step), 9):
                    P.append((gx + 2.5 + t, gy + 2.0))
            gy += step
        gx += step
    acc.flush(name + "_b")
    if P:
        palms(name + "_palms", P[:900], (10, 15), seed)

def freeway(name, x0, x1, y, z=6.0, w=16.0, rz=0.0, origin=(0, 0)):
    r = root_at(name, (origin[0], origin[1], 0), rz)
    mesh_obj(name + "_deck", [{"lo": (x0, y - w / 2, z - 0.8), "hi": (x1, y + w / 2, z), "tile": 6}], ASPH, r)
    mesh_obj(name + "_rail", [((x0, y - w / 2 - 0.3, z), (x1, y - w / 2, z + 0.9)), ((x0, y + w / 2, z), (x1, y + w / 2 + 0.3, z + 0.9)),
                              ((x0, y - 0.15, z), (x1, y + 0.15, z + 0.8))], CONCRETE, r)
    mesh_obj(name + "_pil", [((px - 0.8, y - 3, 0), (px + 0.8, y + 3, z - 0.8)) for px in np.arange(x0 + 10, x1, 30)], CONCRETE, r)
    mesh_obj(name + "_lanes", [((x0, ly - 0.08, z + 0.005), (x1, ly + 0.08, z + 0.02)) for ly in (y - 4, y + 4)], LANE, r)
    return r

def traffic(name, x0, x1, y, z, n, f0, f1, lanes=(-6, -2, 2, 6), speed=60.0, lit=False, seed=3, jam=False):
    """cars driving along x on lanes (+y lanes go +x, -y lanes go -x)"""
    rnd = random.Random(seed); out = []
    for i in range(n):
        ln = lanes[i % len(lanes)]; d = 1 if ln > 0 else -1
        sx = rnd.uniform(x0, x1)
        r = la_car(f"{name}{i}", sx, y + ln, math.pi / 2 if d > 0 else -math.pi / 2, lit=lit)
        r.location.z = z
        v = (speed * rnd.uniform(0.8, 1.2) if not jam else rnd.uniform(0.0, 2.0)) / FPS
        out.append(r)
        r.keyframe_insert("location", frame=f0)
        r.location.x = sx + d * v * (f1 - f0); r.keyframe_insert("location", frame=f1)
        if r.animation_data and r.animation_data.action:
            for fc in action_fcurves(r):
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
    return out

def action_fcurves(ob):
    a = ob.animation_data.action
    try:
        return list(a.fcurves)
    except AttributeError:
        out = []
        for layer in a.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    out += list(cb.fcurves)
        return out

def hollywood_sign(x, y, z, s=1.0, rz=0.0):
    t = text3d("hwsign", "HOLLYWOOD", (x, y, z), 9.0 * s, mat_flat("hwwhite", C(246, 246, 242), emit=0.4), rot=(math.pi / 2, 0, rz))
    t.data.extrude = 0.4 * s
    return t

def ridge(name, y, x0, x1, z0, hmin, hmax, col, emit=0.25, seed=3, step=24.0, depth=60.0):
    rnd = random.Random(seed); b = []
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    x = x0
    while x < x1:
        t = (x - x0) / (x1 - x0)
        h = hmin + (hmax - hmin) * (0.5 + 0.25 * math.sin(t * 7 + ph[0]) + 0.17 * math.sin(t * 17 + ph[1]) + 0.08 * math.sin(t * 41 + ph[2]))
        b.append(((x, y, z0), (x + step, y + depth, z0 + h)))
        x += step
    o = mesh_obj(name, b, mat_flat(name + "_m", col, 0.02, emit=emit))
    return o

def valley_lights(name, x0, x1, y0, y1, z, seed=11, n=14000, grid=48.0, base=C(18, 16, 30)):
    """the sea of lights of Los Angeles seen from the hills"""
    rnd = random.Random(seed)
    mesh_obj(name + "_base", [((x0, y0, z - 1), (x1, y1, z))], mat_flat(name + "_bm", base, 0.02, emit=0.15))
    streets = []
    gx = x0
    while gx < x1:
        streets.append(((gx - 0.5, y0, z), (gx + 0.5, y1, z + 0.2))); gx += grid * rnd.uniform(0.8, 1.6)
    gy = y0 + 20
    while gy < y1:
        streets.append(((x0, gy - 0.5, z), (x1, gy + 0.5, z + 0.2))); gy += grid * rnd.uniform(0.6, 1.2)
    mesh_obj(name + "_st", streets, mat_emit(name + "_stm", (1.0, 0.5, 0.16), 0.9))
    cols = [mat_emit(name + "_w", (1.0, 0.82, 0.55), 4), mat_emit(name + "_o", (1.0, 0.55, 0.2), 4), mat_emit(name + "_c", (0.55, 0.8, 1.0), 3.5),
            mat_emit(name + "_r", (1.0, 0.25, 0.2), 3.5)]
    groups = [[] for _ in cols]
    for i in range(n):
        y = y0 + (y1 - y0) * (rnd.random() ** 1.6); x = rnd.uniform(x0, x1)
        if rnd.random() < 0.5:
            x = round((x - x0) / grid) * grid + x0 + rnd.uniform(-1.5, 1.5)
        s = 0.35 + (y - y0) * 0.0011
        k = 0 if rnd.random() < 0.55 else (1 if rnd.random() < 0.6 else (2 if rnd.random() < 0.7 else 3))
        groups[k].append(((x - s, y - s, z), (x + s, y + s, z + s * 1.4)))
    for i, (m, g) in enumerate(zip(cols, groups)):
        for j in range(0, len(g), 14000):
            o = mesh_obj(f"{name}_d{i}_{j}", g[j:j + 14000], m); o.visible_shadow = False
    return cols

def haze_band(name, y0, y1, x0, x1, z0, z1, col, n=4, a0=0.03):
    for i in range(n):
        y = y0 + (y1 - y0) * i / max(1, n - 1)
        o = mesh_obj(f"{name}{i}", [((x0, y, z0), (x1, y + 0.05, z1))], mat_emit(f"{name}m{i}", col, 1.0, alpha=a0 * (1 + i * 0.4)))
        o.visible_shadow = False

def neon_sign(name, txt, loc, size, mat, rz=0.0, plate=True, flicker_f=None):
    t = text3d(name, txt, loc, size, mat, rot=(math.pi / 2, 0, rz))
    if plate:
        hw = len(txt) * size * 0.33 + size * 0.3
        mesh_obj(name + "_pl", [((-hw, -size * 0.7, -0.06), (hw, size * 0.7, -0.03))], mat_flat("neonplate", C(20, 20, 24)), t)
    if flicker_f:
        hide(t, [(1, False), (flicker_f, True), (flicker_f + 2, False), (flicker_f + 4, True), (flicker_f + 7, False)])
    return t

def string_lights(name, p0, p1, sag=0.6, n=24, mats=None):
    mats = mats or [WARM_BULB]
    p0, p1 = Vector(p0), Vector(p1); groups = [[] for _ in mats]
    for i in range(n + 1):
        t = i / n; p = p0 + (p1 - p0) * t; p.z -= sag * 4 * t * (1 - t)
        groups[i % len(mats)].append(((p.x - 0.07, p.y - 0.07, p.z - 0.1), (p.x + 0.07, p.y + 0.07, p.z + 0.04)))
    wire = []
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        a = p0 + (p1 - p0) * t0; a.z -= sag * 4 * t0 * (1 - t0)
        wire.append(((a.x - 0.012, a.y - 0.012, a.z), (a.x + 0.012, a.y + 0.012, a.z + 0.02)))
    for k, (m, g) in enumerate(zip(mats, groups)):
        if g:
            o = mesh_obj(f"{name}_{k}", g, m); o.visible_shadow = False

def vintage_lamp(name, x, y, h=3.6, energy=260, col=(1.0, 0.72, 0.42), globe=True):
    g = mat_flat("lampgreen", C(36, 52, 44))
    mesh_obj(name + "_p", [((x - 0.07, y - 0.07, 0), (x + 0.07, y + 0.07, h)), ((x - 0.18, y - 0.18, 0), (x + 0.18, y + 0.18, 0.5)),
                           ((x - 0.12, y - 0.12, h - 0.05), (x + 0.12, y + 0.12, h + 0.05)), ((x - 0.1, y - 0.1, h + 0.55), (x + 0.1, y + 0.1, h + 0.65))], g)
    gl = mesh_obj(name + "_g", [((x - 0.2, y - 0.2, h + 0.05), (x + 0.2, y + 0.2, h + 0.55))], mat_emit(name + "_gm", col, 8))
    L = point((x, y, h + 0.3), energy, col, 0.2)
    return L, gl
