"""'Latarnie wszędzie dawno zgasły wytłumaczone w Minecrafcie' - December night in a Gotham-like Warszawa.
   New assets: night city kit (wet asphalt, snow banks, lit tenements, sodium lamps with light cones, Christmas lights,
   tram tracks + overhead wires), Warsaw trams (exterior + interior), Plac Trzech Krzyży (St. Alexander's rotunda,
   the two cross columns, St. John Nepomucene), Plac Unii Lubelskiej, Plac Grzybowski (All Saints' twin towers),
   the bar 'Newonce', On's attic, Ruda's flat, a rooftop over the skyline, the Vistula + Świętokrzyski bridge + PKiN,
   Instagram-style phone holograms, an AI robot, a coffin with a nail. Cast: On, Ruda, Piotr, Bartek.
   Snow is a per-frame particle mesh (frame_change_pre handler): flakes drift and fade in/out - no popping, no edges.
  & "E:\\blender.exe" --background --python latarnie_shots.py -- --shot 3 --frame 40
"""
import os, zlib
_k = open(os.path.join(KIT, "potop", "potop_shots.py"), encoding="utf-8").read()
exec(_k[:_k.rindex("# ===================================================================== shots")])

TAG_COL.update({"On": (0.45, 0.85, 1.0), "Ruda": (1.0, 0.45, 0.2), "Piotr": (0.55, 1.0, 0.45), "Bartek": (1.0, 0.85, 0.3),
                "Stalker": (1.0, 0.2, 0.2)})
cam_data.clip_end = 3000
for attr, val in (("taa_render_samples", 32), ("use_shadows", True)):
    try:
        setattr(scn.eevee, attr, val)
    except (AttributeError, TypeError):
        pass
try:
    scn.view_settings.look = "AgX - Punchy"
except TypeError:
    pass

def lin_keys(on=True):
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR" if on else "BEZIER"

def raytrace(on=True):
    try:
        scn.eevee.use_raytracing = on
        scn.eevee.ray_tracing_method = "SCREEN"
    except (AttributeError, TypeError):
        pass

# ===================================================================== bloom (compositor glare)
def bloom(strength=0.55, threshold=1.0, size=0.55):
    tree = bpy.data.node_groups.new("comp", "CompositorNodeTree")
    tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = tree.nodes.new("CompositorNodeRLayers"); gl = tree.nodes.new("CompositorNodeGlare"); out = tree.nodes.new("NodeGroupOutput")
    for k, v in (("Type", "Bloom"), ("Quality", "High"), ("Threshold", threshold), ("Strength", strength), ("Size", size)):
        try:
            gl.inputs[k].default_value = v
        except (KeyError, TypeError, ValueError):
            pass
    tree.links.new(rl.outputs["Image"], gl.inputs["Image"]); tree.links.new(gl.outputs["Image"], out.inputs[0])
    scn.compositing_node_group = tree
    return gl
BLOOM = bloom()

# ===================================================================== camera key log (snow fades out right in front of the lens)
CAMK = []
_cam_orig = cam
def cam(keys, lens=None):
    for f, cl, al in keys:
        CAMK.append((f, tuple(cl)))
    CAMK.sort(key=lambda k: k[0])
    _cam_orig(keys, lens)

def cam_at(f):
    if f <= CAMK[0][0]:
        return CAMK[0][1]
    for (f0, p0), (f1, p1) in zip(CAMK, CAMK[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / max(1e-6, f1 - f0)
            return tuple(a + (b - a) * t for a, b in zip(p0, p1))
    return CAMK[-1][1]

# ===================================================================== snow (smooth per-frame flakes)
SNOWS = []
FLAKE = mat_emit("flake", (0.92, 0.95, 1.0), 1.1)
_CORN = np.array([[sx, sy, sz] for sx in (-0.5, 0.5) for sy in (-0.5, 0.5) for sz in (-0.5, 0.5)], dtype=np.float32)
_CF = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]

def snow_fx(name, center, size, n=3000, flake=0.07, speed=1.0, drift=0.35, parent=None):
    """falling snow inside a box (center, size). Flakes wrap from bottom to top but shrink to nothing at both ends."""
    rnd = np.random.default_rng(zlib.crc32(name.encode()))
    c = np.array(center, np.float32); s = np.array(size, np.float32)
    base = rnd.uniform(-0.5, 0.5, (n, 3)).astype(np.float32) * s
    phase = rnd.uniform(0, 6.283, n).astype(np.float32)
    spd = (speed * rnd.uniform(0.7, 1.3, n)).astype(np.float32)
    fl = (flake * rnd.uniform(0.55, 1.35, n)).astype(np.float32)
    verts = np.zeros((n * 8, 3), np.float32)
    faces = [tuple(i * 8 + k for k in f) for i in range(n) for f in _CF]
    me = bpy.data.meshes.new(name); me.from_pydata(verts.tolist(), [], faces); me.materials.append(FLAKE)
    ob = link(bpy.data.objects.new(name, me))
    ob.visible_shadow = False
    if parent:
        ob.parent = parent
    ob.location = c
    def update(f):
        t = (f + 400) / FPS
        z = np.mod(base[:, 2] + s[2] / 2 - spd * t, s[2])
        u = z / s[2]
        k = np.clip(np.minimum(u, 1 - u) / 0.1, 0, 1)
        x = base[:, 0] + drift * np.sin(t * 0.8 + phase)
        y = base[:, 1] + drift * np.cos(t * 0.6 + phase * 1.7)
        p = np.stack([x, y, z - s[2] / 2], 1)
        if CAMK and not parent:
            cp = np.array(cam_at(f), np.float32) - c
            d = np.linalg.norm(p - cp, axis=1)
            k = k * np.clip((d - 2.5) / 3.0, 0, 1) * np.clip(d / 9.0, 0.4, 1.0)
        v = p[:, None, :] + _CORN[None] * (fl * k)[:, None, None]
        me.vertices.foreach_set("co", v.ravel()); me.update()
    SNOWS.append(update)
    update(1)
    return ob

def _snow_handler(scene, *a):
    for u in SNOWS:
        u(scene.frame_current)
bpy.app.handlers.frame_change_pre.append(_snow_handler)

# ===================================================================== materials
def mat_layers(name, w, h, fn_base, fn_emit=None, emit=3.0, rough=0.8, var=0.05):
    """pixel texture + separate emission map (lit windows glow, walls don't)"""
    base = [[None] * w for _ in range(h)]; em = [[(0, 0, 0)] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            c0 = fn_base(x, y); k = 1 + random.uniform(-var, var)
            base[y][x] = tuple(min(1, v * k) for v in c0)
            if fn_emit:
                em[y][x] = fn_emit(x, y)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = image(name + "_b", base); t.interpolation = "Closest"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    if fn_emit:
        te = nt.nodes.new("ShaderNodeTexImage"); te.image = image(name + "_e", em); te.interpolation = "Closest"
        nt.links.new(te.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m

def mat_r(name, col, rough=0.3, var=0.06, fn=None, w=16, h=16):
    m = mat_layers(name, w, h, fn or (lambda x, y: col), None, rough=rough, var=var)
    return m

LIT_W, LIT_C, DARKWIN = C(255, 196, 118), C(160, 196, 255), C(26, 30, 40)
def facade_lit(name, wall, frame, lit_p=0.38, cool_p=0.07, seed=1, emit=3.2, arch=False):
    """64x64 px = 8x8 window bays; use with tile=24 (one bay = 3 m). Random lit windows on a separate emission map."""
    rnd = random.Random(seed)
    lit = {(bx, by): (LIT_W if r < lit_p else LIT_C if r < lit_p + cool_p else None)
           for bx in range(8) for by in range(8) for r in [rnd.random()]}
    def kind(x, y):
        bx, by, ix, iy = x // 8, y // 8, x % 8, y % 8
        if 2 <= ix <= 5 and 1 <= iy <= 6:
            if arch and iy == 1 and ix in (2, 5):
                return "frame", None
            return "win", lit[(bx, by)]
        if (1 <= ix <= 6 and iy in (0, 7)) or (ix in (1, 6) and 1 <= iy <= 6):
            return "frame", None
        return "wall", None
    def fb(x, y):
        k, l = kind(x, y)
        return wall if k == "wall" else frame if k == "frame" else (tuple(v * 0.55 for v in l) if l else DARKWIN)
    def fe(x, y):
        k, l = kind(x, y)
        return l if (k == "win" and l) else (0, 0, 0)
    return mat_layers(name, 64, 64, fb, fe, emit=emit, var=0.04)

FAC = [facade_lit("fac0", C(214, 196, 160), C(236, 228, 210), seed=1), facade_lit("fac1", C(196, 150, 120), C(232, 220, 200), seed=2),
       facade_lit("fac2", C(150, 156, 164), C(210, 212, 214), seed=3), facade_lit("fac3", C(224, 186, 176), C(244, 236, 226), seed=4, arch=True),
       facade_lit("fac4", C(176, 170, 140), C(226, 222, 200), seed=5), facade_lit("fac5", C(96, 92, 96), C(150, 146, 150), seed=6, lit_p=0.3)]
OFFICE = facade_lit("office", C(40, 46, 56), C(70, 80, 96), lit_p=0.55, cool_p=0.3, seed=7, emit=2.6)
GLASS_T = mat_layers("glasst", 32, 32, lambda x, y: C(34, 48, 66) if x % 4 and y % 3 else C(80, 96, 110),
                     lambda x, y: (C(190, 220, 255) if (zlib.crc32(bytes([y // 3, x // 8])) % 100) < 55 else (0, 0, 0)) if x % 4 and y % 3 else (0, 0, 0), emit=2.2, rough=0.25)
ASPHALT = mat_r("asphalt", None, 0.32, 0.05, lambda x, y: C(34, 35, 40) if random.random() > 0.12 else C(52, 54, 60))
SLUSH = mat_r("slush", None, 0.45, 0.05, lambda x, y: C(120, 122, 130) if random.random() > 0.3 else C(170, 172, 180))
SIDEWALK = mat_r("sidewalk", None, 0.7, 0.04, lambda x, y: C(206, 210, 220) if random.random() > 0.35 else C(120, 120, 126))
SNOWGR = mat_r("snowground", None, 0.75, 0.03, lambda x, y: C(232, 238, 248) if random.random() > 0.15 else C(214, 222, 236))
SNOWM = mat_r("snowm", C(240, 244, 252), 0.6, 0.03)
RAIL = mat_r("rail", C(150, 156, 166), 0.25, 0.04)
POLE = mat_r("pole", C(38, 42, 44), 0.5, 0.05)
POLEG = mat_r("poleg", C(46, 66, 56), 0.5, 0.05)
LAMP_ON = mat_emit("lampon", (1.0, 0.62, 0.26), 14)
LAMP_WH = mat_emit("lampwh", (1.0, 0.9, 0.78), 12)
LAMP_OFF = mat_flat("lampoff", C(52, 48, 42))
CONE = mat_emit("lampcone", (1.0, 0.7, 0.4), 0.9, alpha=0.035)
XMAS = mat_emit("xmas", (1.0, 0.82, 0.45), 9)
XMAS_C = [mat_emit(f"xmasc{i}", c, 8) for i, c in enumerate([(1, 0.2, 0.2), (0.3, 1, 0.4), (0.3, 0.5, 1), (1, 0.8, 0.2)])]
STUCCO = mat_tex("stucco", 16, 16, None, 0.04, lambda x, y: C(206, 200, 184) if y % 8 == 0 or (x + (8 if (y // 8) % 2 else 0)) % 16 == 0 else C(236, 232, 218))
STATUE = mat_tex("statue", 8, 8, None, 0.18, lambda x, y: C(150, 146, 136) if random.random() > 0.3 else C(118, 114, 106))
GILT = mat_flat("gilt", C(255, 200, 80), 0.1, emit=2.5)
BRICK = mat_tex("brick", 16, 16, None, 0.08, lambda x, y: C(60, 56, 56) if y % 4 == 0 or (x + (4 if (y // 4) % 2 else 0)) % 8 == 0 else C(130, 56, 44))
NEON_P = mat_emit("neonp", (1.0, 0.25, 0.75), 9)
NEON_B = mat_emit("neonb", (0.25, 0.6, 1.0), 8)
NEON_R = mat_emit("neonr", (1.0, 0.15, 0.15), 9)
SCREEN_D = mat_emit("screend", (0.02, 0.02, 0.03), 1.0)
UI_W = mat_emit("uiw", (1, 1, 1), 2.0)
UI_G = mat_emit("uig", (0.55, 0.55, 0.6), 1.6)
UI_BLUE = mat_emit("uiblue", (0.3, 0.5, 1.0), 2.2)
UI_BUB = mat_emit("uibub", (0.22, 0.22, 0.26), 1.0)
CAR_COLS = [mat_r(f"car{i}", c, 0.3) for i, c in enumerate([C(150, 20, 24), C(30, 50, 100), C(200, 200, 204), C(30, 30, 32), C(90, 96, 100)])]
HEADL = mat_emit("headl", (1, 0.95, 0.85), 12)
TAILL = mat_emit("taill", (1, 0.05, 0.05), 8)
TRAM_Y = mat_r("tramy", C(236, 186, 24), 0.35)
TRAM_R = mat_r("tramr", C(196, 26, 34), 0.35)
TRAM_WIN = mat_emit("tramwin", (1.0, 0.92, 0.75), 1.6)
TRAM_ROOF = mat_r("tramroof", C(170, 174, 180), 0.5)
SEAT_R = mat_r("seatr", C(176, 22, 30), 0.6)
RAIL_Y = mat_r("raily", C(240, 196, 20), 0.35)
FLOOR_T = mat_r("floort", C(90, 92, 98), 0.7)
WATER_N = mat_r("watern", None, 0.08, 0.03, lambda x, y: C(16, 22, 30) if random.random() > 0.2 else C(26, 34, 44))
ICE = mat_r("icefloe", C(214, 226, 240), 0.5)
WOODD = mat_r("woodd", C(70, 46, 30), 0.6)

# ===================================================================== geometry helpers
def beam(name, p0, p1, t, mat, parent=None):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    ob = mesh_obj(name, [((-t / 2, -t / 2, 0), (t / 2, t / 2, d.length))], mat, parent, p0)
    ob.rotation_mode = "QUATERNION"; ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    return ob

def disc(cx, cy, r, z0, z1, step=1.0):
    out = []
    n = int(math.ceil(r / step))
    for i in range(-n, n):
        xm = (i + 0.5) * step
        if abs(xm) >= r:
            continue
        h = round(math.sqrt(r * r - xm * xm) / step) * step
        if h > 0:
            out.append(((cx + i * step, cy - h, z0), (cx + (i + 1) * step, cy + h, z1)))
    return out

def snowy(boxes, side_slot=0, top_slot=1):
    return [{"lo": a, "hi": b, "slots": {"+Z": top_slot}, "slot": side_slot, "tile": 1} for a, b in boxes]

def boxes_tile(boxes, tile):
    return [{"lo": a, "hi": b, "tile": tile} for a, b in boxes]

def root_at(name, loc=(0, 0, 0), rz=0.0):
    r = link(bpy.data.objects.new(name, None)); r.location = loc; r.rotation_euler.z = rz
    return r

# ===================================================================== world / light
def night(moon_e=0.25, glow=(0.12, 0.07, 0.05), top=(0.004, 0.006, 0.016), strength=1.0):
    sky(top, glow, None, strength)
    s = sun(moon_e, (0.55, 0.66, 1.0), 38, 150, angle=0.8)
    return s

def haze(y0, y1, x0=-300, x1=300, col=(0.07, 0.07, 0.1), n=4, a0=0.035, zmax=40, name="haze"):
    for i in range(n):
        y = y0 + (y1 - y0) * i / max(1, n - 1)
        mesh_obj(f"{name}{i}", [((x0, y, -1), (x1, y + 0.01, zmax))], mat_emit(f"{name}m{i}", col, 1.0, alpha=a0 * (1 + i * 0.5)))

def ground_fog(cx, cy, size, z=0.35, a=0.06, col=(0.55, 0.55, 0.62), name="gfog"):
    for i, (zz, aa) in enumerate(((z, a), (z + 0.6, a * 0.6))):
        mesh_obj(f"{name}{i}", [((cx - size, cy - size, zz), (cx + size, cy + size, zz + 0.01))], mat_emit(f"{name}m{i}", col, 0.8, alpha=aa))

# ===================================================================== street furniture
LAMPS = []
def street_lamp(x, y, toward=(0, -1), h=7.0, warm=True, energy=420, name="lamp", shadow=False, cone=True, tulip=False, light=True):
    a = math.atan2(toward[1], toward[0])
    r = root_at(name, (x, y, 0), a)
    mesh_obj(name + "_p", [((-0.1, -0.1, 0), (0.1, 0.1, h)), ((-0.22, -0.22, 0), (0.22, 0.22, 0.9)), ((0, -0.06, h - 0.22), (1.3, 0.06, h - 0.1)),
                           ((0.95, -0.3, h - 0.42), (1.75, 0.3, h - 0.14))], POLE, r)
    glow = mesh_obj(name + "_g", [((1.0, -0.25, h - 0.48), (1.7, 0.25, h - 0.42))], LAMP_ON if warm else LAMP_WH, r)
    hx, hy = x + 1.35 * math.cos(a), y + 1.35 * math.sin(a)
    L = None
    if light:
        L = point((hx, hy, h - 0.8), energy, (1.0, 0.62, 0.3) if warm else (1.0, 0.88, 0.75), 0.25)
        L.data.use_shadow = shadow
    cn = None
    if cone:
        lay = []
        for k in range(6):
            z1 = h - 0.48 - k * (h - 0.5) / 6; z0 = z1 - (h - 0.5) / 6
            w = 0.3 + 0.38 * (k + 1)
            lay.append(((1.35 - w, -w, max(0.0, z0)), (1.35 + w, w, z1)))
        cn = mesh_obj(name + "_c", lay, CONE, r)
    if tulip:
        dots = []
        for k in range(7):
            rr = 0.25 + k * 0.12; zz = h - 3.4 + k * 0.42
            for j in range(12):
                aa = j / 12 * 2 * math.pi
                dots.append(((rr * math.cos(aa) - 0.04, rr * math.sin(aa) - 0.04, zz), (rr * math.cos(aa) + 0.04, rr * math.sin(aa) + 0.04, zz + 0.08)))
        mesh_obj(name + "_t", dots, XMAS, r)
    lp = Char(); lp.root = r; lp.glow = glow; lp.light = L; lp.cone = cn; lp.energy = energy
    LAMPS.append(lp)
    return lp

def lamp_off(lp, f):
    """sputter and go dark at frame f"""
    if lp.light:
        d = lp.light.data
        for ff, e in ((1, lp.energy), (f - 1, lp.energy), (f, 0), (f + 3, lp.energy * 0.7), (f + 5, 0)):
            d.energy = e; d.keyframe_insert("energy", frame=max(1, ff))
    for ob in (lp.glow, lp.cone):
        if ob:
            hide(ob, [(1, False), (f, True), (f + 3, False), (f + 5, True)])

def garland(name, p0, p1, sag=0.7, n=26, mat=None, size=0.07):
    p0, p1 = Vector(p0), Vector(p1); b = []
    for i in range(n + 1):
        t = i / n; p = p0 + (p1 - p0) * t; p.z -= sag * 4 * t * (1 - t)
        b.append(((p.x - size, p.y - size, p.z - size), (p.x + size, p.y + size, p.z + size)))
    return mesh_obj(name, b, mat or XMAS)

def bench(x, y, rz=0.0, name="bench"):
    r = root_at(name, (x, y, 0), rz)
    mesh_obj(name + "_w", [((-1.0, -0.25, 0.45), (1.0, 0.25, 0.52)), ((-1.0, 0.2, 0.52), (1.0, 0.27, 1.0))], WOODD, r)
    mesh_obj(name + "_i", [((-0.9, -0.25, 0), (-0.8, 0.27, 0.45)), ((0.8, -0.25, 0), (0.9, 0.27, 0.45))], POLE, r)
    mesh_obj(name + "_s", [((-1.0, -0.25, 0.52), (1.0, 0.2, 0.56)), ((-1.0, 0.2, 1.0), (1.0, 0.27, 1.05))], SNOWM, r)
    return r

def car(name, x, y, rz=0.0, col=None, lit=False, snow=True):
    r = root_at(name, (x, y, 0), rz)
    m = col or random.choice(CAR_COLS)
    mesh_obj(name + "_b", [((-0.9, -2.1, 0.3), (0.9, 2.1, 1.05)), ((-0.8, -1.0, 1.05), (0.8, 1.2, 1.55))], [m], r)
    mesh_obj(name + "_w", [((-0.82, -1.02, 1.1), (0.82, 1.22, 1.5))], GLASS_DARK, r)
    mesh_obj(name + "_wh", [((-0.95, y0 - 0.35, 0), (0.95, y0 + 0.35, 0.55)) for y0 in (-1.3, 1.3)], BLACK, r)
    if snow:
        mesh_obj(name + "_s", [((-0.8, -1.0, 1.55), (0.8, 1.2, 1.7)), ((-0.9, -2.1, 1.05), (0.9, -1.0, 1.12)), ((-0.9, 1.2, 1.05), (0.9, 2.1, 1.12))], SNOWM, r)
    if lit:
        mesh_obj(name + "_hl", [((x0 - 0.2, -2.12, 0.7), (x0 + 0.2, -2.08, 0.88)) for x0 in (-0.6, 0.6)], HEADL, r)
        mesh_obj(name + "_tl", [((x0 - 0.2, 2.08, 0.75), (x0 + 0.2, 2.12, 0.9)) for x0 in (-0.6, 0.6)], TAILL, r)
    return r

def snowbanks(x0, x1, y, w=0.9, name="banks", axis="x", seed=3):
    rnd = random.Random(seed); b = []
    t = x0
    while t < x1:
        L = rnd.uniform(1.0, 2.6); hh = rnd.uniform(0.25, 0.6)
        if axis == "x":
            b.append(((t, y - w / 2, 0.0), (t + L, y + w / 2, hh)))
        else:
            b.append(((y - w / 2, t, 0.0), (y + w / 2, t + L, hh)))
        t += L * rnd.uniform(0.7, 1.0)
    return mesh_obj(name, b, SNOWM)

TRACKBED = mat_r("trackbed", None, 0.4, 0.04, lambda x, y: C(70, 72, 78) if y % 4 else C(110, 110, 116))
def road(name, x0, x1, y0, y1, tracks=False, wires=False, origin=(0, 0, 0), rz=0.0):
    """asphalt road along local x with slushy wheel lines; optional tram tracks (+ overhead wires) in the middle"""
    r = root_at(name + "_root", origin, rz)
    cy = (y0 + y1) / 2
    if tracks:
        mesh_obj(name, [{"lo": (x0, y0, -0.4), "hi": (x1, cy - 2.6, 0.0), "tile": 2.0}, {"lo": (x0, cy + 2.6, -0.4), "hi": (x1, y1, 0.0), "tile": 2.0}], ASPHALT, r)
        rails = []
        for ty in (cy - 1.6, cy + 1.6):
            for d in (-0.72, 0.72):
                rails.append(((x0, ty + d - 0.05, 0.0), (x1, ty + d + 0.05, 0.06)))
        mesh_obj(name + "_rails", rails, RAIL, r)
        mesh_obj(name + "_bed", [{"lo": (x0, cy - 2.6, -0.4), "hi": (x1, cy + 2.6, 0.0), "tile": 1.0}], TRACKBED, r)
        if wires:
            w = [((x0, ty - 0.025, 6.2), (x1, ty + 0.025, 6.26)) for ty in (cy - 1.6, cy + 1.6)]
            for px in np.arange(x0 + 5, x1, 30):
                w.append(((px - 0.02, y0 + 0.4, 6.4), (px + 0.02, y1 - 0.4, 6.45)))
            mesh_obj(name + "_wires", w, POLE, r)
            mesh_obj(name + "_wpoles", [((px - 0.12, yy - 0.12, 0), (px + 0.12, yy + 0.12, 7.2)) for px in np.arange(x0 + 5, x1, 30) for yy in (y0 + 0.4, y1 - 0.4)], POLE, r)
    else:
        mesh_obj(name, [{"lo": (x0, y0, -0.4), "hi": (x1, y1, 0.0), "tile": 2.0}], ASPHALT, r)
    sl = [((x0, ly - 0.45, 0.0), (x1, ly + 0.45, 0.012)) for ly in ((y0 + 1.2, y1 - 1.2) if tracks else (y0 + 1.2, cy - 1.2, cy + 1.2, y1 - 1.2))]
    mesh_obj(name + "_slush", [{"lo": a, "hi": b, "tile": 2} for a, b in sl], SLUSH, r)
    return r

def sidewalk(name, x0, x1, y0, y1, origin=(0, 0, 0), rz=0.0):
    r = root_at(name + "_root", origin, rz)
    mesh_obj(name, [{"lo": (x0, y0, -0.4), "hi": (x1, y1, 0.15), "tile": 1.0}], SIDEWALK, r)
    return r

# ===================================================================== buildings
SNOWROOF = SNOWM
def building(name, x0, x1, y0, depth, h, fac, rz=0.0, origin=None, shop=None, mansard=True, sills=True, cornice=True, tile=24, z0=0.0):
    """tenement with its front on local -Y at y0 (built around origin, rotated by rz). shop = (material) for a lit ground floor."""
    r = root_at(name, origin or (0, 0, 0), rz)
    mesh_obj(name + "_m", [{"lo": (x0, y0, z0), "hi": (x1, y0 + depth, h), "tile": tile, "slots": {"+Z": 1}}], [fac, SNOWROOF], r)
    det = []
    if cornice:
        det.append(((x0 - 0.3, y0 - 0.45, h - 0.6), (x1 + 0.3, y0 + depth, h)))
    if sills:
        for z in range(6, int(h) - 1, 3):
            det.append(((x0, y0 - 0.16, z - 0.12), (x1, y0, z)))
    if det:
        mesh_obj(name + "_d", [{"lo": a, "hi": b, "slots": {"+Z": 1}, "tile": 1} for a, b in det], [TRIM, SNOWROOF], r)
    if mansard:
        rf = []
        for k in range(3):
            rf.append(((x0 + 0.5 + k * 0.7, y0 + 0.5 + k * 0.9, h + k * 0.9), (x1 - 0.5 - k * 0.7, y0 + depth - 0.5 - k * 0.9, h + (k + 1) * 0.9)))
        mesh_obj(name + "_r", [{"lo": a, "hi": b, "slots": {"+Z": 1}, "tile": 1} for a, b in rf], [mat_flat("slate", C(60, 62, 70)), SNOWROOF], r)
        dorm = [((x - 0.5, y0 + 0.75, h + 0.2), (x + 0.5, y0 + 1.0, h + 1.3)) for x in np.arange(x0 + 2.5, x1 - 1.5, 4.0)]
        mesh_obj(name + "_dw", dorm, [random.choice([GLASS_LIT, GLASS_DARK])], r)
    if shop:
        mesh_obj(name + "_s", [{"lo": (x0, y0 - 0.08, 0), "hi": (x1, y0 + 0.2, 3.4), "tile": 6}], shop, r)
    return r

SHOPS = [mat_layers(f"shop{i}", 32, 16, (lambda c: lambda x, y: C(40, 38, 40) if (y < 3 or x % 16 in (0, 1) or y > 13) else c)(cc),
                    (lambda c: lambda x, y: (0, 0, 0) if (y < 3 or x % 16 in (0, 1) or y > 13) else c)(cc), emit=2.0)
         for i, cc in enumerate([C(255, 214, 150), C(200, 230, 255), C(255, 190, 120), C(255, 240, 220)])]

def street_row(name, x0, x1, y, rz=0.0, origin=(0, 0, 0), hmin=15, hmax=24, depth=12, seed=1, shops=True):
    rnd = random.Random(seed); x = x0; k = 0
    while x < x1 - 4:
        w = min(rnd.choice([12, 15, 18]), x1 - x)
        h = rnd.choice(range(hmin, hmax + 1, 3))
        building(f"{name}{k}", x, x + w, y, depth, h, FAC[rnd.randrange(len(FAC) - 1)], rz, origin,
                 shop=SHOPS[rnd.randrange(4)] if shops and rnd.random() < 0.7 else None, mansard=rnd.random() < 0.7)
        x += w; k += 1

# ===================================================================== characters
OUTFITS.update({
    "hoodie_k": dict(main=C(30, 30, 34), sleeve=C(30, 30, 34), pants=C(34, 34, 40), boots=C(226, 226, 226)),
    "hoodie_r": dict(main=C(190, 26, 34), sleeve=C(190, 26, 34), pants=C(46, 56, 90), boots=C(236, 236, 236)),
    "sweater":  dict(main=C(226, 214, 190), sleeve=C(226, 214, 190), pants=C(46, 56, 90), boots=C(60, 40, 30)),
    "parka":    dict(main=C(84, 96, 62), sleeve=C(84, 96, 62), pants=C(50, 62, 96), boots=C(70, 50, 34)),
    "puffer":   dict(main=C(150, 156, 168), sleeve=C(150, 156, 168), pants=C(30, 30, 36), boots=C(240, 240, 240)),
    "coat_k":   dict(main=C(40, 40, 46), sleeve=C(40, 40, 46), pants=C(36, 36, 42), boots=C(24, 24, 24)),
    "coat_c":   dict(main=C(150, 110, 70), sleeve=C(150, 110, 70), pants=C(50, 50, 56), boots=C(40, 30, 24)),
    "coat_g":   dict(main=C(96, 100, 110), sleeve=C(96, 100, 110), pants=C(40, 40, 46), boots=C(30, 30, 30)),
    "coat_n":   dict(main=C(36, 44, 74), sleeve=C(36, 44, 74), pants=C(40, 40, 46), boots=C(30, 24, 20)),
})
_bf_orig = body_front
def body_front(name, outfit):
    if outfit not in ("hoodie_k", "hoodie_r", "sweater", "parka", "puffer", "coat_k", "coat_c", "coat_g", "coat_n"):
        return _bf_orig(name, outfit)
    m = OUTFITS[outfit]["main"]; dk = tuple(v * 0.7 for v in m); g = [[m] * 8 for _ in range(12)]
    if outfit.startswith("hoodie"):
        for y in range(0, 4):
            g[y][2] = g[y][5] = C(232, 232, 232)
        g[0] = [dk, dk, C(232, 232, 232), dk, dk, C(232, 232, 232), dk, dk]
        for y in (7, 8, 9):
            for x in range(1, 7):
                g[y][x] = dk
        g[11] = [dk] * 8
    elif outfit == "sweater":
        for y in (3, 6, 9):
            g[y] = [C(200, 60, 60) if x % 2 else C(250, 250, 250) for x in range(8)]
    elif outfit == "puffer":
        for y in (2, 5, 8, 11):
            g[y] = [dk] * 8
        for y in range(12):
            g[y][3] = C(60, 60, 66)
    elif outfit == "parka":
        for y in range(12):
            g[y][3] = dk
        for y in (7, 8):
            g[y][1] = g[y][2] = g[y][5] = g[y][6] = dk
        g[0] = [C(200, 180, 150)] * 8
    else:
        for y in range(12):
            g[y][3] = dk
        for y in (2, 5, 8):
            g[y][4] = C(30, 30, 30)
        g[0][2] = g[0][5] = C(200, 200, 200)
    return image(name + "_bodyF", g)

def set_face_pixels(c, pts):
    """recolour face pixels: pts = [(x, y_from_top, rgb)]"""
    ob = c.head; m = [mm for mm in ob.data.materials if mm.name.startswith(c.name + "_face")][0]
    img = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][0].image
    a = np.array(img.pixels[:], np.float32).reshape(8, 8, 4)
    for x, y, col in pts:
        a[7 - y, x, :3] = col
    img.pixels.foreach_set(a.ravel()); img.pack()

def hood_up(c, col):
    hm = mat_flat(c.name + "_hood", col)
    return mesh_obj(c.name + "_hoodup", [((-0.3, -0.27, 0.46), (0.3, 0.31, 0.58)), ((-0.31, -0.25, -0.04), (-0.25, 0.31, 0.5)),
                                        ((0.25, -0.25, -0.04), (0.31, 0.31, 0.5)), ((-0.3, 0.25, -0.06), (0.3, 0.33, 0.5))], hm, c.head)

def snapback(c, col=C(20, 20, 22)):
    m = mat_flat(c.name + "_capm", col)
    return mesh_obj(c.name + "_snap", [((-0.29, -0.29, 0.56), (0.29, 0.3, 0.72)), ((-0.25, -0.52, 0.56), (0.25, -0.28, 0.61))], m, c.head)

def beanie(c, col):
    m = mat_flat(c.name + "_bean", col)
    return mesh_obj(c.name + "_beanie", [((-0.28, -0.28, 0.4), (0.28, 0.28, 0.66)), ((-0.29, -0.29, 0.36), (0.29, 0.29, 0.46)), ((-0.08, -0.08, 0.66), (0.08, 0.08, 0.76))], m, c.head)

def scarf(c, col):
    return mesh_obj(c.name + "_scarf", [((-0.28, -0.16, 0.62), (0.28, 0.16, 0.8)), ((0.06, -0.18, 0.2), (0.2, -0.13, 0.66))], mat_flat(c.name + "_scf", col), c.body)

def on_char(name="On", pos=(0, 0, 0), tag="On", hood=True):
    c = make_char(name, "hoodie_k", pos, 0, hair=C(34, 28, 24), eye=C(66, 52, 40), skin=C(224, 188, 160), beard=C(48, 38, 32), tag=tag, tag_z=3.0)
    if hood:
        hood_up(c, C(36, 36, 40))
    snapback(c)
    return c

def red_eyes(c, f0=1):
    e = mesh_obj(c.name + "_redeyes", [((-0.2, -0.262, 0.27), (-0.08, -0.25, 0.33)), ((0.08, -0.262, 0.27), (0.2, -0.25, 0.33))], NEON_R, c.head)
    hide(e, [(1, True), (f0, False)])
    return e

def ruda(name="Ruda", pos=(0, 0, 0), tag="Ruda", outfit="hoodie_r"):
    hair = C(206, 86, 32)
    c = make_char(name, outfit, pos, 0, hair=hair, eye=C(60, 150, 90), skin=C(240, 206, 182), long_hair=True, tag=tag, tag_z=2.75)
    set_face_pixels(c, [(1, 4, C(214, 150, 120)), (2, 4, C(214, 150, 120)), (5, 4, C(214, 150, 120)), (6, 4, C(214, 150, 120)),
                        (3, 5, C(190, 70, 80)), (4, 5, C(190, 70, 80))])
    hm = mat_flat(name + "_hairb", hair)
    mesh_obj(name + "_hairback", [((-0.27, 0.2, -0.5), (0.27, 0.3, 0.52)), ((-0.3, -0.05, -0.42), (-0.25, 0.3, 0.5)), ((0.25, -0.05, -0.42), (0.3, 0.3, 0.5)),
                                  ((-0.27, -0.27, 0.44), (0.27, 0.27, 0.54))], hm, c.head)
    if outfit == "hoodie_r":
        mesh_obj(name + "_hooddown", [((-0.24, 0.12, 0.58), (0.24, 0.24, 0.8))], mat_flat(name + "_hd", C(170, 22, 30)), c.body)
    c.root.scale = (0.95, 0.95, 0.95)
    return c

def piotr(name="Piotr", pos=(0, 0, 0), tag="Piotr"):
    c = make_char(name, "parka", pos, 0, hair=C(110, 76, 44), eye=C(70, 100, 150), tag=tag, tag_z=2.95)
    beanie(c, C(214, 160, 36)); scarf(c, C(40, 90, 150))
    return c

def bartek(name="Bartek", pos=(0, 0, 0), tag="Bartek"):
    c = make_char(name, "puffer", pos, 0, hair=C(226, 196, 120), eye=C(70, 110, 170), grin=True, tag=tag, tag_z=2.85)
    c.root.scale = (1.08, 1.08, 1.08)
    return c

def passer(i, pos=(0, 0, 0)):
    rnd = random.Random(i * 31)
    o = rnd.choice(["coat_k", "coat_c", "coat_g", "coat_n", "puffer", "parka"])
    c = make_char(f"Ludz{i}", o, pos, 0, hair=rnd.choice([C(40, 30, 24), C(120, 80, 40), C(200, 170, 110), C(60, 60, 60)]),
                  eye=rnd.choice([C(60, 90, 140), C(70, 60, 40)]), long_hair=rnd.random() < 0.4, beard=rnd.choice([None, None, C(60, 46, 36)]))
    k = rnd.random()
    if k < 0.35:
        beanie(c, rnd.choice([C(180, 40, 40), C(40, 60, 120), C(220, 220, 220), C(60, 60, 60)]))
    elif k < 0.55:
        top_hat(c) if rnd.random() < 0.1 else cap(c, rnd.choice([C(30, 30, 30), C(80, 60, 40)]))
    if rnd.random() < 0.5:
        scarf(c, rnd.choice([C(170, 30, 40), C(230, 200, 60), C(40, 90, 150), C(220, 220, 220)]))
    return c

def statueify(c, mat=STATUE):
    for ob in [c.root] + list(c.root.children_recursive):
        if ob.type == "MESH":
            for i in range(len(ob.data.materials)):
                ob.data.materials[i] = mat

def phone_in_hand(c, arm="R", glow=True):
    a = c.armR if arm == "R" else c.armL
    p = mesh_obj(c.name + "_phone", [((-0.09, -0.16, -0.7), (0.09, -0.12, -0.42), 0), ((-0.075, -0.165, -0.68), (0.075, -0.16, -0.44), 1)],
                 [BLACK, mat_emit("phglow", (0.75, 0.85, 1.0), 2.5)], a)
    return p

def heart_bar(c, n=10, z=3.35, lose_at=None, keep=3):
    """Minecraft health bar over a character; at lose_at the hearts after `keep` turn grey"""
    hs = []
    hb = root_at(c.name + "_hb")
    con = hb.constraints.new("COPY_LOCATION"); con.target = c.root
    con = hb.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_NEGATIVE_Y"; con.up_axis = "UP_Z"
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.2
        hr = heart_obj(f"{c.name}_hp{i}", hb, (x, 0, z), HEART); hr.scale = (0.28, 0.28, 0.28)
        hs.append(hr)
        if lose_at and i >= keep:
            hg = heart_obj(f"{c.name}_hg{i}", hb, (x, 0, z), HEART_G); hg.scale = (0.28, 0.28, 0.28)
            hide(hr, [(1, False), (lose_at + (n - i), True)]); hide(hg, [(1, True), (lose_at + (n - i), False)])
            hs.append(hg)
    c.hb = hb
    return hs

# ===================================================================== Plac Trzech Krzyży
def gold_cross(name, loc, s=1.0, parent=None):
    return mesh_obj(name, [((-0.09 * s, -0.09 * s, 0), (0.09 * s, 0.09 * s, 1.7 * s)), ((-0.5 * s, -0.09 * s, 1.05 * s), (0.5 * s, 0.09 * s, 1.25 * s))], GILT, parent, loc)

def cross_column(name, x, y, h=11.0):
    mesh_obj(name + "_b", snowy([((x - 1.1, y - 1.1, 0), (x + 1.1, y + 1.1, 0.6)), ((x - 0.8, y - 0.8, 0.6), (x + 0.8, y + 0.8, 2.6)),
                                 ((x - 0.95, y - 0.95, 2.6), (x + 0.95, y + 0.95, 2.9))]), [STUCCO, SNOWM])
    mesh_obj(name + "_s", [((x - 0.42, y - 0.42, 2.9), (x + 0.42, y + 0.42, h - 0.6))], STUCCO)
    mesh_obj(name + "_c", snowy([((x - 0.62, y - 0.62, h - 0.6), (x + 0.62, y + 0.62, h))]), [STUCCO, SNOWM])
    gold_cross(name + "_x", (x, y, h), 1.0)
    sp = bpy.data.lights.new(name + "_spot", "SPOT"); sp.energy = 1400; sp.color = (1.0, 0.85, 0.6); sp.spot_size = math.radians(18); sp.shadow_soft_size = 0.2
    o = link(bpy.data.objects.new(name + "_spot", sp)); o.location = (x, y - 6, 0.5)
    o.rotation_euler = (Vector((x, y, h)) - Vector((x, y - 6, 0.5))).to_track_quat("-Z", "Y").to_euler()

def nepomucen(x, y, rz=0.0, name="Nepomucen"):
    """St. John Nepomucene on his pedestal: cassock, biretta, cross in his arms, halo of five stars"""
    mesh_obj(name + "_ped", snowy([((x - 1.0, y - 1.0, 0), (x + 1.0, y + 1.0, 0.5)), ((x - 0.75, y - 0.75, 0.5), (x + 0.75, y + 0.75, 2.6)),
                                   ((x - 0.9, y - 0.9, 2.6), (x + 0.9, y + 0.9, 2.85))]), [STATUE, SNOWM])
    mesh_obj(name + "_crest", [((x - 0.4, y - 0.78, 1.1), (x + 0.4, y - 0.74, 2.1))], mat_flat("crestst", C(128, 124, 116)))
    c = make_char(name, "habit", (x, y, 2.85), rz, hair=C(60, 60, 60), beard=C(60, 60, 60))
    long_skirt(c, C(40, 40, 40))
    mesh_obj(name + "_biretta", [((-0.27, -0.27, 0.46), (0.27, 0.27, 0.64)), ((-0.06, -0.06, 0.64), (0.06, 0.06, 0.74))], BLACK, c.head)
    mesh_obj(name + "_cape", [((-0.34, -0.17, 0.35), (0.34, 0.2, 0.78))], BLACK, c.body)
    arm_fwd(c.armL, [(1, 1.2)]); arm_fwd(c.armR, [(1, 1.0)]); arm_in(c, 1, 0.5)
    mesh_obj(name + "_cross", [((-0.035, -0.035, -0.3), (0.035, 0.035, 0.9)), ((-0.25, -0.035, 0.45), (0.25, 0.035, 0.55))], STATUE, c.armR, (0, -0.25, -0.62))
    mesh_obj(name + "_ribbon", [((0.0, -0.3, -0.7), (0.05, -0.26, -0.1))], mat_flat("ribst", C(110, 106, 100)), c.armR)
    statueify(c)
    stars = []
    for i in range(5):
        a = math.radians(-60 + i * 30)
        sx, sz = 0.5 * math.sin(a), 0.62 + 0.3 * math.cos(a)
        stars += [((sx - 0.09, 0.3, sz - 0.03), (sx + 0.09, 0.34, sz + 0.03)), ((sx - 0.03, 0.3, sz - 0.09), (sx + 0.03, 0.34, sz + 0.09))]
    ring = [((0.52 * math.sin(math.radians(a)) - 0.02, 0.32, 0.3 + 0.52 * math.cos(math.radians(a)) - 0.02), (0.52 * math.sin(math.radians(a)) + 0.02, 0.34, 0.3 + 0.52 * math.cos(math.radians(a)) + 0.02)) for a in range(-80, 81, 8)]
    halo = mesh_obj(name + "_halo", stars + ring, GILT, c.head)
    sp = bpy.data.lights.new(name + "_spot", "SPOT"); sp.energy = 900; sp.color = (1.0, 0.86, 0.65); sp.spot_size = math.radians(30)
    o = link(bpy.data.objects.new(name + "_spot", sp)); o.location = (x + 0.6, y - 3.2, 0.4)
    o.rotation_euler = (Vector((x, y, 4.0)) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
    c.halo = halo
    return c

def st_alexander(cx, cy, name="alex"):
    """St. Alexander's church: white rotunda, drum with windows, voxel dome with snow on every step, lantern + gold cross, six-column portico"""
    R = 8.0
    mesh_obj(name + "_steps", snowy(disc(cx, cy, R + 1.2, 0, 0.4) + [((cx - 8.5, cy - R - 7.6, 0), (cx + 8.5, cy - R + 1, 0.4)), ((cx - 8, cy - R - 7.0, 0.4), (cx + 8, cy - R + 1, 0.8))]), [STUCCO, SNOWM])
    mesh_obj(name + "_drum", [{"lo": a, "hi": b, "tile": 4} for a, b in disc(cx, cy, R, 0.4, 12.0)], STUCCO)
    mesh_obj(name + "_ring", snowy(disc(cx, cy, R + 0.4, 12.0, 12.8)), [STUCCO, SNOWM])
    r2 = 6.6
    mesh_obj(name + "_drum2", [{"lo": a, "hi": b, "tile": 4} for a, b in disc(cx, cy, r2, 12.8, 16.4)], STUCCO)
    mesh_obj(name + "_ring2", snowy(disc(cx, cy, r2 + 0.35, 16.4, 16.9)), [STUCCO, SNOWM])
    dome = []
    for k in range(9):
        z0 = 16.9 + k * 0.75; rr = r2 * math.cos(math.asin(min(0.99, (k * 0.75 + 0.4) / (r2 * 1.02))))
        if rr < 0.6:
            break
        dome += disc(cx, cy, rr, z0, z0 + 0.75)
    ztop = z0 + 0.75
    mesh_obj(name + "_dome", snowy(dome), [mat_flat("domeg", C(200, 204, 206)), SNOWM])
    mesh_obj(name + "_lantern", snowy([((cx - 0.9, cy - 0.9, ztop - 0.4), (cx + 0.9, cy + 0.9, ztop + 1.6)), ((cx - 1.1, cy - 1.1, ztop + 1.6), (cx + 1.1, cy + 1.1, ztop + 1.9)),
                                       ((cx - 0.5, cy - 0.5, ztop + 1.9), (cx + 0.5, cy + 0.5, ztop + 2.6))]), [STUCCO, SNOWM])
    gold_cross(name + "_cross", (cx, cy, ztop + 2.6), 1.2)
    # windows: lower arched windows and drum windows, as rotated little objects
    for i in range(12):
        a = i / 12 * 2 * math.pi
        if abs(math.sin(a) + 1) < 0.5:
            continue          # behind the portico
        for (rad, z0, z1, w) in ((R, 6.0, 10.0, 0.8), (r2, 13.6, 15.8, 0.7)):
            o = mesh_obj(f"{name}_win{i}_{z0}", [((rad - 0.1, -w, z0), (rad + 0.12, w, z1), 0), ((rad + 0.05, -w - 0.2, z0 - 0.25), (rad + 0.2, w + 0.2, z0), 1)],
                         [GLASS_LIT if i % 3 == 0 else mat_flat("chwin", C(50, 56, 70)), SNOWM], None, (cx, cy, 0))
            o.rotation_euler.z = a
    # portico (front towards -y)
    py0 = cy - R - 5.2
    cols = [((cx + x - 0.45, py0, 0.8), (cx + x + 0.45, py0 + 0.9, 10.0)) for x in (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0)]
    mesh_obj(name + "_cols", cols, STUCCO)
    mesh_obj(name + "_capitals", snowy([((cx + x - 0.65, py0 - 0.2, 9.6), (cx + x + 0.65, py0 + 1.1, 10.0)) for x in (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0)]), [STUCCO, SNOWM])
    mesh_obj(name + "_ent", snowy([((cx - 7.2, py0 - 0.4, 10.0), (cx + 7.2, cy - R + 1.5, 11.4))]), [STUCCO, SNOWM])
    ped = []
    for k in range(7):
        w = 7.2 - k * 1.03
        ped.append(((cx - w, py0 - 0.3, 11.4 + k * 0.5), (cx + w, cy - R + 1.5, 11.9 + k * 0.5)))
    mesh_obj(name + "_ped", snowy(ped), [STUCCO, SNOWM])
    mesh_obj(name + "_door", [((cx - 1.4, cy - R - 0.05, 0.8), (cx + 1.4, cy - R + 0.2, 5.4))], mat_flat("chdoor", C(60, 40, 28)))
    mesh_obj(name + "_doorlight", [((cx - 1.2, cy - R - 0.08, 4.6), (cx + 1.2, cy - R - 0.04, 5.2))], GLASS_LIT)
    # floodlights from the ground
    for sx, e in ((-1, 4200), (1, 4200)):
        sp = bpy.data.lights.new(f"{name}_fl{sx}", "SPOT"); sp.energy = e; sp.color = (1.0, 0.9, 0.75); sp.spot_size = math.radians(55); sp.shadow_soft_size = 0.5
        o = link(bpy.data.objects.new(f"{name}_fl{sx}", sp)); o.location = (cx + sx * 9, cy - R - 14, 0.6)
        o.rotation_euler = (Vector((cx + sx * 2, cy, 12)) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
    point((cx, cy - R - 3.5, 8.0), 1500, (1.0, 0.85, 0.6), 1.0)
    return ztop + 2.6 + 1.7 * 1.2

def domed_corner(name, x, y, h, r=2.6):
    mesh_obj(name + "_t", snowy(disc(x, y, r, 0, h + 2.4) + disc(x, y, r + 0.3, h + 2.4, h + 2.8)), [STUCCO, SNOWM])
    dm = []
    for k in range(5):
        rr = r * math.cos(math.asin(min(0.99, (k * 0.55 + 0.3) / (r * 1.05))))
        dm += disc(x, y, rr, h + 2.8 + k * 0.55, h + 3.35 + k * 0.55, step=0.5)
    mesh_obj(name + "_d", snowy(dm), [mat_flat("cudome", C(70, 110, 100)), SNOWM])

def plac_trzech_krzyzy(ox=0, oy=0, lamps_off=None, people=True):
    """square around the church; returns lamp list. Church at (ox, oy+20). Roads east/west and in the south."""
    night(0.22)
    cx, cy = ox, oy + 20
    # ground: snowy island + plaza, roads around
    mesh_obj("ptk_island", [{"lo": (ox - 14, oy - 10, -0.4), "hi": (ox + 14, oy + 100, 0.15), "tile": 1.0}], SNOWGR)
    mesh_obj("ptk_paths", [{"lo": (ox - 2.5, oy - 10, -0.3), "hi": (ox + 2.5, oy + 6, 0.17), "tile": 1.0},
                           {"lo": (ox - 14, oy - 1, -0.3), "hi": (ox + 14, oy + 2, 0.17), "tile": 1.0}], SIDEWALK)
    road("ptk_rw", 10, 120, -6, 6, origin=(ox - 20, oy - 20, 0), rz=math.pi / 2)
    road("ptk_re", 10, 120, -6, 6, origin=(ox + 20, oy - 20, 0), rz=math.pi / 2)
    road("ptk_rs", -90, 90, -7, 7, origin=(ox, oy - 17, 0), tracks=True, wires=True)
    sidewalk("ptk_sw_w", 10, 120, -4, 4, origin=(ox - 30, oy - 20, 0), rz=math.pi / 2)
    sidewalk("ptk_sw_e", 10, 120, -4, 4, origin=(ox + 30, oy - 20, 0), rz=math.pi / 2)
    sidewalk("ptk_sw_s", -90, 90, -4, 4, origin=(ox, oy - 28, 0))
    mesh_obj("ptk_far", [{"lo": (ox - 300, oy - 300, -0.6), "hi": (ox + 300, oy + 300, -0.35), "tile": 2}], SNOWGR)
    snowbanks(oy - 9, oy + 100, ox - 25.4, axis="y", name="ptk_b1", seed=1); snowbanks(oy - 9, oy + 100, ox + 25.4, axis="y", name="ptk_b2", seed=2)
    snowbanks(oy - 9, oy + 100, ox - 14.6, axis="y", name="ptk_b3", seed=3); snowbanks(oy - 9, oy + 100, ox + 14.6, axis="y", name="ptk_b4", seed=4)
    snowbanks(ox - 90, ox - 3, oy - 24.4, name="ptk_b5", seed=5); snowbanks(ox + 3, ox + 90, oy - 24.4, name="ptk_b6", seed=6)
    top = st_alexander(cx, cy)
    cross_column("col_w", ox - 9.5, oy + 3.0); cross_column("col_e", ox + 9.5, oy + 3.0)
    nep = nepomucen(ox + 6.0, oy - 4.0, rz=0.0)
    # buildings: west classical block with domed corners, east tenements, north office block
    building("ptk_w", -40, 40, 0, 16, 18, FAC[0], rz=-math.pi / 2, origin=(ox - 34, oy + 20, 0), shop=None, mansard=False)
    domed_corner("ptk_wd1", ox - 36.5, oy - 17.5, 18); domed_corner("ptk_wd2", ox - 36.5, oy + 57.5, 18)
    street_row("ptk_e", -40, 70, 0, rz=math.pi / 2, origin=(ox + 34, oy + 20, 0), seed=11)
    building("ptk_n1", -30, 30, 0, 20, 33, OFFICE, rz=0.0, origin=(ox, oy + 92, 0), shop=None, mansard=False, sills=False)
    street_row("ptk_s", -70, 70, 0, rz=math.pi, origin=(ox, oy - 32, 0), seed=12)
    # lamps with Christmas 'tulips' around the island, sodium lamps along the roads
    lamps = []
    for i, (x, y, tw) in enumerate(((ox - 13, oy - 8, (1, 0)), (ox + 13, oy - 8, (-1, 0)), (ox - 13, oy + 10, (1, 0)), (ox + 13, oy + 10, (-1, 0)),
                                    (ox - 13, oy + 28, (1, 0)), (ox + 13, oy + 28, (-1, 0)))):
        lamps.append(street_lamp(x, y, tw, h=6.5, warm=False, energy=380, name=f"ptk_il{i}", tulip=True, shadow=(i < 2)))
    for i, y in enumerate(range(-20, 80, 16)):
        lamps.append(street_lamp(ox - 27.5, oy + y, (1, 0), h=8.0, energy=520, name=f"ptk_lw{i}"))
        lamps.append(street_lamp(ox + 27.5, oy + y, (-1, 0), h=8.0, energy=520, name=f"ptk_le{i}"))
    for i, x in enumerate(range(-50, 51, 20)):
        lamps.append(street_lamp(ox + x, oy - 25.5, (0, 1), h=8.0, energy=520, name=f"ptk_ls{i}"))
    garland("ptk_g1", (ox - 13, oy - 8, 5.6), (ox + 13, oy - 8, 5.6), sag=1.2, n=40)
    garland("ptk_g2", (ox - 26, oy - 6, 7.0), (ox - 14, oy - 6, 7.0), sag=0.8, n=20)
    garland("ptk_g3", (ox + 14, oy - 6, 7.0), (ox + 26, oy - 6, 7.0), sag=0.8, n=20)
    for i in range(4):
        x = ox + random.choice([-1, 1]) * random.uniform(16, 24); y = oy + random.uniform(-25, 70)
        car(f"ptk_car{i}", x, y, 0.0 if x < ox else math.pi, lit=False)
    for i, (x, y) in enumerate(((ox - 10, oy + 16), (ox + 10, oy + 16), (ox - 11, oy + 30), (ox + 11, oy + 30))):
        bare_tree(x, y, 6, name=f"ptk_tree{i}")
        dots = [((x + random.uniform(-1.6, 1.6) - 0.05, y + random.uniform(-1.6, 1.6) - 0.05, random.uniform(2.5, 7.0)),) for _ in range(40)]
        mesh_obj(f"ptk_treelights{i}", [(d[0], (d[0][0] + 0.1, d[0][1] + 0.1, d[0][2] + 0.1)) for d in dots], XMAS)
    haze(oy + 110, oy + 220, ox - 300, ox + 300, n=3, a0=0.04, zmax=80, name="ptk_haze")
    return lamps, nep



# ===================================================================== skyline: PKiN, glass towers, city blocks, the Vistula + bridge
PKIN_F = mat_layers("pkinf", 32, 32, lambda x, y: C(206, 184, 150) if x % 4 else C(170, 148, 116),
                    lambda x, y: (C(255, 214, 150) if (x % 4 == 2 and y % 3 == 1 and random.random() < 0.35) else C(80, 52, 30) if x % 4 else C(40, 26, 14)), emit=1.6)
PKIN_TOP = mat_layers("pkintop", 32, 32, lambda x, y: C(206, 184, 150) if x % 4 else C(170, 148, 116),
                      lambda x, y: C(255, 96, 36) if x % 4 else C(190, 50, 20), emit=1.7)
SPIRE = mat_emit("spirem", (1.0, 0.88, 0.75), 3.0)
AVI = mat_emit("avi", (1.0, 0.08, 0.05), 10)

def pkin(x, y, s=1.0, name="pkin"):
    r = root_at(name, (x, y, 0)); r.scale = (s, s, s)
    mesh_obj(name + "_base", [{"lo": (-46, -18, 0), "hi": (46, 18, 14), "tile": 6, "slots": {"+Z": 1}}, {"lo": (-26, -30, 0), "hi": (26, 30, 22), "tile": 6, "slots": {"+Z": 1}}], [PKIN_F, SNOWM], r)
    tiers = [(15, 22, 46), (13, 46, 62), (11, 62, 75), (8, 75, 86), (5.6, 86, 95), (3.6, 95, 102)]
    for i, (hw, z0, z1) in enumerate(tiers):
        m = PKIN_F if i < 3 else PKIN_TOP
        b = [{"lo": (-hw, -hw, z0), "hi": (hw, hw, z1), "tile": 6, "slots": {"+Z": 1}}]
        t = max(0.8, hw * 0.16)
        for sx in (-1, 1):
            for sy in (-1, 1):
                b.append({"lo": (sx * hw - t if sx > 0 else -hw, sy * hw - t if sy > 0 else -hw, z1), "hi": (hw if sx > 0 else -hw + t, hw if sy > 0 else -hw + t, z1 + 2.5 + hw * 0.15), "tile": 6, "slots": {"+Z": 1}})
                b.append({"lo": (sx * (hw - t / 2) - 0.25, sy * (hw - t / 2) - 0.25, z1 + 2.5 + hw * 0.15), "hi": (sx * (hw - t / 2) + 0.25, sy * (hw - t / 2) + 0.25, z1 + 4.5 + hw * 0.2), "tile": 6})
        mesh_obj(f"{name}_t{i}", b, [m, SNOWM], r)
    mesh_obj(name + "_spire", [((-0.7, -0.7, 102), (0.7, 0.7, 130)), ((-1.5, -1.5, 102), (1.5, 1.5, 106))], SPIRE, r)
    mesh_obj(name + "_clock", [((-3.5, -8.06, 78), (3.5, -8.0, 84)), ((-3.5, 8.0, 78), (3.5, 8.06, 84)), ((-8.06, -3.5, 78), (-8.0, 3.5, 84)), ((8.0, -3.5, 78), (8.06, 3.5, 84))],
             mat_emit("clockf", (1, 0.95, 0.85), 3), r)
    mesh_obj(name + "_avi", [((-0.4, -0.4, 130), (0.4, 0.4, 130.8))], AVI, r)
    return r

def glass_tower2(x, y, w, d, h, name="gt", spire=0.0):
    mesh_obj(name, [{"lo": (x - w / 2, y - d / 2, 0), "hi": (x + w / 2, y + d / 2, h), "tile": 36, "slots": {"+Z": 1}}], [GLASS_T, mat_flat("gtroof", C(40, 44, 50))])
    if spire:
        mesh_obj(name + "_sp", [((x - 0.4, y - 0.4, h), (x + 0.4, y + 0.4, h + spire))], mat_flat("gtsp", C(180, 190, 200), emit=0.6))
    mesh_obj(name + "_avi", [((x - 0.5, y - 0.5, h + spire), (x + 0.5, y + 0.5, h + spire + 0.8))], AVI)

def city(x0, x1, y0, y1, seed=5, avoid=None, step=34, tall=0.08, name="city"):
    rnd = random.Random(seed); groups = {}
    for gx in np.arange(x0, x1, step):
        for gy in np.arange(y0, y1, step):
            if avoid and avoid(gx, gy):
                continue
            w, d = rnd.uniform(16, 28), rnd.uniform(16, 28)
            if rnd.random() < tall:
                h = rnd.choice([36, 42, 51, 60]); m = OFFICE
            else:
                h = rnd.choice([12, 15, 18, 21, 24, 27]); m = FAC[rnd.randrange(len(FAC))]
            groups.setdefault(m.name, (m, []))[1].append(((gx - w / 2, gy - d / 2, 0), (gx + w / 2, gy + d / 2, h)))
    for i, (m, bx) in enumerate(groups.values()):
        mesh_obj(f"{name}{i}", [{"lo": a, "hi": b, "tile": 24, "slots": {"+Z": 1}} for a, b in bx], [m, SNOWM])
    dots = []
    for gx in np.arange(x0 - step / 2, x1, step):
        for t in np.arange(y0, y1, 9.0):
            if not (avoid and avoid(gx, t)):
                dots.append(((gx - 0.3, t - 0.3, 6.5), (gx + 0.3, t + 0.3, 7.1)))
    for gy in np.arange(y0 - step / 2, y1, step):
        for t in np.arange(x0, x1, 9.0):
            if not (avoid and avoid(t, gy)):
                dots.append(((t - 0.3, gy - 0.3, 6.5), (t + 0.3, gy + 0.3, 7.1)))
    mesh_obj(name + "_lights", dots, LAMP_ON)
    mesh_obj(name + "_ground", [{"lo": (x0 - step, y0 - step, -0.45), "hi": (x1 + step, y1 + step, -0.05), "tile": 2}], SNOWGR)

def skyline(ox=0, oy=0, pk=(40, 420), bridge=False, river=True):
    """the whole centre seen from Praga: river, (bridge), city blocks, glass towers and PKiN (glowing orange-red)"""
    pkin(ox + pk[0], oy + pk[1])
    for i, (x, y, w, d, h, sp) in enumerate(((ox - 60, oy + 360, 22, 22, 150, 40), (ox + 110, oy + 380, 20, 26, 120, 0), (ox + 150, oy + 330, 18, 18, 100, 20),
                                             (ox - 120, oy + 420, 24, 20, 130, 0), (ox + 80, oy + 470, 16, 16, 110, 30), (ox - 20, oy + 500, 20, 20, 95, 0),
                                             (ox + 200, oy + 450, 20, 20, 90, 0), (ox - 170, oy + 330, 18, 18, 85, 0))):
        glass_tower2(x, y, w, d, h, name=f"sky_gt{i}", spire=sp)
    city(ox - 420, ox + 420, oy + 170, oy + 760, seed=5, name="sky_city",
         avoid=lambda x, y: (abs(x - ox - pk[0]) < 60 and abs(y - oy - pk[1]) < 45))
    if river:
        mesh_obj("river", [{"lo": (ox - 900, oy + 20, -3.0), "hi": (ox + 900, oy + 140, -1.2), "tile": 3}], WATER_N)
        mesh_obj("bank_e", [{"lo": (ox - 900, oy - 400, -3.0), "hi": (ox + 900, oy + 20, 0.0), "tile": 1}], SNOWGR)
        mesh_obj("bank_w", [{"lo": (ox - 900, oy + 140, -3.0), "hi": (ox + 900, oy + 175, 0.0), "tile": 1}], SNOWGR)
        rnd = random.Random(8)
        fl = [((ox + x, oy + y, -1.3), (ox + x + rnd.uniform(1.5, 5), oy + y + rnd.uniform(1, 3.5), -1.0)) for x, y in [(rnd.uniform(-300, 300), rnd.uniform(25, 135)) for _ in range(90)]]
        mesh_obj("floes", fl, ICE)
        mesh_obj("embank_w", [((ox - 900, oy + 140, -1.3), (ox + 900, oy + 142, 0.6))], STONE)
        mesh_obj("bank_w_lights", [((ox + x - 0.3, oy + 143, 4.5), (ox + x + 0.3, oy + 143.6, 5.1)) for x in range(-600, 601, 14)], LAMP_ON)
    if bridge:
        swietokrzyski(ox, oy)

def swietokrzyski(ox=0, oy=0, name="bridge"):
    """cable-stayed bridge across the river along y; single white pylon on the east bank"""
    deck_z = 7.0
    mesh_obj(name + "_deck", snowy([((ox - 11, oy - 60, deck_z - 1.4), (ox + 11, oy + 175, deck_z))], 0, 1), [mat_flat("deck", C(90, 94, 100)), mat_r("deckroad", C(40, 42, 48), 0.35)])
    mesh_obj(name + "_rails", [((ox + sx * 11 - 0.15, oy - 60, deck_z), (ox + sx * 11 + 0.15, oy + 175, deck_z + 1.1)) for sx in (-1, 1)], mat_flat("brail", C(200, 204, 210)))
    mesh_obj(name + "_piers", [((ox - 4, oy + y - 1.5, -3), (ox + 4, oy + y + 1.5, deck_z - 1.4)) for y in (60, 100, 140)], STONE)
    py = oy + 8
    mesh_obj(name + "_pyl", [((ox - 1.6, py - 1.6, 0), (ox + 1.6, py + 1.6, 70))], mat_flat("pylon", C(236, 238, 240), emit=0.35))
    beam(name + "_pyltop", (ox, py, 70), (ox, py - 6, 82), 2.4, mat_flat("pylon", C(236, 238, 240), emit=0.35))
    cab = mat_emit("cable", (0.95, 0.97, 1.0), 1.6)
    for i, y in enumerate(np.linspace(oy + 22, oy + 132, 11)):
        for sx in (-1, 1):
            beam(f"{name}_c{i}{sx}", (ox, py, 66 - i * 1.6), (ox + sx * 10.5, y, deck_z), 0.12, cab)
    for i, y in enumerate(np.linspace(oy - 50, oy - 8, 6)):
        for sx in (-1, 1):
            beam(f"{name}_b{i}{sx}", (ox, py, 64 - i * 2), (ox + sx * 10.5, y, deck_z), 0.12, cab)
    for sx in (-1, 1):
        sp = bpy.data.lights.new(f"{name}_pf{sx}", "SPOT"); sp.energy = 60000; sp.color = (0.85, 0.9, 1.0); sp.spot_size = math.radians(14)
        o = link(bpy.data.objects.new(f"{name}_pf{sx}", sp)); o.location = (ox + sx * 14, py - 30, 1.0)
        o.rotation_euler = (Vector((ox, py, 55)) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
    lamps = []
    for i, y in enumerate(range(-50, 176, 15)):
        for sx in (-1, 1):
            lp = street_lamp(ox + sx * 10.6, oy + y, (-sx, 0), h=6.0 + deck_z * 0, warm=False, energy=0, name=f"{name}_l{i}{sx}", cone=False, light=False)
            lp.root.location.z = deck_z
            lamps.append(lp)
    return lamps

def moving_cars(name, x, y0, y1, z, n, f0, f1, lanes=(-6.0, -2.5, 2.5, 6.0), speed_frames=120):
    lin_keys(True)
    rnd = random.Random(zlib.crc32(name.encode()))
    for i in range(n):
        lane = lanes[i % len(lanes)]; d = 1 if lane > 0 else -1
        c = car(f"{name}{i}", x + lane, y0, 0.0 if d > 0 else math.pi, lit=True, snow=rnd.random() < 0.5)
        c.location.z = z
        off = rnd.uniform(0, 1)
        ya, yb = (y0, y1) if d > 0 else (y1, y0)
        span = f1 - f0
        p0 = ya + (yb - ya) * off
        c.location.y = p0; c.keyframe_insert("location", frame=f0)
        c.location.y = p0 + (yb - ya) * span / speed_frames; c.keyframe_insert("location", frame=f1)
    lin_keys(False)

# ===================================================================== trams
def tram(name, pos=(0, 0, 0), rz=0.0, sections=3, dest="18 MOKOTÓW", light=True, pantograph=True):
    """Warsaw tram (yellow + red), runs along local +X (front at +X)"""
    r = root_at(name, pos, rz)
    Ls, gap = 8.6, 0.7
    total = sections * Ls + (sections - 1) * gap; x0 = -total / 2
    body, glass, red, roof, dark = [], [], [], [], []
    for s in range(sections):
        a = x0 + s * (Ls + gap); b = a + Ls
        red.append(((a, -1.2, 0.35), (b, 1.2, 1.05)))
        body += [((a, -1.2, 1.05), (b, 1.2, 1.25)), ((a, -1.2, 2.55), (b, 1.2, 3.05))]
        glass.append(((a + 0.05, -1.17, 1.25), (b - 0.05, 1.17, 2.55)))
        for px in np.arange(a, b + 0.01, 1.43):
            body.append(((px - 0.09, -1.22, 1.25), (px + 0.09, 1.22, 2.55)))
        roof.append(((a + 0.25, -0.95, 3.05), (b - 0.25, 0.95, 3.4)))
        for dx in (1.6, 5.6):
            dark.append(((a + dx, -1.24, 0.4), (a + dx + 1.3, -1.2, 2.6)))
            dark.append(((a + dx, 1.2, 0.4), (a + dx + 1.3, 1.24, 2.6)))
        dark.append(((a + 0.8, -1.0, 0.0), (b - 0.8, 1.0, 0.36)))
        if s < sections - 1:
            dark.append(((b - 0.02, -1.08, 0.45), (b + gap + 0.02, 1.08, 3.0)))
    xf = x0 + total; xb = x0
    body += [((xf, -1.1, 0.35), (xf + 0.35, 1.1, 1.25)), ((xf, -1.1, 2.6), (xf + 0.3, 1.1, 3.05))]
    glass.append(((xf, -1.05, 1.25), (xf + 0.32, 1.05, 2.6)))
    body += [((xb - 0.35, -1.1, 0.35), (xb, 1.1, 1.25)), ((xb - 0.3, -1.1, 2.6), (xb, 1.1, 3.05))]
    glass.append(((xb - 0.32, -1.05, 1.25), (xb, 1.05, 2.6)))
    mesh_obj(name + "_body", body, TRAM_Y, r); mesh_obj(name + "_red", red, TRAM_R, r)
    mesh_obj(name + "_glass", glass, TRAM_WIN, r); mesh_obj(name + "_roof", roof, TRAM_ROOF, r); mesh_obj(name + "_dark", dark, BLACK, r)
    mesh_obj(name + "_hl", [((xf + 0.3, y - 0.18, 0.7), (xf + 0.38, y + 0.18, 0.92)) for y in (-0.75, 0.75)], HEADL, r)
    mesh_obj(name + "_tl", [((xb - 0.38, y - 0.15, 0.75), (xb - 0.3, y + 0.15, 0.9)) for y in (-0.75, 0.75)], TAILL, r)
    mesh_obj(name + "_disp", [((xf + 0.28, -0.85, 2.66), (xf + 0.34, 0.85, 2.98))], BLACK, r)
    text3d(name + "_dtxt", dest, (xf + 0.36, 0, 2.82), 0.2, mat_emit("ledor", (1.0, 0.55, 0.1), 4), rot=(math.pi / 2, 0, math.pi / 2), parent=r)
    text3d(name + "_dtxtb", dest, (xb - 0.36, 0, 2.82), 0.2, mat_emit("ledor", (1.0, 0.55, 0.1), 4), rot=(math.pi / 2, 0, -math.pi / 2), parent=r)
    mesh_obj(name + "_dispb", [((xb - 0.34, -0.85, 2.66), (xb - 0.28, 0.85, 2.98))], BLACK, r)
    if pantograph:
        pm = x0 + Ls * 1.5 + gap
        pb = [((pm - 0.6, -0.5, 3.4), (pm + 0.6, 0.5, 3.55))]
        mesh_obj(name + "_pbase", pb, BLACK, r)
        beam(name + "_p1", (pm - 0.5, 0, 3.5), (pm + 0.2, 0, 4.9), 0.06, BLACK, r)
        beam(name + "_p2", (pm + 0.2, 0, 4.9), (pm - 0.3, 0, 6.15), 0.06, BLACK, r)
        mesh_obj(name + "_pshoe", [((pm - 0.45, -0.7, 6.12), (pm - 0.15, 0.7, 6.2))], BLACK, r)
    if light:
        for s in range(sections):
            L = point((0, 0, 0), 160, (1.0, 0.9, 0.75), 0.8); L.parent = r; L.location = (x0 + s * (Ls + gap) + Ls / 2, 0, 2.6); L.data.use_shadow = False
        sp = bpy.data.lights.new(name + "_head", "SPOT"); sp.energy = 3000; sp.color = (1.0, 0.95, 0.85); sp.spot_size = math.radians(50); sp.shadow_soft_size = 0.3
        o = link(bpy.data.objects.new(name + "_head", sp)); o.parent = r; o.location = (xf + 0.5, 0, 0.9); o.rotation_euler = (0, math.pi / 2 + 0.12, 0)
    return r

def tram_inside(name, ox=0, oy=0, length=18.0, clear=()):
    """interior of a tram section: red seats, yellow poles and rails, ceiling light strips, info screens; open windows"""
    r = root_at(name, (ox, oy, 0))
    L = length / 2
    mesh_obj(name + "_floor", [{"lo": (-L, -1.15, 0.2), "hi": (L, 1.15, 0.35), "tile": 1}], FLOOR_T, r)
    mesh_obj(name + "_edge", [((-L, -1.15, 0.35), (L, -1.05, 0.36)), ((-L, 1.05, 0.35), (L, 1.15, 0.36))], RAIL_Y, r)
    walls = [((-L, -1.25, 0.2), (L, -1.15, 1.2)), ((-L, 1.15, 0.2), (L, 1.25, 1.2)), ((-L, -1.25, 2.55), (L, -1.15, 3.0)), ((-L, 1.15, 2.55), (L, 1.25, 3.0)),
             ((-L, -1.25, 2.9), (L, 1.25, 3.05))]
    for px in np.arange(-L, L + 0.01, 1.8):
        walls += [((px - 0.08, -1.25, 1.2), (px + 0.08, -1.15, 2.55)), ((px - 0.08, 1.15, 1.2), (px + 0.08, 1.25, 2.55))]
    mesh_obj(name + "_walls", walls, mat_r("tramwall", C(214, 216, 220), 0.5), r)
    mesh_obj(name + "_ylw", [((-L, -1.26, 0.2), (L, -1.25, 1.2)), ((-L, 1.25, 0.2), (L, 1.26, 1.2))], TRAM_Y, r)
    mesh_obj(name + "_lights", [((-L + 0.3, y - 0.12, 2.88), (L - 0.3, y + 0.12, 2.9)) for y in (-0.6, 0.6)], mat_emit("tlight", (1, 0.97, 0.9), 4), r)
    seats = []
    for x in np.arange(-L + 1.5, L - 1.0, 2.2):
        for y in (-0.75, 0.75):
            seats += [((x - 0.3, y - 0.35, 0.35), (x + 0.3, y + 0.35, 0.8)), ((x - 0.3, y - 0.35, 0.8), (x + 0.3, y + 0.35, 0.95)), ((x + 0.25, y - 0.35, 0.95), (x + 0.35, y + 0.35, 1.7))]
    mesh_obj(name + "_seats", seats, SEAT_R, r)
    poles = [((x - 0.04, y - 0.04, 0.35), (x + 0.04, y + 0.04, 2.9)) for x in np.arange(-L + 0.6, L, 2.2) for y in (-0.3, 0.3) if all(abs(x - c) > 0.5 for c in clear)]
    poles += [((-L, y - 0.03, 2.3), (L, y + 0.03, 2.36)) for y in (-0.35, 0.35)]
    poles += [((x - 0.03, -1.1, 1.15), (x + 0.03, 1.1, 1.21)) for x in np.arange(-L + 0.5, L, 2.2)]
    mesh_obj(name + "_poles", poles, RAIL_Y, r)
    for i, x in enumerate((-L * 0.4, L * 0.4)):
        mesh_obj(f"{name}_scr{i}", [((x - 0.45, -0.04, 2.38), (x + 0.45, 0.04, 2.82))], BLACK, r)
        mesh_obj(f"{name}_scrf{i}", [((x - 0.4, -0.05, 2.42), (x + 0.4, -0.045, 2.78))], mat_emit("tscreen", (0.25, 0.45, 0.9), 2.0), r)
        text3d(f"{name}_scrt{i}", "MOKOTÓW", (x, -0.06, 2.6), 0.12, UI_W, parent=r)
    point((ox, oy, 2.6), 120, (1, 0.96, 0.9), 1.5).data.use_shadow = False
    point((ox - 6, oy, 2.6), 90, (1, 0.96, 0.9), 1.5).data.use_shadow = False
    point((ox + 6, oy, 2.6), 90, (1, 0.96, 0.9), 1.5).data.use_shadow = False
    return r

# ===================================================================== Plac Unii Lubelskiej
def plac_unii(ox=0, oy=0, people=True):
    night(0.2)
    mesh_obj("pu_far", [{"lo": (ox - 300, oy - 300, -0.6), "hi": (ox + 300, oy + 300, -0.35), "tile": 2}], SNOWGR)
    mesh_obj("pu_ring", [{"lo": a, "hi": b, "tile": 2} for a, b in disc(ox, oy, 19, -0.4, 0.0)], ASPHALT)
    isl = [b for b in disc(ox, oy, 8, -0.3, 0.18) if b[1][0] <= ox - 3.0 or b[0][0] >= ox + 3.0]
    mesh_obj("pu_island", [{"lo": a, "hi": b, "tile": 1, "slots": {"+Z": 1}} for a, b in isl], [STONE, SNOWGR])
    rails = []
    for tx in (-1.6, 1.6):
        for d in (-0.72, 0.72):
            rails.append(((ox + tx + d - 0.05, oy - 19, 0.0), (ox + tx + d + 0.05, oy + 19, 0.06)))
    mesh_obj("pu_rails", rails, RAIL)
    mesh_obj("pu_wires", [((ox + tx - 0.025, oy - 19, 6.2), (ox + tx + 0.025, oy + 19, 6.26)) for tx in (-1.6, 1.6)], POLE)
    road("pu_n", 19, 120, -9, 9, tracks=True, wires=True, origin=(ox, oy, 0), rz=math.pi / 2)
    road("pu_s", 19, 120, -9, 9, tracks=True, wires=True, origin=(ox, oy, 0), rz=-math.pi / 2)
    road("pu_e", 19, 120, -7, 7, origin=(ox, oy, 0), rz=0.0)
    road("pu_w", 19, 120, -7, 7, origin=(ox, oy, 0), rz=math.pi)
    # plaza between the ring and the corner buildings
    pl = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            pl.append(((ox + min(sx * 9, sx * 60), oy + min(sy * 7, sy * 60), -0.4), (ox + max(sx * 9, sx * 60), oy + max(sy * 7, sy * 60), 0.15)))
    mesh_obj("pu_plaza", [{"lo": a, "hi": (b[0], b[1], -0.03), "tile": 1} for a, b in pl], SIDEWALK)
    xmas_tree("pu_tree", ox - 5.5, oy + 0.5, 0.18, h=7.0)
    corner_blocks(ox, oy)
    lamps = []
    for i, (x, y) in enumerate(((-12, -12), (12, -12), (-12, 12), (12, 12), (-20, 0), (20, 0))):
        lamps.append(street_lamp(ox + x, oy + y, (-x, -y), h=8.0, energy=650, name=f"pu_l{i}", shadow=(i < 2)))
    for i, y in enumerate((30, 55, 80)):
        for sx in (-1, 1):
            lamps.append(street_lamp(ox + sx * 12, oy + y, (-sx, 0), h=8.0, energy=520, name=f"pu_ln{i}{sx}"))
            lamps.append(street_lamp(ox + sx * 12, oy - y, (-sx, 0), h=8.0, energy=520, name=f"pu_ls{i}{sx}"))
    garland("pu_g1", (ox - 12, oy - 12, 6.8), (ox + 12, oy - 12, 6.8), sag=1.1, n=40)
    garland("pu_g2", (ox - 12, oy + 12, 6.8), (ox + 12, oy + 12, 6.8), sag=1.1, n=40)
    for i in range(6):
        sx = random.choice([-1, 1]); y = random.uniform(24, 90) * random.choice([-1, 1])
        car(f"pu_car{i}", ox + sx * random.uniform(5.2, 7.5), oy + y, 0.0 if sx > 0 else math.pi)
    return lamps

def corner_blocks(ox, oy):
    """four corners: a wing along each street (front towards the street) + a domed corner tower"""
    blocks = [((13, 24), (13, 90), "y", 1), ((13, -24), (13, -90), "y", 2), ((-13, 24), (-13, 90), "y", 3), ((-13, -24), (-13, -90), "y", 4),
              ((24, 11), (90, 11), "x", 5), ((-24, 11), (-90, 11), "x", 6), ((24, -11), (90, -11), "x", 7), ((-24, -11), (-90, -11), "x", 8)]
    for (a, b, axis, i) in blocks:
        h = [21, 24, 27, 21, 24, 21, 27, 24][i - 1]; f = FAC[[0, 1, 3, 4, 3, 0, 1, 2][i - 1]]
        if axis == "y":
            s = 1 if a[0] > 0 else -1          # building sits at |x| > 13, front faces the street (towards -s)
            y0, y1 = sorted((a[1], b[1]))
            r = root_at(f"pu_bk{i}", (ox + a[0], oy, 0), s * -math.pi / 2 if s > 0 else math.pi / 2)
            # local: x along the street, front at local y=0 facing local -y (= towards the street)
            lx0, lx1 = (y0, y1) if s < 0 else (-y1, -y0)
            building(f"pu_b{i}", lx0, lx1, 0, 14, h, f, origin=(0, 0, 0)).parent = r
        else:
            s = 1 if a[1] > 0 else -1
            x0, x1 = sorted((a[0], b[0]))
            rz = 0.0 if s > 0 else math.pi
            r = root_at(f"pu_bk{i}", (ox, oy + a[1], 0), rz)
            lx0, lx1 = (x0, x1) if s > 0 else (-x1, -x0)
            bld = building(f"pu_b{i}", lx0, lx1, 0, 14, h, f, origin=(0, 0, 0), shop=SHOPS[i % 4]); bld.parent = r
            if s > 0:
                pass
    for sx in (-1, 1):
        for sy in (-1, 1):
            domed_corner(f"pu_dc{sx}{sy}", ox + sx * 20.5, oy + sy * 18.5, 24, r=3.4)

def xmas_tree(name, x, y, z=0.0, h=7.0):
    lay = []
    for k in range(9):
        w = (1 - k / 9) * h * 0.32 + 0.2
        lay.append(((x - w, y - w, z + 0.6 + k * h / 10), (x + w, y + w, z + 0.6 + (k + 1) * h / 10)))
    mesh_obj(name + "_t", [((x - 0.25, y - 0.25, z), (x + 0.25, y + 0.25, z + 0.8))], BARK)
    mesh_obj(name + "_l", snowy(lay), [mat_tex("fir", 8, 8, None, 0.15, lambda a, b: C(30, 80, 46) if random.random() > 0.3 else C(20, 60, 34)), SNOWM])
    rnd = random.Random(zlib.crc32(name.encode()))
    for ci, m in enumerate(XMAS_C + [XMAS]):
        bl = []
        for _ in range(28):
            k = rnd.uniform(0, 8.5); w = (1 - k / 9) * h * 0.32 + 0.22
            side = rnd.randrange(4); t = rnd.uniform(-w, w)
            px, py = [(x + t, y - w), (x + t, y + w), (x - w, y + t), (x + w, y + t)][side]
            pz = z + 0.6 + k * h / 10
            bl.append(((px - 0.07, py - 0.07, pz), (px + 0.07, py + 0.07, pz + 0.14)))
        mesh_obj(f"{name}_b{ci}", bl, m)
    mesh_obj(name + "_star", [((x - 0.35, y - 0.06, z + h + 0.7), (x + 0.35, y + 0.06, z + h + 0.9)), ((x - 0.1, y - 0.06, z + h + 0.45), (x + 0.1, y + 0.06, z + h + 1.15))], GILT)
    point((x, y - 2.0, z + h * 0.5), 300, (1.0, 0.8, 0.5), 1.5).data.use_shadow = False

# ===================================================================== Plac Grzybowski: All Saints' church
def all_saints(cx, cy, name="allsaints"):
    """neo-renaissance basilica with two tall towers, floodlit warm white, facade towards -y"""
    S = STUCCO
    mesh_obj(name + "_nave", [{"lo": (cx - 11, cy, 0), "hi": (cx + 11, cy + 46, 19), "tile": 4, "slots": {"+Z": 1}}], [S, SNOWM])
    mesh_obj(name + "_roof", snowy([((cx - 10 + k * 1.6, cy + 1, 19 + k * 1.2), (cx + 10 - k * 1.6, cy + 45, 20.2 + k * 1.2)) for k in range(6)]), [mat_flat("chroof", C(70, 74, 80)), SNOWM])
    fac = [((cx - 6, cy - 1.2, 0), (cx + 6, cy, 17)), ((cx - 6.4, cy - 1.6, 17), (cx + 6.4, cy, 18))]
    for k in range(5):
        w = 6.4 - k * 1.3
        fac.append(((cx - w, cy - 1.4, 18 + k * 0.7), (cx + w, cy, 18.7 + k * 0.7)))
    for x in (-4.6, -1.6, 1.6, 4.6):
        fac.append(((cx + x - 0.4, cy - 1.8, 0.5), (cx + x + 0.4, cy - 1.2, 16.5)))
    mesh_obj(name + "_facade", snowy(fac), [S, SNOWM])
    mesh_obj(name + "_portal", [((cx - 1.6, cy - 1.25, 0.5), (cx + 1.6, cy - 1.15, 6.0))], mat_flat("chdoor2", C(60, 40, 28)))
    mesh_obj(name + "_rose", [((cx - 1.4, cy - 1.25, 9.5), (cx + 1.4, cy - 1.15, 12.3))], GLASS_LIT)
    for sx in (-1, 1):
        tx = cx + sx * 8.6
        t = [((tx - 2.6, cy - 2.0, 0), (tx + 2.6, cy + 3.2, 24)), ((tx - 2.9, cy - 2.3, 24), (tx + 2.9, cy + 3.5, 25)),
             ((tx - 2.2, cy - 1.6, 25), (tx + 2.2, cy + 2.8, 31)), ((tx - 2.5, cy - 1.9, 31), (tx + 2.5, cy + 3.1, 32)),
             ((tx - 1.7, cy - 1.1, 32), (tx + 1.7, cy + 2.3, 36.5)), ((tx - 1.95, cy - 1.35, 36.5), (tx + 1.95, cy + 2.55, 37.3))]
        mesh_obj(f"{name}_tower{sx}", snowy(t), [S, SNOWM])
        cup = []
        for k in range(5):
            rr = 1.6 * math.cos(math.asin(min(0.99, (k * 0.5 + 0.2) / 1.7)))
            cup += disc(tx, cy + 0.6, rr, 37.3 + k * 0.5, 37.8 + k * 0.5, step=0.4)
        mesh_obj(f"{name}_cup{sx}", snowy(cup), [mat_flat("cupg", C(60, 100, 90)), SNOWM])
        mesh_obj(f"{name}_lant{sx}", snowy([((tx - 0.45, cy + 0.15, 39.8), (tx + 0.45, cy + 1.05, 41.3))]), [S, SNOWM])
        gold_cross(f"{name}_x{sx}", (tx, cy + 0.6, 41.3), 0.8)
        win = [((tx - 0.8, cy - 2.05, 26.5), (tx + 0.8, cy - 1.95, 30.0)), ((tx - 0.6, cy - 1.35, 33.0), (tx + 0.6, cy - 1.25, 35.8)),
               ((tx - 0.7, cy - 2.05, 12.0), (tx + 0.7, cy - 1.95, 16.0)), ((tx - 0.7, cy - 2.05, 4.0), (tx + 0.7, cy - 1.95, 8.0))]
        mesh_obj(f"{name}_tw{sx}", win, GLASS_LIT)
    for sx in (-1, 1):
        sp = bpy.data.lights.new(f"{name}_fl{sx}", "SPOT"); sp.energy = 9000; sp.color = (1.0, 0.92, 0.8); sp.spot_size = math.radians(48); sp.shadow_soft_size = 0.4
        o = link(bpy.data.objects.new(f"{name}_fl{sx}", sp)); o.location = (cx + sx * 12, cy - 14, 0.6)
        o.rotation_euler = (Vector((cx + sx * 4, cy, 24)) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()
    sp = bpy.data.lights.new(f"{name}_flc", "SPOT"); sp.energy = 6000; sp.color = (1.0, 0.92, 0.8); sp.spot_size = math.radians(40)
    o = link(bpy.data.objects.new(f"{name}_flc", sp)); o.location = (cx, cy - 18, 0.6)
    o.rotation_euler = (Vector((cx, cy, 30)) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()

def grzybowski(ox=0, oy=0):
    night(0.2)
    mesh_obj("gz_far", [{"lo": (ox - 300, oy - 300, -0.6), "hi": (ox + 300, oy + 300, -0.35), "tile": 2}], SNOWGR)
    all_saints(ox, oy + 22)
    road("gz_road", -120, 120, -7, 7, tracks=True, wires=True, origin=(ox, oy + 10, 0))
    sidewalk("gz_sw_n", -120, 120, -3.5, 3.5, origin=(ox, oy + 20.5, 0))
    mesh_obj("gz_square", [{"lo": (ox - 60, oy - 26, -0.4), "hi": (ox + 60, oy + 3, 0.15), "tile": 1}], SNOWGR)
    mesh_obj("gz_path", [{"lo": (ox - 60, oy + 0.0, -0.3), "hi": (ox + 60, oy + 3, 0.17), "tile": 1}, {"lo": (ox - 2, oy - 26, -0.3), "hi": (ox + 2, oy + 3, 0.17), "tile": 1}], SIDEWALK)
    snowbanks(ox - 120, ox + 120, oy + 3.4, name="gz_bank1", seed=21); snowbanks(ox - 120, ox + 120, oy + 16.6, name="gz_bank2", seed=22)
    for i, x in enumerate((-30, -18, -8, 8, 18, 30)):
        bare_tree(ox + x, oy - 10 + (i % 2) * 4, 6, name=f"gz_tree{i}")
        dots = []
        for _ in range(36):
            px, py, pz = ox + x + random.uniform(-1.6, 1.6), oy - 10 + (i % 2) * 4 + random.uniform(-1.6, 1.6), random.uniform(2.5, 7.0)
            dots.append(((px - 0.05, py - 0.05, pz), (px + 0.05, py + 0.05, pz + 0.1)))
        mesh_obj(f"gz_tl{i}", dots, XMAS)
    lamps = [street_lamp(ox + x, oy + 2.2, (0, 1), h=7.5, energy=520, name=f"gz_l{i}", shadow=(i == 2)) for i, x in enumerate((-36, -12, 12, 36))]
    lamps += [street_lamp(ox + x, oy + 18.2, (0, -1), h=7.5, energy=420, name=f"gz_ln{i}", cone=False) for i, x in enumerate((-30, 30))]
    building("gz_w", -60, 0, 0, 16, 24, FAC[1], rz=0.0, origin=(ox - 17, oy + 24, 0), shop=SHOPS[0])
    building("gz_e", 0, 60, 0, 16, 27, FAC[4], rz=0.0, origin=(ox + 17, oy + 24, 0), shop=SHOPS[2])
    street_row("gz_sw", -40, 40, 0, rz=-math.pi / 2, origin=(ox - 62, oy - 10, 0), seed=31)
    street_row("gz_se", -40, 40, 0, rz=math.pi / 2, origin=(ox + 62, oy - 10, 0), seed=32)
    building("gz_far1", -40, 40, 0, 20, 45, OFFICE, origin=(ox - 20, oy + 120, 0), mansard=False, sills=False)
    building("gz_far2", -20, 20, 0, 20, 60, OFFICE, origin=(ox + 50, oy + 140, 0), mansard=False, sills=False)
    haze(oy + 60, oy + 160, ox - 300, ox + 300, n=3, a0=0.05, zmax=100, name="gz_haze")
    return lamps

# ===================================================================== the bar 'Newonce'
WOODBAR = mat_r("woodbar", None, 0.4, 0.05, lambda x, y: C(90, 50, 30) if y % 4 else C(60, 34, 20))
FLOORB = mat_r("floorb", None, 0.5, 0.05, lambda x, y: C(54, 40, 32) if (x // 4 + y) % 2 else C(44, 32, 26))
def bar_newonce(ox=0, oy=0, street=True):
    """storefront on the street (front at y=oy, facing -y) and the room behind it (y oy..oy+11)"""
    if street:
        night(0.18)
        road("nw_road", -80, 80, -7, 7, origin=(ox, oy - 11, 0))
        sidewalk("nw_sw", -80, 80, -4, 0, origin=(ox, oy, 0))
        sidewalk("nw_sw2", -80, 80, -26, -18, origin=(ox, oy, 0))
        mesh_obj("nw_far", [{"lo": (ox - 300, oy - 300, -0.6), "hi": (ox + 300, oy + 300, -0.35), "tile": 2}], SNOWGR)
        snowbanks(ox - 80, ox - 2.5, oy - 4.3, name="nw_bank1", seed=41); snowbanks(ox + 2.5, ox + 80, oy - 4.3, name="nw_bank2", seed=42)
        snowbanks(ox - 80, ox + 80, oy - 17.7, name="nw_bank3", seed=43)
        street_row("nw_row_w", -80, -8, 0, origin=(ox, oy, 0), seed=44)
        street_row("nw_row_e", 8, 80, 0, origin=(ox, oy, 0), seed=45)
        street_row("nw_row_s", -80, 80, 0, rz=math.pi, origin=(ox, oy - 26, 0), seed=46)
        for i, x in enumerate((-30, -12, 12, 30)):
            street_lamp(ox + x, oy - 3.4, (0, -1), h=7.5, energy=480, name=f"nw_l{i}", shadow=(i == 2))
        car("nw_car1", ox - 15, oy - 6.5, math.pi / 2 * 0 + math.pi / 2); car("nw_car2", ox + 18, oy - 6.5, math.pi / 2)
    # the bar building: front wall with a big window and the door, facade above
    building("nw_bld", -8, 8, 0, 14, 21, FAC[5], origin=(ox, oy, 0), shop=None, sills=True, z0=3.8)
    front = [((ox - 8, oy - 0.3, 0), (ox - 6.5, oy + 0.3, 3.8)), ((ox + 6.5, oy - 0.3, 0), (ox + 8, oy + 0.3, 3.8)),
             ((ox - 8, oy - 0.3, 3.0), (ox + 8, oy + 0.3, 3.8)), ((ox - 6.5, oy - 0.3, 0), (ox - 1.1, oy + 0.3, 0.7)),
             ((ox + 1.1, oy - 0.3, 0), (ox + 6.5, oy + 0.3, 0.7)), ((ox - 1.3, oy - 0.3, 0.7), (ox - 1.1, oy + 0.3, 3.0)), ((ox + 1.1, oy - 0.3, 0.7), (ox + 1.3, oy + 0.3, 3.0))]
    mesh_obj("nw_front", front, BLACK)
    # carve the building box: hide its ground-floor front by a room box (interior walls)
    room = [((ox - 7.8, oy + 0.3, 0.0), (ox + 7.8, oy + 0.31, 0.01))]
    mesh_obj("nw_sign_bg", [((ox - 4.2, oy - 0.45, 3.95), (ox + 4.2, oy - 0.35, 5.05))], BLACK)
    text3d("nw_sign", "NEWONCE", (ox, oy - 0.5, 4.5), 0.85, NEON_P)
    text3d("nw_sign2", "BAR", (ox - 6.0, oy - 0.5, 4.5), 0.4, NEON_B)
    point((ox, oy - 2.0, 4.4), 500, (1.0, 0.3, 0.75), 1.0).data.use_shadow = False
    point((ox, oy - 2.5, 1.8), 220, (1.0, 0.7, 0.45), 1.0).data.use_shadow = False
    # interior
    I = (ox, oy)
    mesh_obj("nw_ifloor", [{"lo": (ox - 7.9, oy + 0.3, -0.2), "hi": (ox + 7.9, oy + 11.5, 0.02), "tile": 1}], FLOORB)
    mesh_obj("nw_iwalls", [{"lo": (ox - 7.9, oy + 11.2, 0), "hi": (ox + 7.9, oy + 11.5, 3.9), "tile": 1}, {"lo": (ox - 7.95, oy + 0.3, 0), "hi": (ox - 7.7, oy + 11.5, 3.9), "tile": 1},
                           {"lo": (ox + 7.7, oy + 0.3, 0), "hi": (ox + 7.95, oy + 11.5, 3.9), "tile": 1}], BRICK)
    mesh_obj("nw_iceil", [((ox - 7.95, oy + 0.3, 3.75), (ox + 7.95, oy + 11.5, 3.85))], mat_flat("ceil", C(24, 22, 24)))
    mesh_obj("nw_iback", [{"lo": (ox - 8, oy + 11.5, 0), "hi": (ox + 8, oy + 14, 3.8), "tile": 1}], BRICK)
    mesh_obj("nw_counter", [{"lo": (ox - 5.5, oy + 8.0, 0), "hi": (ox + 5.5, oy + 9.0, 1.1), "tile": 1}, {"lo": (ox - 5.7, oy + 7.85, 1.1), "hi": (ox + 5.7, oy + 9.1, 1.2), "tile": 1}], WOODBAR)
    mesh_obj("nw_cstrip", [((ox - 5.5, oy + 7.98, 0.12), (ox + 5.5, oy + 8.0, 0.2))], NEON_P)
    shelves = [((ox - 5.5, oy + 10.9, z), (ox + 5.5, oy + 11.2, z + 0.08)) for z in (1.4, 2.0, 2.6)]
    mesh_obj("nw_shelves", shelves, WOODBAR)
    mesh_obj("nw_backlight", [((ox - 5.5, oy + 11.15, 1.3), (ox + 5.5, oy + 11.19, 3.0))], mat_emit("backl", (1.0, 0.6, 0.25), 1.6))
    rnd = random.Random(9)
    bot = {i: [] for i in range(4)}
    for z in (1.48, 2.08, 2.68):
        x = ox - 5.3
        while x < ox + 5.3:
            bot[rnd.randrange(4)].append(((x, oy + 10.95, z), (x + 0.14, oy + 11.1, z + rnd.uniform(0.3, 0.45))))
            x += rnd.uniform(0.22, 0.4)
    for i, cc in enumerate([C(60, 140, 60), C(150, 90, 30), C(220, 220, 230), C(120, 30, 40)]):
        mesh_obj(f"nw_bottles{i}", bot[i], mat_flat(f"bottle{i}", cc, emit=0.6))
    stools = []
    for x in np.arange(ox - 4.5, ox + 4.6, 1.5):
        stools += [((x - 0.06, oy + 7.2, 0), (x + 0.06, oy + 7.32, 0.75)), ((x - 0.25, oy + 7.0, 0.75), (x + 0.25, oy + 7.5, 0.85))]
    mesh_obj("nw_stools", stools, mat_flat("stool", C(30, 30, 32)))
    tables = []
    for (x, y) in ((ox - 5.0, oy + 2.4), (ox + 4.6, oy + 2.4), (ox - 5.0, oy + 5.0), (ox + 4.6, oy + 5.0)):
        tables += [((x - 0.6, y - 0.6, 0.72), (x + 0.6, y + 0.6, 0.8)), ((x - 0.08, y - 0.08, 0), (x + 0.08, y + 0.08, 0.72))]
    mesh_obj("nw_tables", tables, WOODBAR)
    mesh_obj("nw_candles", [((x - 0.05, y - 0.05, 0.8), (x + 0.05, y + 0.05, 0.92)) for (x, y) in ((ox - 5.0, oy + 2.4), (ox + 4.6, oy + 2.4), (ox - 5.0, oy + 5.0), (ox + 4.6, oy + 5.0))], CANDLE)
    mesh_obj("nw_neonstrip", [((ox - 7.7, oy + 0.5, 3.6), (ox - 7.6, oy + 11.1, 3.66)), ((ox + 7.6, oy + 0.5, 3.6), (ox + 7.7, oy + 11.1, 3.66)),
                              ((ox - 7.6, oy + 11.05, 3.6), (ox + 7.6, oy + 11.15, 3.66))], NEON_B)
    text3d("nw_isign", "NEWONCE", (ox, oy + 11.12, 3.25), 0.38, NEON_P)
    bulbs = []
    for x in np.arange(ox - 4.5, ox + 4.6, 1.5):
        bulbs.append(((x - 0.008, oy + 8.5 - 0.008, 2.6), (x + 0.008, oy + 8.5 + 0.008, 3.8)))
    mesh_obj("nw_cords", bulbs, BLACK)
    mesh_obj("nw_bulbs", [((x - 0.09, oy + 8.41, 2.45), (x + 0.09, oy + 8.59, 2.62)) for x in np.arange(ox - 4.5, ox + 4.6, 1.5)], mat_emit("bulb", (1.0, 0.75, 0.4), 6))
    for x in (-4.5, 0.0, 4.5):
        point((ox + x, oy + 7.0, 2.3), 140, (1.0, 0.72, 0.42), 0.4).data.use_shadow = (x == 0.0)
    point((ox - 6, oy + 4, 3.2), 180, (0.5, 0.35, 1.0), 1.0).data.use_shadow = False
    point((ox + 6, oy + 4, 3.2), 180, (1.0, 0.3, 0.7), 1.0).data.use_shadow = False
    point((ox, oy + 3.0, 3.2), 120, (1.0, 0.8, 0.6), 1.0).data.use_shadow = False

def bar_patrons(ox, oy, n=5):
    ps = []
    spots = [((ox - 5.6, oy + 2.4), (ox - 5.0, oy + 2.4)), ((ox - 4.4, oy + 2.4), (ox - 5.0, oy + 2.4)), ((ox + 4.0, oy + 5.0), (ox + 4.6, oy + 5.0)),
             ((ox + 5.2, oy + 5.0), (ox + 4.6, oy + 5.0)), ((ox - 5.0, oy + 5.6), (ox - 5.0, oy + 5.0)), ((ox + 4.6, oy + 1.8), (ox + 4.6, oy + 2.4))]
    for i, (p, t) in enumerate(spots[:n]):
        c = passer(100 + i, (p[0], p[1], 0)); place(c, p, t); idle(c, 1, N)
        if i % 2 == 0:
            nod_talk(c, 10 + i * 7, N - 10, speed=9)
        ps.append(c)
    return ps

# ===================================================================== rooftop over the city
def rooftop(ox=0, oy=0, z=27.0):
    night(0.22)
    mesh_obj("rt_bld", [{"lo": (ox - 14, oy - 10, 0), "hi": (ox + 14, oy + 10, z), "tile": 24, "slots": {"+Z": 1}}], [FAC[5], SNOWGR])
    mesh_obj("rt_parapet", snowy([((ox - 14, oy + 9.6, z), (ox + 14, oy + 10, z + 0.9)), ((ox - 14, oy - 10, z), (ox - 13.6, oy + 10, z + 0.9)),
                                  ((ox + 13.6, oy - 10, z), (ox + 14, oy + 10, z + 0.9)), ((ox - 14, oy - 10, z), (ox + 14, oy - 9.6, z + 0.9))]), [STONE, SNOWM])
    ch = []
    for (x, y) in ((ox - 8, oy - 4), (ox - 2, oy - 6), (ox + 6, oy - 3)):
        ch.append(((x - 0.7, y - 0.7, z), (x + 0.7, y + 0.7, z + 2.4)))
    mesh_obj("rt_chim", snowy(ch), [BRICK, SNOWM])
    for i, (x, y) in enumerate(((ox - 8, oy - 4), (ox + 6, oy - 3))):
        puff_smoke(f"rt_sm{i}", (x, y, z + 2.6))
    mesh_obj("rt_ant", [((ox + 9 - 0.05, oy - 7 - 0.05, z), (ox + 9 + 0.05, oy - 7 + 0.05, z + 5)), ((ox + 8.2, oy - 7.02, z + 4), (ox + 9.8, oy - 6.98, z + 4.08)),
                        ((ox + 8.4, oy - 7.02, z + 3.2), (ox + 9.6, oy - 6.98, z + 3.28))], POLE)
    mesh_obj("rt_vent", snowy([((ox + 2, oy - 2, z), (ox + 4.5, oy + 0.5, z + 1.2))]), [mat_flat("vent", C(120, 124, 130)), SNOWM])
    # a big old neon on the roof edge (seen from behind) + city around below
    mesh_obj("rt_neonframe", [((ox - 10, oy + 10.2, z), (ox - 9.8, oy + 10.4, z + 4)), ((ox - 2, oy + 10.2, z), (ox - 1.8, oy + 10.4, z + 4)), ((ox - 10, oy + 10.2, z + 3.9), (ox - 1.8, oy + 10.4, z + 4.1))], POLE)
    text3d("rt_neon", "WARSZAWA", (ox - 5.9, oy + 10.25, z + 2.2), 1.1, NEON_R, rot=(math.pi / 2, 0, math.pi))
    point((ox - 5.9, oy + 9.0, z + 2.2), 600, (1.0, 0.15, 0.12), 1.5).data.use_shadow = False
    city(ox - 160, ox + 160, oy - 160, oy + 100, seed=51, name="rt_city", step=32,
         avoid=lambda x, y: (abs(x - ox) < 30 and abs(y - oy) < 26) or (abs(x - ox) < 60 and 0 < y - oy < 110))
    mesh_obj("rt_park", [{"lo": (ox - 60, oy + 26, -0.3), "hi": (ox + 60, oy + 110, 0.0), "tile": 2}], SNOWGR)
    trees = [(ox + random.uniform(-50, 50), oy + random.uniform(32, 100)) for _ in range(40)]
    for i, (x, y) in enumerate(trees):
        bare_tree(x, y, random.uniform(5, 8), name=f"rt_tr{i}")
    for i, x in enumerate(range(-50, 51, 10)):
        for j, y in enumerate((40, 70, 100)):
            street_lamp(ox + x, oy + y, (0, -1), h=5, energy=0, name=f"rt_pl{i}_{j}", cone=False, light=False)
    road("rt_street", -160, 160, -7, 7, origin=(ox, oy - 20, 0))
    moving_cars("rt_cars", ox, oy - 160, oy + 160, 0.0, 0, 1, N)
    for i, x in enumerate(range(-150, 151, 25)):
        mesh_obj(f"rt_carsl{i}", [((ox + x - 0.4, oy - 22.5, 0.6), (ox + x + 0.4, oy - 21.5, 0.9))], HEADL)

def puff_smoke(name, loc, every=10, life=70):
    m = mat_emit(name + "m", (0.4, 0.4, 0.45), 0.4, alpha=0.35)
    k = 0
    for f in range(1 - life, N, every):
        p = mesh_obj(f"{name}{k}", [((-0.4, -0.4, -0.4), (0.4, 0.4, 0.4))], m, None, loc)
        p.scale = (0.3, 0.3, 0.3); p.keyframe_insert("scale", frame=f); p.keyframe_insert("location", frame=f)
        p.location = (loc[0] + random.uniform(-0.6, 0.6) + 1.5, loc[1] + random.uniform(-0.6, 0.6), loc[2] + 4.0)
        p.scale = (1.8, 1.8, 1.8); p.keyframe_insert("location", frame=f + life); p.keyframe_insert("scale", frame=f + life - 6)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=f + life)
        k += 1

# ===================================================================== rooms
WALLP_D = mat_tex("wallpd", 8, 8, None, 0.04, lambda x, y: C(50, 56, 66) if (x + y) % 4 else C(40, 46, 56))
WALLP_W = mat_tex("wallpw", 8, 8, None, 0.04, lambda x, y: C(214, 190, 160) if (x % 4) else C(200, 174, 146))
PARQ = mat_tex("parq2", 16, 16, None, 0.06, lambda x, y: C(130, 86, 52) if ((x // 4) + (y // 8)) % 2 else C(108, 70, 40))
def room(name, ox, oy, w=7.0, d=6.0, h=3.0, wall=WALLP_D, window=True, slope=False):
    """room with its open side towards -y (camera side); window in the back wall"""
    x0, x1, y1 = ox - w / 2, ox + w / 2, oy + d
    mesh_obj(name + "_floor", [{"lo": (x0, oy - 2, -0.2), "hi": (x1, y1, 0.0), "tile": 1}], PARQ)
    back = [((x0, y1, 0), (ox - 1.2, y1 + 0.2, h)), ((ox + 1.2, y1, 0), (x1, y1 + 0.2, h)), ((ox - 1.2, y1, 0), (ox + 1.2, y1 + 0.2, 0.9)), ((ox - 1.2, y1, 2.4), (ox + 1.2, y1 + 0.2, h))] if window \
        else [((x0, y1, 0), (x1, y1 + 0.2, h))]
    mesh_obj(name + "_walls", [{"lo": a, "hi": b, "tile": 1} for a, b in back + [((x0 - 0.2, oy - 2, 0), (x0, y1 + 0.2, h)), ((x1, oy - 2, 0), (x1 + 0.2, y1 + 0.2, h))]], wall)
    mesh_obj(name + "_ceil", [((x0 - 0.2, oy - 2, h), (x1 + 0.2, y1 + 0.2, h + 0.15))], mat_flat("ceilw", C(60, 58, 60)))
    if window:
        mesh_obj(name + "_wframe", [((ox - 1.3, y1 - 0.05, 0.8), (ox + 1.3, y1 + 0.02, 0.9)), ((ox - 1.3, y1 - 0.05, 2.4), (ox + 1.3, y1 + 0.02, 2.5)),
                                    ((ox - 1.3, y1 - 0.05, 0.9), (ox - 1.2, y1 + 0.02, 2.4)), ((ox + 1.2, y1 - 0.05, 0.9), (ox + 1.3, y1 + 0.02, 2.4)),
                                    ((ox - 0.04, y1 - 0.05, 0.9), (ox + 0.04, y1 + 0.02, 2.4)), ((ox - 1.2, y1 - 0.05, 1.62), (ox + 1.2, y1 + 0.02, 1.7))], TRIM)
        mesh_obj(name + "_sill", [((ox - 1.4, y1 - 0.3, 0.8), (ox + 1.4, y1 + 0.3, 0.9))], TRIM)
        mesh_obj(name + "_snowsill", [((ox - 1.2, y1 + 0.2, 0.9), (ox + 1.2, y1 + 0.45, 1.05))], SNOWM)

def window_view(ox, oy, name="wv", far=60):
    """skyline seen through a room window (cheap): rooftops, lit windows, PKiN, falling snow"""
    pkin(ox + 30, oy + far + 140, s=0.55, name=name + "_pk")
    city(ox - 120, ox + 120, oy + far, oy + far + 180, seed=zlib.crc32(name.encode()) % 100, name=name + "_city", step=30)
    snow_fx(name + "_snow", (ox, oy + 14, 2.0), (14, 14, 12), n=1200, flake=0.06)

def laptop(name, x, y, z, rz=0.0, screen=(0.6, 0.8, 1.0)):
    r = root_at(name, (x, y, z), rz)
    mesh_obj(name + "_b", [((-0.32, -0.22, 0), (0.32, 0.22, 0.03))], mat_flat("lapb", C(60, 62, 66)), r)
    mesh_obj(name + "_s", [((-0.32, 0.2, 0.03), (0.32, 0.23, 0.44))], mat_flat("lapb", C(60, 62, 66)), r)
    mesh_obj(name + "_g", [((-0.29, 0.195, 0.06), (0.29, 0.2, 0.41))], mat_emit(name + "glow", screen, 2.5), r)
    L = point((0, 0, 0), 40, screen, 0.3); L.parent = r; L.location = (0, -0.3, 0.3); L.data.use_shadow = False
    return r

def on_attic(ox=0, oy=0, bottles=False):
    night(0.15)
    room("att", ox, oy, 7.0, 6.0, 3.0, WALLP_D)
    window_view(ox, oy + 6.5, "att_wv")
    mesh_obj("att_desk", [((ox - 1.5, oy + 4.6, 0.75), (ox + 1.5, oy + 5.6, 0.82)), ((ox - 1.45, oy + 4.7, 0), (ox - 1.35, oy + 5.5, 0.75)), ((ox + 1.35, oy + 4.7, 0), (ox + 1.45, oy + 5.5, 0.75))], WOODD)
    laptop("att_lap", ox, oy + 5.0, 0.82, 0.0)
    mesh_obj("att_chair", [((ox - 0.35, oy + 3.6, 0.45), (ox + 0.35, oy + 4.2, 0.55)), ((ox - 0.35, oy + 3.5, 0.55), (ox + 0.35, oy + 3.6, 1.2)),
                           ((ox - 0.05, oy + 3.85, 0), (ox + 0.05, oy + 3.95, 0.45))], mat_flat("chairk", C(30, 30, 34)))
    mesh_obj("att_bed", [((ox + 2.0, oy + 0.5, 0), (ox + 3.5, oy + 4.5, 0.5)), ((ox + 2.0, oy + 0.5, 0.5), (ox + 3.5, oy + 1.2, 0.7))], [mat_flat("bedk", C(40, 44, 60))])
    mesh_obj("att_poster", [((ox - 3.48, oy + 2.0, 1.4), (ox - 3.46, oy + 3.4, 2.5))], mat_tex("poster", 8, 8, None, 0.0, lambda x, y: C(200, 40, 40) if y < 3 else C(30, 30, 30) if (x + y) % 3 else C(240, 200, 60)))
    mesh_obj("att_lamp", [((ox - 1.3, oy + 5.2, 0.82), (ox - 1.2, oy + 5.3, 1.3)), ((ox - 1.4, oy + 5.1, 1.3), (ox - 1.1, oy + 5.4, 1.45))], [mat_flat("lampk", C(30, 30, 30))])
    mesh_obj("att_bulb", [((ox - 1.34, oy + 5.14, 1.26), (ox - 1.16, oy + 5.36, 1.3))], mat_emit("abulb", (1, 0.7, 0.4), 6))
    point((ox - 1.25, oy + 5.0, 1.2), 60, (1, 0.7, 0.4), 0.3)
    point((ox, oy + 2.0, 2.7), 25, (0.6, 0.7, 1.0), 2.0).data.use_shadow = False
    if bottles:
        bt = []
        for (x, y) in ((ox + 0.9, oy + 5.0), (ox + 1.1, oy + 5.3), (ox - 0.9, oy + 5.35), (ox + 0.6, oy + 4.6)):
            bt += [((x - 0.06, y - 0.06, 0.82), (x + 0.06, y + 0.06, 1.12)), ((x - 0.025, y - 0.025, 1.12), (x + 0.025, y + 0.025, 1.24))]
        mesh_obj("att_bottles", bt, mat_flat("bottleg", C(60, 120, 50), emit=0.4))
        fl = [((ox + x - 0.06, oy + y - 0.2, 0), (ox + x + 0.06, oy + y + 0.2, 0.12)) for x, y in ((0.8, 3.0), (-1.2, 2.4), (1.6, 3.6))]
        mesh_obj("att_bottlesfloor", fl, mat_flat("bottleg2", C(80, 50, 30), emit=0.3))

def ruda_flat(ox=0, oy=0):
    night(0.15)
    room("rf", ox, oy, 7.0, 6.0, 3.0, WALLP_W)
    window_view(ox, oy + 6.5, "rf_wv")
    garland("rf_g1", (ox - 3.4, oy + 5.9, 2.7), (ox + 3.4, oy + 5.9, 2.7), sag=0.3, n=50, size=0.045)
    garland("rf_g2", (ox - 3.4, oy + 0.0, 2.7), (ox - 3.4, oy + 5.8, 2.7), sag=0.3, n=40, size=0.045)
    mesh_obj("rf_sofa", [((ox - 1.8, oy + 3.6, 0), (ox + 1.8, oy + 4.6, 0.5)), ((ox - 1.8, oy + 4.3, 0.5), (ox + 1.8, oy + 4.6, 1.1)),
                         ((ox - 1.8, oy + 3.6, 0.5), (ox - 1.5, oy + 4.6, 0.8)), ((ox + 1.5, oy + 3.6, 0.5), (ox + 1.8, oy + 4.6, 0.8))], mat_flat("sofa", C(120, 60, 70)))
    mesh_obj("rf_pillow", [((ox - 1.3, oy + 4.0, 0.5), (ox - 0.7, oy + 4.3, 0.95))], mat_flat("pillow", C(230, 200, 120)))
    xmas_tree("rf_tree", ox + 2.7, oy + 5.0, 0.0, h=2.2)
    mesh_obj("rf_shelf", [((ox - 3.4, oy + 1.5, 1.4), (ox - 3.0, oy + 2.7, 1.46))], WOODD)
    mesh_obj("rf_photo", [((ox - 3.38, oy + 1.72, 1.46), (ox - 3.3, oy + 2.28, 2.06))], mat_flat("photofr", C(40, 30, 24)))
    groups = {}
    px = 0.48 / 8
    for yy, row in enumerate(FACE_PIOTR_PH):
        for xx, col in enumerate(row):
            groups.setdefault(tuple(col), []).append(((ox - 3.3, oy + 1.76 + xx * px, 2.02 - (yy + 1) * px), (ox - 3.29, oy + 1.76 + (xx + 1) * px, 2.02 - yy * px)))
    for i, (col, bx) in enumerate(groups.items()):
        mesh_obj(f"rf_ph{i}", bx, mat_flat(f"rfph{i}", col, emit=0.25))
    mesh_obj("rf_ribbon", [((ox - 3.285, oy + 2.1 - 0.03 * k, 2.02 - 0.06 * k), (ox - 3.275, oy + 2.16 - 0.03 * k, 2.06 - 0.06 * k)) for k in range(6)], BLACK)
    mesh_obj("rf_candle", [((ox - 3.3, oy + 2.35, 1.46), (ox - 3.15, oy + 2.5, 1.66))], mat_flat("znicz", C(200, 30, 30), emit=1.5))
    mesh_obj("rf_flame", [((ox - 3.25, oy + 2.4, 1.66), (ox - 3.2, oy + 2.45, 1.76))], CANDLE)
    point((ox - 3.0, oy + 2.4, 1.8), 15, (1, 0.5, 0.3), 0.1)
    mesh_obj("rf_plant", [((ox - 2.8, oy + 5.2, 0), (ox - 2.4, oy + 5.6, 0.4)), ((ox - 3.0, oy + 5.0, 0.4), (ox - 2.2, oy + 5.8, 1.2))], [mat_flat("pot", C(170, 90, 60)), LEAF])
    point((ox, oy + 2.0, 2.6), 80, (1.0, 0.75, 0.5), 1.5)
    point((ox + 2.0, oy + 4.0, 1.6), 40, (1.0, 0.6, 0.4), 0.5).data.use_shadow = False

# ===================================================================== UI holograms
IG_RING = [mat_emit(f"igring{i}", c, 3) for i, c in enumerate([(1.0, 0.75, 0.15), (1.0, 0.25, 0.3), (0.75, 0.2, 0.9)])]
def holo_root(name, loc, rz, f_in, s=1.0, f_out=None):
    r = root_at(name, loc, rz)
    r.scale = (0, 0, 0); r.keyframe_insert("scale", frame=1); r.keyframe_insert("scale", frame=max(1, f_in))
    r.scale = (s * 1.08,) * 3; r.keyframe_insert("scale", frame=f_in + 5); r.scale = (s,) * 3; r.keyframe_insert("scale", frame=f_in + 8)
    if f_out:
        r.keyframe_insert("scale", frame=f_out); r.scale = (0, 0, 0); r.keyframe_insert("scale", frame=f_out + 5)
    return r

def ui_text(name, txt, x, z, size, mat, r, align="CENTER"):
    t = text3d(name, txt, (x, -0.075, z), size, mat, parent=r)
    t.data.align_x = align
    return t

def phone_frame(name, r, w=0.8, h=1.55):
    mesh_obj(name + "_body", [((-w, -0.05, -h), (w, 0.05, h))], mat_flat("phbody", C(18, 18, 20)), r)
    mesh_obj(name + "_scr", [((-w + 0.06, -0.06, -h + 0.08), (w - 0.06, -0.05, h - 0.08))], SCREEN_D, r)
    mesh_obj(name + "_edge", [((-w - 0.02, -0.04, -h - 0.02), (w + 0.02, 0.04, -h + 0.02)), ((-w - 0.02, -0.04, h - 0.02), (w + 0.02, 0.04, h + 0.02)),
                              ((-w - 0.02, -0.04, -h), (-w + 0.02, 0.04, h)), ((w - 0.02, -0.04, -h), (w + 0.02, 0.04, h))], mat_emit("phedge", (0.5, 0.6, 0.8), 1.5), r)

def avatar(name, r, x, z, rad, colors):
    ring = [((x + dx * 0.04 - 0.02, -0.068, z + dz * 0.04 - 0.02), (x + dx * 0.04 + 0.02, -0.062, z + dz * 0.04 + 0.02))
            for dx in range(-int(rad / 0.04) - 1, int(rad / 0.04) + 2) for dz in range(-int(rad / 0.04) - 1, int(rad / 0.04) + 2)
            if rad * 0.85 <= math.hypot(dx * 0.04, dz * 0.04) <= rad * 1.05]
    for i, m in enumerate(IG_RING):
        part = [b for k, b in enumerate(ring) if k % 3 == i]
        mesh_obj(f"{name}_ring{i}", part, m, r)
    # pixel-face inside: rows top->bottom, one mesh per colour
    px = rad * 1.3 / 8
    groups = {}
    for yy, row in enumerate(colors):
        for xx, col in enumerate(row):
            groups.setdefault(tuple(col), []).append(((x - 4 * px + xx * px, -0.07, z + 4 * px - (yy + 1) * px), (x - 3 * px + xx * px, -0.064, z + 4 * px - yy * px)))
    for i, (col, bx) in enumerate(groups.items()):
        key = "avpx_" + "_".join(str(int(v * 255)) for v in col)
        m = bpy.data.materials.get(key) or mat_emit(key, col, 1.6)
        mesh_obj(f"{name}_px{i}", bx, m, r)

def face_rows(skin, hair, eye, hat=None, beard=None):
    g = [[skin] * 8 for _ in range(8)]
    g[0] = [hat or hair] * 8; g[1] = [hat or hair] * 8 if hat else [hair, skin, skin, skin, skin, skin, skin, hair]
    g[3] = [skin, C(250, 250, 250), eye, skin, skin, eye, C(250, 250, 250), skin]
    g[5] = [skin, skin, skin, C(120, 50, 40), C(120, 50, 40), skin, skin, skin]
    if beard:
        for y in (5, 6, 7):
            for x in range(8):
                if not (y == 5 and x in (3, 4)):
                    g[y][x] = beard
    return g
FACE_PIOTR = face_rows(SKIN, C(110, 76, 44), C(70, 100, 150), hat=C(214, 160, 36))
FACE_PIOTR_PH = FACE_PIOTR
FACE_RUDA = face_rows(C(240, 206, 182), C(206, 86, 32), C(60, 150, 90))
FACE_ON = face_rows(C(224, 188, 160), C(30, 30, 34), C(66, 52, 40), hat=C(20, 20, 22), beard=C(48, 38, 32))

def ig_profile(name, loc, rz, f_in, user="piotr_", real="Piotr", bio=("sweet dreams",), face=FACE_PIOTR, stats=("12", "148", "201"), s=1.0, f_out=None, posts=None):
    r = holo_root(name, loc, rz, f_in, s, f_out)
    phone_frame(name, r)
    ui_text(name + "_user", user, 0.0, 1.3, 0.12, UI_W, r)
    avatar(name + "_av", r, -0.42, 0.88, 0.24, face)
    for i, (num, lab) in enumerate(zip(stats, ("posty", "obserw.", "obserwuje"))):
        ui_text(f"{name}_n{i}", num, 0.0 + i * 0.32, 0.93, 0.1, UI_W, r)
        ui_text(f"{name}_l{i}", lab, 0.0 + i * 0.32, 0.8, 0.055, UI_G, r)
    ui_text(name + "_real", real, -0.66, 0.5, 0.085, UI_W, r, "LEFT")
    for i, b in enumerate(bio):
        ui_text(f"{name}_bio{i}", b, -0.66, 0.34 - i * 0.12, 0.11, UI_W, r, "LEFT")
    mesh_obj(name + "_btn", [((-0.66, -0.07, 0.02 - 0.12 * (len(bio) - 1)), (0.66, -0.064, 0.16 - 0.12 * (len(bio) - 1)))], UI_BLUE, r)
    ui_text(name + "_btnt", "Obserwuj", 0.0, 0.09 - 0.12 * (len(bio) - 1), 0.07, UI_W, r)
    cols = posts or [C(30, 40, 80), C(200, 120, 40), C(60, 60, 70), C(230, 230, 240), C(40, 90, 60), C(150, 40, 50), C(240, 180, 60), C(70, 70, 120), C(30, 30, 30)]
    z0 = -0.18 - 0.12 * (len(bio) - 1)
    for i, cc in enumerate(cols):
        gx, gy = i % 3, i // 3
        mesh_obj(f"{name}_post{i}", [((-0.72 + gx * 0.485, -0.07, z0 - (gy + 1) * 0.42), (-0.72 + gx * 0.485 + 0.47, -0.064, z0 - gy * 0.42 - 0.02))],
                 mat_emit(f"post{i}{name}", cc, 1.3), r)
    return r

def ig_chat(name, loc, rz, f_in, title="piotr_", face=FACE_PIOTR, msgs=(), s=1.0, f_out=None):
    """msgs: [(frame, side 'L'/'R', text)]"""
    r = holo_root(name, loc, rz, f_in, s, f_out)
    phone_frame(name, r)
    avatar(name + "_av", r, -0.5, 1.3, 0.12, face)
    ui_text(name + "_title", title, -0.3, 1.3, 0.1, UI_W, r, "LEFT")
    mesh_obj(name + "_hdr", [((-0.74, -0.068, 1.12), (0.74, -0.064, 1.13))], UI_G, r)
    z = 0.95
    for i, (f, side, txt) in enumerate(msgs):
        w = min(0.68, 0.06 + len(txt) * 0.034)
        lines = [txt] if len(txt) <= 20 else [txt[:txt[:20].rfind(" ")], txt[txt[:20].rfind(" ") + 1:]]
        hh = 0.11 * len(lines) + 0.06
        x0 = -0.7 if side == "L" else 0.7 - 2 * w
        b = mesh_obj(f"{name}_bub{i}", [((x0, -0.07, z - hh), (x0 + 2 * w, -0.064, z))], UI_BUB if side == "L" else UI_BLUE, r)
        ts = [ui_text(f"{name}_txt{i}_{k}", ln, x0 + 0.06, z - 0.09 - 0.11 * k, 0.075, UI_W, r, "LEFT") for k, ln in enumerate(lines)]
        for ob in [b] + ts:
            hide(ob, [(1, True), (max(1, f), False)])
        z -= hh + 0.08
    return r

def typing_dots(name, r, x, z, f0, f1):
    for i in range(3):
        d = mesh_obj(f"{name}{i}", [((x + i * 0.09 - 0.03, -0.07, z - 0.03), (x + i * 0.09 + 0.03, -0.064, z + 0.03))], UI_W, r)
        hide(d, [(1, True), (f0, False), (f1, True)])
        for f in range(f0, f1, 12):
            d.location.z = 0; d.keyframe_insert("location", frame=f + i * 3); d.location.z = 0.04; d.keyframe_insert("location", frame=f + i * 3 + 4)
            d.location.z = 0; d.keyframe_insert("location", frame=f + i * 3 + 8)

# ===================================================================== story props
def face_rz(frm, to):
    """rz that turns a -Y-facing object at frm towards the point to"""
    return math.atan2(to[0] - frm[0], -(to[1] - frm[1]))

def memory_holo(name, loc, f_in, f_out=None, rz=0.0, s=1.0):
    """sepia hologram of the two of them ten years ago: hand in hand under a lamp, hearts"""
    r = holo_root(name, loc, rz, f_in, s, f_out)
    mesh_obj(name + "_frame", [((-1.6, -0.02, -0.2), (1.6, 0.02, -0.12)), ((-1.6, -0.02, 2.9), (1.6, 0.02, 2.98)), ((-1.6, -0.02, -0.2), (-1.52, 0.02, 2.98)),
                               ((1.52, -0.02, -0.2), (1.6, 0.02, 2.98))], mat_emit("memfr", (1.0, 0.8, 0.5), 2.5), r)
    mesh_obj(name + "_bg", [((-1.52, 0.05, -0.12), (1.52, 0.06, 2.9))], mat_emit("membg", (0.25, 0.16, 0.08), 1.0, alpha=0.55), r)
    a = on_char(name + "_on", (0, 0, 0), tag=None, hood=False)
    b = ruda(name + "_ru", (0, 0, 0), tag=None)
    for c, x in ((a, -0.4), (b, 0.4)):
        c.root.parent = r; c.root.location = (x, 0, 0); c.root.scale = (0.7, 0.7, 0.7)
        ghost_all(c, (1.0, 0.78, 0.5), 0.8)
    arm_fwd(a.armR, [(1, 0.5)]); ky(a.armR, 1, 0.35); arm_fwd(b.armL, [(1, 0.5)]); ky(b.armL, 1, -0.35)
    hr = heart_obj(name + "_heart", r, (0, -0.05, 2.0), HEART); hr.scale = (0.6, 0.6, 0.6)
    return r

def coffin(name, loc, f_nail, label="PRZYKRYWKA"):
    x, y, z = loc
    body = [((x - 0.7, y - 1.8, z), (x + 0.7, y + 1.8, z + 0.7)), ((x - 0.85, y - 0.9, z), (x + 0.85, y + 0.5, z + 0.7))]
    mesh_obj(name + "_body", body, WOODD)
    lid = mesh_obj(name + "_lid", [((-0.75, -1.85, 0), (0.75, 1.85, 0.12)), ((-0.9, -0.95, 0), (0.9, 0.55, 0.12))], mat_r("lid", C(90, 58, 36), 0.5), None, (x, y, z + 0.7))
    mesh_obj(name + "_crossl", [((x - 0.06, y - 1.2, z + 0.82), (x + 0.06, y + 0.4, z + 0.86)), ((x - 0.35, y - 0.25, z + 0.82), (x + 0.35, y - 0.13, z + 0.86))], GILT)
    t = text3d(name + "_lab", label, (x, y + 1.05, z + 0.86), 0.24, mat_emit("coflab", (1, 0.85, 0.4), 2.5), rot=(0, 0, 0))
    nail = mesh_obj(name + "_nail", [((-0.05, -0.05, 0), (0.05, 0.05, 1.4)), ((-0.18, -0.18, 1.4), (0.18, 0.18, 1.5))], mat_r("nail", C(150, 150, 160), 0.3), None, (x + 0.45, y - 1.4, z + 4.5))
    locs(nail, [(1, (x + 0.45, y - 1.4, z + 4.5)), (f_nail - 8, (x + 0.45, y - 1.4, z + 3.0)), (f_nail, (x + 0.45, y - 1.4, z - 0.4))])
    flash(name + "_fl", (x + 0.45, y - 1.4, z + 1.0), f_nail, 0.5)
    return nail

def ai_robot(name, loc, f_in, rz=0.0, s=1.0):
    r = holo_root(name, loc, rz, f_in, s)
    cy = mat_emit("aicy", (0.2, 0.9, 1.0), 2.2); dk = mat_flat("aidk", C(30, 40, 50))
    mesh_obj(name + "_head", [((-0.45, -0.35, 1.3), (0.45, 0.35, 2.0))], dk, r)
    mesh_obj(name + "_eyes", [((-0.3, -0.37, 1.6), (-0.1, -0.35, 1.78)), ((0.1, -0.37, 1.6), (0.3, -0.37 + 0.02, 1.78)), ((-0.2, -0.37, 1.42), (0.2, -0.35, 1.48))], cy, r)
    mesh_obj(name + "_ant", [((-0.03, -0.03, 2.0), (0.03, 0.03, 2.3)), ((-0.08, -0.08, 2.3), (0.08, 0.08, 2.46))], cy, r)
    mesh_obj(name + "_body", [((-0.5, -0.3, 0.3), (0.5, 0.3, 1.25))], dk, r)
    mesh_obj(name + "_chest", [((-0.3, -0.32, 0.6), (0.3, -0.3, 1.0))], cy, r)
    text3d(name + "_ai", "AI", (0, -0.34, 0.8), 0.28, mat_emit("aitxt", (0.02, 0.05, 0.08), 1.0), parent=r)
    for sx in (-1, 1):
        a = mesh_obj(f"{name}_arm{sx}", [((-0.1, -0.1, -0.6), (0.1, 0.1, 0.05))], dk, r, (sx * 0.62, 0, 1.15))
        for f in range(f_in + 8, N, 8):
            kx(a, f, -1.2 + 0.25 * sx); kx(a, f + 4, -1.0 - 0.25 * sx)
    hov = r.location.z
    for f in range(1, N + 30, 30):
        klz(r, f, hov); klz(r, f + 15, hov + 0.12)
    return r

def pow_fx(name, loc, f0, txt="POW!", size=0.7):
    t = ftext(name, txt, loc, size,(1, 0.85, 0.2), f0, f0 + 24)
    flash(name + "_fl", loc, f0, 0.6)
    stars = []
    for i in range(5):
        s = mesh_obj(f"{name}_st{i}", [((-0.07, -0.07, -0.07), (0.07, 0.07, 0.07))], GILT, None, loc)
        a = i / 5 * 2 * math.pi
        s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=1); s.keyframe_insert("scale", frame=f0)
        s.scale = (1, 1, 1); s.keyframe_insert("scale", frame=f0 + 2); s.keyframe_insert("location", frame=f0)
        s.location = (loc[0] + 0.9 * math.cos(a), loc[1] + 0.3 * math.sin(a), loc[2] + 0.9 * math.sin(a)); s.keyframe_insert("location", frame=f0 + 10)
        s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=f0 + 16)
    return t

def dizzy_stars(c, f0, f1, z=2.25):
    piv = link(bpy.data.objects.new(c.name + "_dz", None)); piv.parent = c.root; piv.location = (0, 0, z)
    for i in range(4):
        a = i / 4 * 2 * math.pi
        mesh_obj(f"{c.name}_dzs{i}", [((-0.06, -0.06, -0.06), (0.06, 0.06, 0.06))], GILT, piv, (0.4 * math.cos(a), 0.4 * math.sin(a), 0))
    hide(piv, [(1, True), (f0, False), (f1, True)])
    lin_keys(True); rotz(piv, [(f0, 0), (f1, (f1 - f0) * 0.25)]); lin_keys(False)

def sweat(c, f0):
    d = mesh_obj(c.name + "_sweat", [((-0.04, -0.04, -0.06), (0.04, 0.04, 0.06))], mat_flat("sweatm", C(120, 190, 255), emit=2.5), c.head, (0.3, -0.2, 0.45))
    d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=f0)
    d.scale = (1, 1, 1); d.keyframe_insert("scale", frame=f0 + 3); d.keyframe_insert("location", frame=f0 + 3)
    d.location.z = 0.1; d.keyframe_insert("location", frame=f0 + 20)

def red_hoodie_prop(name, parent=None, loc=(0, 0, 0)):
    return mesh_obj(name, [((-0.3, -0.12, -0.3), (0.3, 0.12, 0.25), 0), ((-0.42, -0.1, 0.05), (-0.3, 0.1, 0.25), 0), ((0.3, -0.1, 0.05), (0.42, 0.1, 0.25), 0),
                           ((-0.18, -0.13, 0.12), (-0.14, -0.12, 0.25), 1), ((0.14, -0.13, 0.12), (0.18, -0.12, 0.25), 1)], [mat_flat("rhp", C(190, 26, 34)), WHITE], parent, loc)

# ===================================================================== shots
# ===================================================================== shot helpers
def sit(c, seat=0.52, ground=0.0, f=1):
    """sit on a seat whose top is at `seat` (legs forward, towards the face direction)"""
    klz(c.root, f, ground + seat - 0.625)
    kx(c.legL, f, -1.5); kx(c.legR, f, -1.5)

def stand_up(c, f0, f1, ground=0.0):
    kx(c.legL, f0, -1.5); kx(c.legR, f0, -1.5); kx(c.legL, f1, 0); kx(c.legR, f1, 0)
    klz(c.root, f0, c.root.location.z); klz(c.root, f1, ground)

def screen_flash(f, n=3, col=(1, 1, 1), name="sflash"):
    p = mesh_obj(name, [((-3, -3, -0.01), (3, 3, 0.0))], mat_emit(name + "m", col, 6.0), CAM, (0, 0, -0.4))
    hide(p, [(1, True), (f, False), (f + n, True)])
    return p

def sparks(name, parent, local, f0, f1, every=2, spread=1.0):
    m = mat_emit("sparkm", (1.0, 0.7, 0.2), 12)
    k = 0
    for f in range(f0, f1, every):
        s = mesh_obj(f"{name}{k}", [((-0.04, -0.04, -0.04), (0.04, 0.04, 0.04))], m, parent, local)
        s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=1); s.keyframe_insert("scale", frame=f)
        s.scale = (1, 1, 1); s.keyframe_insert("scale", frame=f + 1); s.keyframe_insert("location", frame=f)
        s.location = (local[0] + random.uniform(-0.6, 0.3) * spread, local[1] + random.uniform(-1, 1) * spread, local[2] + random.uniform(0.2, 0.8))
        s.keyframe_insert("location", frame=f + 8); s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=f + 9)
        k += 1

def shake(f0, f1, amp=0.08):
    rnd = random.Random(f0)
    for f in range(f0, f1 + 1, 2):
        p = cam_at(f); k = amp * (1 - (f - f0) / max(1, f1 - f0))
        CAM.location = (p[0] + rnd.uniform(-k, k), p[1] + rnd.uniform(-k, k), p[2] + rnd.uniform(-k, k))
        CAM.keyframe_insert("location", frame=f)
    CAM.location = cam_at(f1 + 2); CAM.keyframe_insert("location", frame=f1 + 2)

def face_mask(c, rows, f_on, name=None):
    name = name or c.name + "_mask"
    piv = link(bpy.data.objects.new(name, None)); piv.parent = c.head; piv.location = (0, -0.265, 0.25)
    groups = {}
    px = 0.54 / 8
    for yy, row in enumerate(rows):
        for xx, col in enumerate(row):
            groups.setdefault(tuple(col), []).append(((-0.27 + xx * px, -0.01, 0.27 - (yy + 1) * px), (-0.27 + (xx + 1) * px, 0.0, 0.27 - yy * px)))
    for i, (col, bx) in enumerate(groups.items()):
        mesh_obj(f"{name}{i}", bx, mat_flat(f"{name}c{i}", col), piv)
    pop(piv, f_on, 4)
    return piv

def capture_world(before, name="world"):
    w = link(bpy.data.objects.new(name, None))
    for ob in bpy.data.objects:
        if ob.name not in before and ob.parent is None and ob is not w:
            ob.parent = w
    return w

def moon2(loc, r=30, name="moon"):
    m = mesh_obj(name, [{"lo": a, "hi": b, "tile": 8} for a, b in disc(0, 0, r, -0.5, 0.5, step=r / 8)],
                 mat_tex("moonm2", 8, 8, None, 0.0, lambda x, y: C(236, 236, 220) if random.random() > 0.2 else C(200, 200, 190), emit=2.2), None, loc)
    m.rotation_euler.x = math.pi / 2
    return m

def emit_anim(ob, keys, name=None):
    """own copy of the material of ob; keys = [(frame, strength)]"""
    m = ob.data.materials[0].copy(); ob.data.materials[0] = m
    b = [n for n in m.node_tree.nodes if n.type in ("BSDF_PRINCIPLED", "EMISSION")][0]
    sock = b.inputs["Emission Strength"] if b.type == "BSDF_PRINCIPLED" else b.inputs["Strength"]
    for f, v in keys:
        sock.default_value = v; sock.keyframe_insert("default_value", frame=f)
    return m

def energy_keys(L, keys):
    for f, e in keys:
        L.data.energy = e; L.data.keyframe_insert("energy", frame=f)

def call_holo(name, loc, rz, f_in, who="MAMA", s=0.5):
    r = holo_root(name, loc, rz, f_in, s)
    phone_frame(name, r)
    ui_text(name + "_t1", "Dzwonię...", 0.0, 1.0, 0.13, UI_G, r)
    ui_text(name + "_t2", who, 0.0, 0.6, 0.3, UI_W, r)
    avatar(name + "_av", r, 0.0, -0.1, 0.35, face_rows(C(236, 200, 176), C(150, 150, 150), C(80, 80, 80)))
    mesh_obj(name + "_btn", [((-0.25, -0.07, -1.15), (0.25, -0.064, -0.85))], mat_emit("callg", (0.2, 0.9, 0.3), 2.5), r)
    for k in range(3):
        rr = mesh_obj(f"{name}_wave{k}", [((0.35 + k * 0.12, -0.07, 0.45), (0.38 + k * 0.12, -0.064, 0.75))], UI_W, r)
        hide(rr, [(1, True)] + [(f, (f // 6 + k) % 3 == 0) for f in range(f_in, N, 6)])
    return r

def truth_holo(name, loc, rz, f_in, s=0.6):
    r = holo_root(name, loc, rz, f_in, s)
    mesh_obj(name + "_frame", [((-1.6, -0.02, -0.2), (1.6, 0.02, -0.12)), ((-1.6, -0.02, 2.9), (1.6, 0.02, 2.98)), ((-1.6, -0.02, -0.2), (-1.52, 0.02, 2.98)),
                               ((1.52, -0.02, -0.2), (1.6, 0.02, 2.98))], mat_emit("trfr", (1.0, 0.25, 0.2), 2.5), r)
    mesh_obj(name + "_bg", [((-1.52, 0.05, -0.12), (1.52, 0.06, 2.9))], mat_emit("trbg", (0.2, 0.03, 0.03), 1.0, alpha=0.55), r)
    t = tram(name + "_tram", (0, 0, 0), 0.0, sections=1, light=False, pantograph=False)
    t.parent = r; t.location = (-0.4, 0.3, 0.15); t.scale = (0.13, 0.13, 0.13)
    p = piotr(name + "_pi", (0, 0, 0), tag=None); p.root.parent = r; p.root.location = (0.95, 0.2, 0.15); p.root.scale = (0.55, 0.55, 0.55)
    ghost_all(p, (0.7, 0.85, 1.0), 0.6)
    p.root.rotation_euler.z = 0.5
    return r

def walkers(n, area, f0, f1, seed=7, z=0.0):
    """background passers-by walking through the snow"""
    rnd = random.Random(seed); out = []
    for i in range(n):
        x0, y = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3])
        d = rnd.choice([-1, 1]) * rnd.uniform(5, 9)
        c = passer(300 + seed * 10 + i, (x0, y, z)); move(c, [(f0, (x0, y)), (f1, (x0 + d, y))], period=16)
        out.append(c)
    return out

# ===================================================================== shots
def shot1():   # title: the Vistula, Świętokrzyski bridge and the skyline; the bridge lamps die one by one
    night(0.16, glow=(0.10, 0.06, 0.05))
    skyline(0, 0, pk=(40, 420), bridge=True)
    moon2((-330, 1500, 330), 55)
    bl = sorted([lp for lp in LAMPS if lp.root.name.startswith("bridge_l")], key=lambda l: -l.root.location.y)
    for i, lp in enumerate(bl):
        lamp_off(lp, 26 + i * 2)
    moving_cars("brc", 0, -60, 175, 7.0, 10, 1, N, lanes=(-7.5, -3.5, 3.5, 7.5), speed_frames=700)
    snow_fx("snow1", (-30, -40, 30), (90, 90, 50), n=9000, flake=0.1)
    raytrace(True)
    cam([(1, (-46.0, -88.0, 26.0), (25.0, 300.0, 70.0)), (N, (-40.0, -76.0, 29.0), (25.0, 300.0, 72.0))], lens=30)

def shot2():   # he remembers his love from ten years ago and stalks his ex on Instagram (Plac Grzybowski)
    k1 = PF(1)
    lamps = grzybowski(0, 0)
    bench(0.0, -2.0, 0.0, "bench2")
    o = on_char(pos=(0.0, -2.05, 0.0)); place(o, (0.0, -2.05), (0.0, -10.0)); sit(o, 0.52, 0.0)
    idle(o, 1, N); phone_in_hand(o); arm_fwd(o.armR, [(1, 1.25)]); kx(o.head, 1, 0.12)
    kx(o.head, 40, 0.12); kx(o.head, 48, -0.25); kx(o.head, k1 - 10, -0.25); kx(o.head, k1, 0.35)
    memory_holo("mem2", (2.3, -2.4, 1.2), 34, f_out=k1 - 4)
    ftext("lat10", "10 LAT TEMU", (2.3, -2.5, 4.0), 0.42, (1.0, 0.8, 0.5), 38, k1 - 4)
    ig_profile("ig_ruda", (1.6, -3.2, 2.15), face_rz((1.6, -3.2), (3.4, -6.1)), k1 + 2, user="ruda.mokotow", real="Ruda", bio=("Warszawa, Mokotów",), face=FACE_RUDA,
               stats=("87", "1204", "312"), s=0.75, posts=[C(200, 80, 40), C(240, 200, 150), C(150, 30, 40), C(60, 60, 90), C(230, 230, 240), C(200, 120, 60), C(90, 40, 40), C(240, 170, 120), C(40, 40, 50)])
    ftext("stalk", "STALKUJE...", (-1.2, -2.6, 3.1), 0.3, (1.0, 0.3, 0.3), k1 + 22)
    tr = tram("tr2", (-90, 8.4, 0), 0.0, dest="18 MOKOTÓW")
    lin_keys(True); locs(tr, [(1, (-70.0, 8.4, 0)), (N, (40.0, 8.4, 0))]); lin_keys(False)
    walkers(5, (-40, 40, -24, -14), 1, N, seed=2, z=0.15)
    snow_fx("snow2", (0, -8, 8), (40, 40, 18), n=9000, flake=0.07)
    cuts([(0, (0.0, -40.0, 18.0), (0.0, 20.0, 20.0), (1.4, -9.5, 2.6), (0.9, -2.0, 1.9)),
          (1, (3.6, -6.4, 2.0), (1.0, -2.4, 1.9), (3.2, -5.8, 2.0), (1.0, -2.4, 1.9))])

def shot3():   # heading for Mokotów, his tram hits Piotr on Plac Unii Lubelskiej (symbolic: flash, the beanie in the snow)
    k1, k2 = PF(1), PF(2)
    lamps = plac_unii(0, 0)
    tr = tram("tr3", (1.6, 58.4, 0), rz=-math.pi / 2, dest="18 MOKOTÓW")
    lin_keys(True); locs(tr, [(1, (1.6, 58.4, 0)), (165, (1.6, 14.1, 0))]); lin_keys(False)
    locs(tr, [(165, (1.6, 14.1, 0)), (183, (1.6, 11.6, 0))])
    sparks("tsp", tr, (13.0, 1.2, 0.1), 150, 183); sparks("tsp2", tr, (13.0, -1.2, 0.1), 151, 183)
    p = piotr(pos=(-4.6, 0.4, 0.0)); place(p, (-4.6, 0.4), (4.0, 0.4))
    move(p, [(k2 - 6, (-4.6, 0.4)), (160, (1.3, 0.4))], period=16)
    phone_in_hand(p); arm_fwd(p.armR, [(1, 1.25)]); kx(p.head, 1, 0.35)
    kx(p.head, 150, 0.35); kx(p.head, 156, 0.0); kz(p.head, 150, 0.0); kz(p.head, 156, 1.1)
    exclaim(p, 152, "!", (1, 0.2, 0.2), z=3.0)
    hide(p.root, [(1, False), (165, True)])
    bn = mesh_obj("beanie_fly", [((-0.28, -0.28, 0.0), (0.28, 0.28, 0.26)), ((-0.08, -0.08, 0.26), (0.08, 0.08, 0.36))], mat_flat("beanfly", C(214, 160, 36)), None, (1.3, 0.4, 2.0))
    locs(bn, [(1, (1.3, 0.4, 2.0)), (165, (1.3, 0.4, 2.0)), (171, (3.6, -1.6, 3.4)), (178, (5.4, -3.8, 0.18))])
    rotx(bn, [(165, 0), (178, 3.0)]); rotz(bn, [(165, 0), (178, 4.0)]); hide(bn, [(1, True), (165, False)])
    ph = mesh_obj("phone_snow", [((-0.1, -0.17, 0.18), (0.1, 0.17, 0.21), 0), ((-0.085, -0.155, 0.21), (0.085, 0.155, 0.212), 1),
                                 ((-0.06, -0.02, 0.212), (0.07, -0.005, 0.214), 2), ((0.0, -0.12, 0.212), (0.012, 0.1, 0.214), 2)],
                  [BLACK, mat_emit("phsnow", (0.7, 0.8, 1.0), 3.0), BLACK], None, (4.4, -2.9, 0))
    ph.rotation_euler.z = 0.6; hide(ph, [(1, True), (166, False)])
    point((4.4, -2.9, 0.5), 0, (0.6, 0.75, 1.0), 0.2).data.keyframe_insert("energy", frame=165)
    L = bpy.data.objects[-1] if False else None
    screen_flash(165, 3)
    # where the ex lives: a map pin over Mokotów in the south
    pin = mesh_obj("pin", [((-1.2, -0.3, 2.4), (1.2, 0.3, 4.8)), ((-0.6, -0.3, 1.2), (0.6, 0.3, 2.4)), ((-0.2, -0.3, 0.0), (0.2, 0.3, 1.2))],
                   mat_emit("pinm", (1.0, 0.2, 0.25), 4.0), None, (6.0, -70.0, 26.0))
    pop(pin, k1 + 2, 5)
    heart_obj("pinheart", pin, (0, -0.35, 3.1), HEART).scale = (1.2, 1.2, 1.2)
    ftext("mokotow", "MOKOTÓW", (6.0, -70.0, 34.0), 3.0, (1.0, 0.85, 0.4), k1 + 4)
    ftext("exhere", "TU MIESZKAŁA EX", (6.0, -70.0, 22.0), 2.0, (1.0, 0.5, 0.6), k1 + 14)
    walkers(4, (-14, 14, 13, 18), 1, N, seed=3)
    snow_fx("snow3", (2, 4, 10), (50, 60, 22), n=12000, flake=0.08)
    # A: inside the tram (far away), the street sliding past the windows
    TX = -3000
    before = set(bpy.data.objects.keys())
    street_row("ts_n", -160, 160, 0, origin=(TX, 9.0, 0), seed=61, hmin=15, hmax=21)
    street_row("ts_s", -160, 160, 0, rz=math.pi, origin=(TX, -9.0, 0), seed=62, hmin=15, hmax=21)
    mesh_obj("ts_ground", [{"lo": (TX - 170, -9, -0.6), "hi": (TX + 170, 9, -0.3), "tile": 2}], ASPHALT)
    for i, x in enumerate(range(-150, 151, 22)):
        street_lamp(TX + x, 6.0, (0, -1), h=7.5, energy=600, name=f"ts_l{i}", cone=False)
        street_lamp(TX + x + 11, -6.0, (0, 1), h=7.5, energy=600, name=f"ts_m{i}", cone=False)
    snow_fx("ts_snow", (TX, 0, 4), (60, 30, 10), n=5000, flake=0.06)
    w = capture_world(before, "ts_world")
    lin_keys(True); locs(w, [(1, (0, 0, 0)), (60, (22.0, 0, 0))]); lin_keys(False)
    tram_inside("tin", TX, 0.0, 20.0, clear=(1.6,))
    o = on_char(pos=(TX + 2.5, -0.75, 0.35)); place(o, (TX + 2.5, -0.75), (TX - 5, -0.75)); sit(o, 0.6, 0.35)
    phone_in_hand(o); arm_fwd(o.armR, [(1, 1.2)]); kx(o.head, 1, 0.3); kz(o.head, 18, 0.0); kz(o.head, 26, 0.9); kz(o.head, 44, 0.9); kz(o.head, 50, 0.0)
    for i, x in enumerate((-4.1, 6.9)):
        q = passer(400 + i, (TX + x, 0.75, 0.35)); place(q, (TX + x, 0.75), (TX - 10, 0.75)); sit(q, 0.6, 0.35); idle(q, 1, N)
    ftext("kier", "→ MOKOTÓW", (TX + 0.9, -0.3, 2.45), 0.16, (1.0, 0.8, 0.3), 12, k1 - 4, rot=(math.pi / 2, 0, -math.pi / 2))
    cuts([(0, (TX + 0.85, 0.2, 1.8), (TX + 2.5, -0.9, 1.45), (TX + 0.95, 0.15, 1.78), (TX + 2.5, -0.9, 1.45)),
          (1, (34.0, 72.0, 30.0), (0.0, 0.0, 0.0), (28.0, 60.0, 26.0), (0.0, -10.0, 0.0)),
          (2, (-1.0, -10.5, 1.7), (1.0, 20.0, 2.6), (-0.8, -10.0, 1.7), (1.0, 20.0, 2.6)),
          (0.95, (6.6, -5.4, 0.75), (5.3, -3.6, 0.25), (6.5, -5.3, 0.7), (5.3, -3.6, 0.25))])
    shake(165, 172, 0.12)

BAR_CAM = ((-1.9, 2.0, 1.95), (0.7, 6.7, 1.45))
R_SEAT, B_SEAT, O_SPOT = (-0.6, 7.25), (0.6, 7.25), (2.1, 6.0)

def shot4():   # some time later he spots Ruda and her new boyfriend in the bar 'Newonce' and asks for his red hoodie - or should he call her mum
    k1, k2, k3, k4, k5 = PF(1), PF(2), PF(3), PF(4), PF(5)
    bar_newonce(0, 0)
    bar_patrons(0, 0, 5)
    r = ruda(pos=(*R_SEAT, 0.02)); place(r, R_SEAT, (R_SEAT[0], 0)); sit(r, 0.83, 0.02); idle(r, 1, N)
    b = bartek(pos=(*B_SEAT, 0.02)); place(b, B_SEAT, (B_SEAT[0], 0)); sit(b, 0.83, 0.02); idle(b, 1, N)
    kz(r.head, 1, -0.7); kz(b.head, 1, 0.7)            # looking at each other
    laugh(b, 20, 60, 7); nod_talk(r, 60, 120, 8)
    arm_fwd(r.armR, [(1, 0.9)]); arm_fwd(b.armL, [(1, 0.9)])
    mesh_obj("drinks", [((-0.3, 7.95, 1.2), (-0.17, 8.08, 1.42)), ((0.2, 7.95, 1.2), (0.33, 8.08, 1.46))], mat_flat("drinkm", C(220, 150, 60), emit=0.6))
    o = on_char(pos=(-14.0, -2.0, 0.15)); place(o, (-14.0, -2.0), (0, -2.0))
    move(o, [(1, (-14.0, -2.0)), (k2 - 4, (-3.4, -1.3))], period=16)
    face(o, k2 - 2, (-3.4, 5.0), turn=4); idle(o, k2, k3)
    exclaim(o, k2 + 30, "!", (1, 0.85, 0.2), z=3.0)
    teleport(o, k3 - 3, (0.6, 1.4, 0.02))
    move(o, [(k3 - 2, (0.6, 1.4)), (k3 + 26, O_SPOT)], period=14)
    face(o, k3 + 28, (0.0, 7.0), turn=4)
    for f in range(k4, N - 10, 18):
        arm_fwd(o.armL, [(f, 0.2), (f + 6, 1.1), (f + 12, 0.2)])
    kz(r.head, k3 + 20, -0.7); kz(r.head, k3 + 28, 0.75); kz(b.head, k3 + 22, 0.7); kz(b.head, k3 + 30, 0.9)
    exclaim(r, k3 + 30, "!", (1, 0.6, 0.3), z=2.9)
    ftext("pozniej", "JAKIŚ CZAS PÓŹNIEJ", (-2.0, -3.2, 6.6), 0.55, (0.8, 0.9, 1.0), 6, k2 + 2)
    hh = red_hoodie_prop("hoodie_q", None, (1.05, 6.55, 2.85)); hh.scale = (1.5, 1.5, 1.5); pop(hh, k4 + 2, 5, 1.5)
    con = hh.constraints.new("TRACK_TO"); con.target = CAM; con.track_axis = "TRACK_NEGATIVE_Y"; con.up_axis = "UP_Z"
    ftext("bluza", "ODDASZ MOJĄ BLUZĘ?", (1.05, 6.55, 3.45), 0.17, (1.0, 0.4, 0.35), k4 + 6, k5)
    call_holo("call_mama", (1.25, 6.4, 2.35), face_rz((1.25, 6.4), BAR_CAM[0]), k5 + 2, "MAMA", s=0.38)
    hide(hh, [(k5, True)])
    walkers(4, (-30, 30, -24, -20), 1, N, seed=4, z=0.15)
    snow_fx("snow4", (-2, -6, 6), (30, 26, 14), n=7000, flake=0.06)
    cuts([(0, (-9.0, -21.0, 7.5), (-2.0, 0.0, 4.0), (-7.0, -18.0, 6.0), (-2.0, 0.0, 3.5)),
          (2, (-4.2, -6.4, 2.0), (-0.2, 7.0, 1.5), (-3.6, -5.6, 1.9), (-0.2, 7.0, 1.5)),
          (3, (-2.3, 1.4, 2.0), (0.6, 6.6, 1.5), BAR_CAM[0], BAR_CAM[1])])

def _bar_trio():
    bar_newonce(0, 0)
    bar_patrons(0, 0, 2)
    r = ruda(pos=(*R_SEAT, 0.02)); place(r, R_SEAT, (R_SEAT[0], 0))
    b = bartek(pos=(*B_SEAT, 0.02)); place(b, B_SEAT, (B_SEAT[0], 0))
    o = on_char(pos=(*O_SPOT, 0.02)); place(o, O_SPOT, (0.0, 7.0))
    snow_fx("snowbar", (0, -9, 6), (30, 14, 14), n=3000, flake=0.06)
    return r, b, o

def shot5():   # Ruda tells the new one that 'he' is her old stalker - and Bartek punches the narrator
    k1, k2, k3 = PF(1), PF(2), PF(3)
    r, b, o = _bar_trio()
    sit(r, 0.83, 0.02); sit(b, 0.83, 0.02); idle(r, 1, N); idle(o, 1, k3)
    kz(r.head, 1, 0.75); kz(r.head, 10, 0.75); kz(r.head, 16, -0.7); nod_talk(r, 16, k2 + 20, 6)
    kz(b.head, 1, 0.9); kz(b.head, 14, -0.7); kz(b.head, k2 + 4, -0.7); kz(b.head, k2 + 10, 0.9)
    arm_fwd(r.armR, [(16, 0.0), (22, 0.9), (k2, 0.9), (k2 + 6, 0.0)])
    point_at(r, k2, O_SPOT, arm="L")
    st = swap_tag(o, "Stalker", k2 + 4, col_spark=C(255, 80, 80))
    exclaim(b, k2 + 14, "!", (1, 0.2, 0.2), z=3.1)
    stand_up(b, k3 - 22, k3 - 12, 0.02)
    BP = (1.15, 6.75)
    move(b, [(k3 - 12, B_SEAT), (k3 + 2, BP)], period=10); face(b, k3 + 4, O_SPOT, turn=3)
    arm_fwd(b.armR, [(k3 + 8, 0.0), (k3 + 14, -0.6), (k3 + 18, 1.7), (k3 + 26, 1.6), (k3 + 34, 0.2)])
    fp = k3 + 18
    face(o, k3 + 4, BP, turn=3)
    lean_fall(o, fp, fp + 8)
    for f in (fp, fp + 8):
        klz(o.root, f, 0.02 if f == fp else 0.29)
    heart_bar(o, 10, 3.35, lose_at=fp + 2, keep=3)
    hide(st, [(fp + 3, True)]); t2 = name_tag("Stalker", o.hb, 1.4); hide(t2, [(1, True), (fp + 3, False)])
    for h in [ob for ob in bpy.data.objects if ob.parent == o.hb and ob is not t2]:
        locs(h, [(fp + 2, tuple(h.location)), (fp + 8, (h.location.x, h.location.y, 1.0))])
    pow_fx("pow5", (1.45, 6.0, 1.2), fp, "POW!", 0.5)
    dizzy_stars(o, fp + 10, N + 5, z=0.5)
    cuts([(0, BAR_CAM[0], BAR_CAM[1], (-1.6, 2.3, 1.9), BAR_CAM[1]),
          (3, (-1.0, 2.6, 1.8), (1.5, 6.3, 1.3), (-0.9, 2.7, 1.75), (1.7, 6.0, 1.0))])
    shake(fp, fp + 8, 0.1)

def _on_down(o, f=1):
    kx(o.root, f, -math.pi / 2); klz(o.root, f, 0.29)

def shot6():   # Ruda pushes her boyfriend away and checks whether 'he' survived
    r, b, o = _bar_trio()
    sit(r, 0.83, 0.02); idle(r, 1, 8); idle(b, 1, N)
    kz(r.head, 1, 0.75)
    BP = (1.15, 6.75)
    place(b, BP, O_SPOT)
    face(o, 1, (1.15, 6.75)); _on_down(o)
    heart_bar(o, 10, 1.0, lose_at=1, keep=3)
    hide(o.tag, [(1, True)]); name_tag("Stalker", o.hb, 1.4)
    dizzy_stars(o, 1, 100, z=0.5)
    stand_up(r, 8, 16, 0.02)
    move(r, [(16, R_SEAT), (24, (0.35, 7.3))], period=10); face(r, 25, BP, turn=2)
    arm_fwd(r.armL, [(24, 0), (29, 1.6), (40, 1.6), (46, 0)]); arm_fwd(r.armR, [(24, 0), (29, 1.6), (40, 1.6), (46, 0)])
    locs(b.root, [(29, (*BP, 0.02)), (39, (2.2, 7.6, 0.02))])
    roty(b.root, [(30, 0.0), (35, 0.3), (42, -0.15), (48, 0.0)])
    exclaim(b, 34, "!", (1, 0.85, 0.2), z=3.1)
    ftext("odtraca", "ODTRĄCA!", (1.6, 7.2, 3.0), 0.22, (1.0, 0.5, 0.3), 30, 66)
    KN = (1.75, 5.05)
    move(r, [(52, (0.35, 7.3)), (68, KN)], period=12)
    face(r, 70, (2.9, 5.5), turn=3)
    kneel(r, 74)
    exclaim(r, 80, "?", (1, 0.85, 0.3), z=2.6)
    arm_fwd(r.armR, [(76, 0), (84, 1.0)])
    arm_fwd(o.armR, [(100, 0.0), (108, 2.6)])
    ftext("zyje", "ŻYJE!", (2.7, 5.4, 1.9), 0.34, (0.4, 1.0, 0.45), 110, rot=(math.pi / 2, 0, face_rz((2.7, 5.4), (4.7, 3.1))))
    sparkles("revive", (2.8, 5.5, 0.3), 108, n=14, col=C(140, 255, 140))
    cuts([(0, (-1.6, 2.4, 2.2), (1.2, 6.6, 1.2), (-1.3, 2.6, 2.1), (1.2, 6.6, 1.2)),
          (0.4, (4.8, 3.0, 1.9), (2.3, 5.5, 0.8), (4.6, 3.2, 1.8), (2.3, 5.5, 0.8))])

def shot7():   # she also asks if he knows what happened to Piotr
    r, b, o = _bar_trio()
    place(b, (2.2, 7.6), (2.6, 5.6)); idle(b, 1, N); cross_arms(b, 1)
    OS = (2.6, 5.6)
    place(o, OS, (1.75, 5.05)); sit(o, 0.02, 0.0); idle(o, 1, N)
    kz(o.head, 1, 0.3)
    place(r, (1.75, 5.05), OS); kneel(r, 1); idle(r, 1, N)
    swap_tag(o, "Stalker", 1)
    nod_talk(r, 6, 60, 7)
    kz(o.head, 1, 0.9); kz(o.head, 40, 0.9)
    CAMP = (4.6, 2.9, 1.6)
    th = holo_root("pq", (1.9, 6.1, 2.15), face_rz((1.9, 6.1), CAMP), 12, 0.42)
    mesh_obj("pq_bg", [((-1.2, 0.05, -0.2), (1.2, 0.06, 2.6))], mat_emit("pqbg", (0.1, 0.16, 0.22), 1.0, alpha=0.6), th)
    mesh_obj("pq_fr", [((-1.26, 0.0, -0.26), (1.26, 0.04, -0.2)), ((-1.26, 0.0, 2.6), (1.26, 0.04, 2.66)), ((-1.26, 0.0, -0.2), (-1.2, 0.04, 2.6)), ((1.2, 0.0, -0.2), (1.26, 0.04, 2.6))],
             mat_emit("pqfr", (0.5, 0.8, 1.0), 2.5), th)
    pq = piotr("PiotrQ", (0, 0, 0), tag=None); pq.root.parent = th; pq.root.location = (-0.25, 0, 0); ghost_all(pq, (0.7, 0.9, 1.0), 0.75)
    text3d("pq_q", "?", (0.7, -0.1, 1.5), 0.9, mat_emit("pqq", (1, 0.85, 0.3), 3), parent=th)
    ftext("cozp", "CO Z PIOTREM?", (1.9, 6.1, 3.5), 0.22, (0.6, 0.9, 1.0), 16, rot=(math.pi / 2, 0, face_rz((1.9, 6.1), CAMP)))
    kz(o.head, 46, 0.9); kz(o.head, 54, -0.3); sweat(o, 54)
    cuts([(0, CAMP, (2.1, 5.6, 1.4), (4.3, 3.2, 1.55), (2.1, 5.6, 1.4))])

def shot8():   # outraged at being called a stalker and asked about Piotr, he decides to take revenge (rooftop over the city)
    rooftop(0, 0, 27.0)
    pkin(40, 320); moon2((-150, 1100, 230), 40)
    for i, (x, y, w, d, h, sp) in enumerate(((-60, 280, 22, 22, 150, 40), (110, 300, 20, 26, 120, 0), (150, 250, 18, 18, 100, 20), (-120, 340, 24, 20, 130, 0))):
        glass_tower2(x, y, w, d, h, name=f"rt_gt{i}", spire=sp)
    city(-400, 400, 120, 600, seed=52, name="rt_city2", step=36, avoid=lambda x, y: abs(x - 40) < 60 and abs(y - 320) < 45)
    o = on_char(pos=(0.0, 8.5, 27.0)); place(o, (0.0, 8.5), (0.0, 60.0)); idle(o, 1, N)
    for f in (12, 30, 48):
        arm_fwd(o.armR, [(f, 0.0), (f + 5, 0.9), (f + 10, 0.0)])
    puff("steam", (0.0, 8.5, 29.4), 10, 6, 0.35, mat_emit("steamr", (1.0, 0.4, 0.3), 1.2, alpha=0.6), rise=1.4, life=30)
    red_eyes(o, 44)
    ftext("zemsta", "ZEMSTA", (12.0, 150.0, 92.0), 20.0, (1.0, 0.12, 0.1), 92)
    point((0.0, 6.0, 28.6), 120, (0.6, 0.7, 1.0), 1.0)
    snow_fx("snow8", (0, 6, 30), (40, 40, 20), n=8000, flake=0.06)
    raytrace(False)
    cuts([(0, (0.8, 12.6, 27.6), (0.0, 8.5, 29.0), (1.2, 12.2, 27.5), (0.0, 8.5, 29.0)),
          (0.55, (2.2, 2.0, 29.6), (16.0, 150.0, 55.0), (3.0, -2.0, 31.5), (20.0, 150.0, 58.0))])

ACAM = ((0.95, 5.65, 1.85), (-0.1, 3.9, 1.5))
HOLO_A = (-1.05, 3.5, 2.0)
def _attic_on(bottles=False):
    on_attic(0, 0, bottles=bottles)
    o = on_char(pos=(0.0, 3.9, 0.0)); place(o, (0.0, 3.9), (0.0, 6.0)); sit(o, 0.55, 0.0); idle(o, 1, N)
    return o

def _txt(name, txt, loc, size, col, f0, f1=None, cam_xy=None):
    cx = cam_xy or ACAM[0]
    return ftext(name, txt, loc, size, col, f0, f1, rot=(math.pi / 2, 0, face_rz(loc, cx)))

def _close_on(P, dist=2.5, frm=None):
    frm = frm or ACAM[0]
    dx, dy = frm[0] - P[0], frm[1] - P[1]; l = math.hypot(dx, dy)
    return (P[0] + dx / l * dist, P[1] + dy / l * dist, P[2] + 0.05)

def shot9():   # revenge: a fake Instagram account, pretending to be Piotr
    k1 = PF(1)
    o = _attic_on()
    for f in range(4, N, 8):
        arm_fwd(o.armL, [(f, 1.2), (f + 4, 1.35)]); arm_fwd(o.armR, [(f + 2, 1.35), (f + 6, 1.2)])
    ig_profile("ig_fake", HOLO_A, face_rz(HOLO_A, (-0.75, 5.8)), 6, user="piotr_", real="Piotr", bio=("sweet dreams",), face=FACE_PIOTR,
               stats=("1", "0", "1"), s=0.62, posts=[C(30, 30, 40)] + [C(16, 16, 20)] * 8)
    face_mask(o, FACE_PIOTR, k1 + 6)
    bn = beanie(o, C(214, 160, 36)); bn.scale = (1.12, 1.12, 1.0); bn.location.z = 0.18; pop(bn, k1 + 6, 4, 1.0)
    sparkles("maskfx", (0.0, 3.9, 1.4), k1 + 4, n=16, col=C(255, 220, 120))
    _txt("fake", "FAKE KONTO", (HOLO_A[0], HOLO_A[1], 3.15), 0.16, (1.0, 0.4, 0.35), 10)
    _txt("podsz", "PODSZYWA SIĘ POD PIOTRA", (0.1, 3.8, 2.55), 0.11, (0.6, 1.0, 0.5), k1 + 12)
    cuts([(0, (-0.85, 5.15, 2.0), HOLO_A, (-0.88, 5.0, 2.0), HOLO_A),
          (1, ACAM[0], ACAM[1], (0.85, 5.5, 1.8), ACAM[1])])

RCAM = ((1.6, 0.4, 1.6), (-0.6, 3.2, 1.45))
HOLO_R = (-1.1, 2.7, 1.75)
def shot10():  # Ruda knows Piotr is dead, but she decides to keep talking to the protagonist
    k1 = PF(1)
    ruda_flat(0, 0)
    r = ruda(pos=(0.3, 3.95, 0.0)); place(r, (0.3, 3.95), (0.3, -4.0)); sit(r, 0.5, 0.0); idle(r, 1, N)
    phone_in_hand(r); arm_fwd(r.armR, [(1, 1.2)]); kx(r.head, 1, 0.3)
    ig_chat("ig_c10", HOLO_R, face_rz(HOLO_R, RCAM[0]), k1 - 14, title="piotr_", face=FACE_PIOTR,
            msgs=[(k1 - 10, "L", "hej, dawno nie gadaliśmy"), (k1 + 50, "R", "hej :) co u ciebie?")], s=0.55)
    typing_dots("td10", bpy.data.objects["ig_c10"], 0.3, 0.45, k1 + 14, k1 + 50)
    _txt("wie", "ONA WIE", (-3.0, 2.0, 1.15), 0.16, (1.0, 0.6, 0.4), 14, None, (-1.7, 0.6))
    kx(r.head, k1 + 40, 0.3); kx(r.head, k1 + 46, 0.05)
    cuts([(0, (-1.7, 0.6, 1.75), (-3.3, 2.15, 1.65), (-1.9, 0.9, 1.75), (-3.3, 2.15, 1.7)),
          (1, RCAM[0], RCAM[1], (1.4, 0.8, 1.6), RCAM[1])])

def shot11():  # drunk, 'he' calls Ruda 'little red riding hood' in a message - the nail in the coffin of his cover
    k1, k2, k3 = PF(1), PF(2), PF(3)
    o = _attic_on(True)
    face_mask(o, FACE_PIOTR, 1)
    for f in range(1, N, 30):
        roty(o.root, [(f, -0.09), (f + 15, 0.09)])
    for f in range(4, k3, 10):
        arm_fwd(o.armL, [(f, 1.2), (f + 5, 1.4)]); arm_fwd(o.armR, [(f + 3, 1.4), (f + 8, 1.2)])
    hic = mat_flat("hic", C(240, 240, 255), emit=1.5)
    for i, f in enumerate((12, 46, 84, 112)):
        b = mesh_obj(f"hic{i}", [((-0.07, -0.07, -0.07), (0.07, 0.07, 0.07))], hic, None, (0.3, 3.6, 2.1))
        b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=f); b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=f + 2)
        b.keyframe_insert("location", frame=f + 2); b.location.z = 3.0; b.keyframe_insert("location", frame=f + 22); b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=f + 24)
    ig_chat("ig_c11", HOLO_A, face_rz(HOLO_A, ACAM[0]), 6, title="ruda.mokotow", face=FACE_RUDA,
            msgs=[(10, "R", "hej Ruda... hik"), (k2 + 40, "R", "dobranoc, czerwony kapturku")], s=0.62)
    _txt("kapt", "CZERWONY KAPTUREK", (HOLO_A[0], HOLO_A[1], 3.15), 0.13, (1.0, 0.25, 0.25), k2 + 46)
    _txt("pij", "PO PIJAKU", (0.15, 3.8, 2.5), 0.13, (0.6, 1.0, 0.5), 10, k3 - 4)
    coffin("cof", (-0.4, 1.2, 0.0), k3 + 34)
    ftext("gwozdz", "GWÓŹDŹ DO TRUMNY", (-0.4, 1.0, 2.5), 0.24, (1.0, 0.8, 0.3), k3 + 36)
    cuts([(0, ACAM[0], ACAM[1], (0.85, 5.5, 1.8), ACAM[1]),
          (3, (1.9, -1.2, 2.9), (-0.4, 1.6, 0.6), (1.7, -1.0, 2.8), (-0.4, 1.6, 0.7))])
    shake(k3 + 34, k3 + 40, 0.06)

def shot12():  # when he no longer knows what to write, he uses artificial intelligence
    o = _attic_on(True)
    face_mask(o, FACE_PIOTR, 1)
    kx(o.root, 1, 0.0); kx(o.root, 10, 0.18); cross_arms(o, 10)
    C12 = (-2.6, 0.6, 2.45)
    AI = (-1.75, 4.2, 0.0)
    ai_robot("ai", AI, 8, rz=face_rz(AI, C12), s=0.6)
    HC = (-1.2, 5.3, 2.05)
    r = ig_chat("ig_c12", HC, face_rz(HC, C12), 4, title="ruda.mokotow", face=FACE_RUDA,
                msgs=[(40, "R", "Myślę o Tobie..."), (62, "R", "Pamiętasz nasze lato?"), (82, "R", "Tęsknię.")], s=0.45)
    typing_dots("td12", r, 0.3, 0.55, 20, 40)
    _txt("sztuczna", "SZTUCZNA INTELIGENCJA", (HC[0], HC[1] - 0.05, 2.8), 0.1, (0.3, 0.9, 1.0), 16, None, C12)
    cuts([(0, C12, (-0.2, 4.6, 1.45), (-2.3, 1.05, 2.35), (-0.35, 4.6, 1.5))])

def shot13():  # meeting the statue of St. John Nepomucene he realises his plan is absurd and crazy (Plac Trzech Krzyży)
    lamps, nep = plac_trzech_krzyzy(0, 0)
    OP = (4.2, -7.7)
    o = on_char(pos=(-7.0, -8.3, 0.17)); place(o, (-7.0, -8.3), (6.0, -8.0))
    move(o, [(1, (-7.0, -8.3)), (66, OP)], period=16)
    face(o, 70, (6.0, -4.0), turn=5); idle(o, 74, N)
    kx(o.head, 72, 0.0); kx(o.head, 80, -0.45)
    kz(nep.head, 1, 0.0); kz(nep.head, 74, 0.0); kz(nep.head, 90, -0.5)
    emit_anim(nep.halo, [(1, 2.5), (74, 2.5), (86, 14.0)])
    exclaim(o, 92, "!", (1, 0.85, 0.2), z=3.2)
    C1 = (10.0, -14.5, 1.7)
    _txt("niedorz", "NIEDORZECZNY", (OP[0] - 0.3, OP[1], 3.75), 0.3, (1.0, 0.75, 0.25), 100, None, C1)
    _txt("szal", "I SZALONY", (OP[0] - 0.3, OP[1], 3.3), 0.3, (1.0, 0.3, 0.3), 116, None, C1)
    _txt("nepo", "ŚW. JAN NEPOMUCEN", (6.0, -5.1, 1.9), 0.2, (0.9, 0.9, 1.0), 40, None, C1)
    walkers(3, (-20, 20, -22, -12), 1, N, seed=13)
    snow_fx("snow13", (3, -6, 8), (34, 34, 18), n=6500, flake=0.06)
    cuts([(0, (14.5, -15.5, 1.2), (2.0, -4.0, 4.6), (13.5, -14.2, 1.3), (2.6, -4.0, 4.4)),
          (0.5, C1, (5.0, -5.9, 2.4), (9.6, -13.9, 1.7), (5.0, -5.9, 2.5))])

PTK_SIDE = ((-10.4, -5.0, 1.75), (-6.0, 0.2, 1.8))
def shot14():  # Ruda finally proposes a meeting - and isn't surprised at all that he isn't Piotr
    k1 = PF(1)
    ruda_flat(-3000, 0)
    r0 = ruda("RudaF", pos=(-3000 + 0.3, 3.95, 0.0)); place(r0, (-3000 + 0.3, 3.95), (-3000 + 0.3, -4.0)); sit(r0, 0.5, 0.0); idle(r0, 1, 70)
    phone_in_hand(r0); arm_fwd(r0.armR, [(1, 1.2)]); kx(r0.head, 1, 0.3)
    HC = (-3000 - 1.1, 2.7, 1.75)
    ig_chat("ig_c14", HC, face_rz(HC, (-3000 + 1.6, 0.4)), 1, title="piotr_", face=FACE_PIOTR,
            msgs=[(1, "L", "dobranoc, czerwony kapturku"), (12, "R", "Spotkajmy się."), (30, "R", "Pl. Trzech Krzyży, 22:00")], s=0.55)
    lamps, nep = plac_trzech_krzyzy(0, 0)
    RP, OPs = (-7.4, 1.2), (-5.4, -0.6)
    r = ruda(pos=(*RP, 0.17)); place(r, RP, (-4.0, -2.4)); idle(r, 1, N); cross_arms(r, 1)
    o = on_char(pos=(-1.0, -9.0, 0.17)); place(o, (-1.0, -9.0), RP)
    move(o, [(62, (-1.0, -9.0)), (112, OPs)], period=16)
    face(o, 114, RP, turn=4); idle(o, 118, N)
    kz(r.head, 1, 0.0); kz(r.head, 100, 0.0); kz(r.head, 110, 0.35)
    exclaim(o, 120, "?", (1, 0.85, 0.3), z=3.2); sweat(o, 132)
    _txt("zask", "ZASKOCZENIE: 0%", (RP[0], RP[1], 3.3), 0.2, (1.0, 0.6, 0.4), 126, None, PTK_SIDE[0])
    pg = piotr("PiotrG", pos=(-9.0, 3.6, 0.17)); place(pg, (-9.0, 3.6), (-5.4, -0.6)); ghost_all(pg, (0.7, 0.85, 1.0), 0.0)
    hide(pg.tag, [(1, True)])
    fade(pg, [(1, 0.0), (k1 - 6, 0.0), (k1 + 4, 0.35), (N, 0.2)])
    snow_fx("snow14", (-6, -3, 8), (30, 30, 18), n=8000, flake=0.06)
    cuts([(0, (-3000 + 1.6, 0.4, 1.6), (-3000 - 0.6, 3.0, 1.55), (-3000 + 1.4, 0.8, 1.6), (-3000 - 0.6, 3.0, 1.6)),
          (0.3, (-11.6, -6.6, 2.1), PTK_SIDE[1], PTK_SIDE[0], PTK_SIDE[1])])

def shot15():  # she confronts him with why she broke up with him ten years ago, and with the truth about Piotr
    k1, k2 = PF(1), PF(2)
    lamps, nep = plac_trzech_krzyzy(0, 0)
    RP, OPs = (-7.4, 1.2), (-5.4, -0.6)
    r = ruda(pos=(*RP, 0.17)); place(r, RP, OPs); idle(r, 1, N)
    o = on_char(pos=(*OPs, 0.17)); place(o, OPs, RP); idle(o, 1, N)
    point_at(r, 8, OPs, arm="R")
    arm_fwd(r.armR, [(k2 - 10, 1.55), (k2 - 4, 0.0)])
    point_at(r, k2, OPs, arm="R")
    nod_talk(r, 10, N - 10, 7)
    kx(o.head, 20, 0.0); kx(o.head, 30, 0.35)
    H = (-6.5, 0.5, 2.55); CP = PTK_SIDE[0]
    memory_holo("mem15", H, 12, f_out=k1 - 4, rz=face_rz(H, CP), s=0.42)
    _txt("lat10b", "10 LAT TEMU", (H[0], H[1], 4.05), 0.18, (1.0, 0.8, 0.5), 14, k1 - 4, CP)
    heart_split("hs15", (H[0], H[1], 3.2), k1 - 2, k1 + 14, s=0.45)
    _txt("zerw", "DLACZEGO ZERWAŁA", (H[0], H[1], 3.85), 0.18, (1.0, 0.4, 0.5), k1 + 2, k2 - 4, CP)
    truth_holo("truth", H, face_rz(H, CP), k2, s=0.42)
    _txt("prawda", "PRAWDA O PIOTRZE", (H[0], H[1], 4.05), 0.18, (1.0, 0.3, 0.25), k2 + 4, None, CP)
    snow_fx("snow15", (-6, -3, 8), (24, 24, 18), n=6000, flake=0.06)
    cuts([(0, CP, (-6.2, 0.3, 2.3), (-9.9, -4.4, 1.8), (-6.2, 0.3, 2.4))])

def shot16():  # they should stay dead to each other - the verse about Plac Trzech Krzyży comes true
    k1, k2 = PF(1), PF(2)
    lamps, nep = plac_trzech_krzyzy(0, 0)
    r = ruda(pos=(-2.2, -6.0, 0.17)); place(r, (-2.2, -6.0), (2.2, -6.0)); idle(r, 1, N)
    o = on_char(pos=(2.2, -6.0, 0.17)); place(o, (2.2, -6.0), (-2.2, -6.0)); idle(o, 1, N)
    nod_talk(r, 8, 90, 8)
    ftext("martwi", "MARTWI DLA SIEBIE", (0.0, -6.0, 3.7), 0.32, (0.75, 0.8, 0.95), 40, k1 + 10)
    crosses = [bpy.data.objects["col_w_x"], bpy.data.objects["col_e_x"], bpy.data.objects["alex_cross"]]
    for i, cx in enumerate(crosses):
        f = k1 + 4 + i * 16
        emit_anim(cx, [(1, 2.5), (f, 2.5), (f + 4, 30.0), (f + 14, 9.0)])
        L = point(tuple(cx.matrix_world.translation + Vector((0, 0, 1.0))), 0, (1.0, 0.8, 0.4), 0.5)
        energy_keys(L, [(f, 0), (f + 4, 8000 if i == 2 else 3000), (f + 14, 1500 if i == 2 else 600)])
        sparkles(f"crs{i}", tuple(cx.matrix_world.translation), f, n=10, col=C(255, 220, 120))
    ftext("ptk", "PLAC TRZECH KRZYŻY", (0.0, 8.0, 36.0), 2.6, (1.0, 0.85, 0.4), k1 + 40)
    walkers(3, (-20, 20, -22, -12), 1, N, seed=16)
    snow_fx("snow16", (4, -14, 18), (70, 70, 36), n=14000, flake=0.09)
    cam([(1, (0.0, -14.5, 1.7), (0.0, -6.0, 1.8)), (60, (0.0, -15.5, 2.4), (0.0, -6.0, 2.4)), (N, (14.0, -30.0, 40.0), (0.0, 16.0, 9.0))])

def shot17():  # he got his hoodie back - but at what cost? (the lamps go out over Plac Trzech Krzyży)
    k1 = PF(1)
    lamps, nep = plac_trzech_krzyzy(0, 0)
    o = on_char(pos=(0.8, -3.0, 0.17)); place(o, (0.8, -3.0), (-0.8, -2.0)); idle(o, 1, N)
    r = ruda(pos=(-0.8, -2.0, 0.17)); place(r, (-0.8, -2.0), (0.8, -3.0))
    r2 = ruda("Ruda2", pos=(-0.8, -2.0, 0.17), outfit="sweater"); place(r2, (-0.8, -2.0), (0.8, -3.0)); idle(r2, 1, N)
    hide(r.root, [(1, False), (5, True)]); hide(r2.root, [(1, True), (5, False)])
    hide(r.tag, [(1, False), (5, True)]); hide(r2.tag, [(1, True), (5, False)])
    sparkles("swap", (-0.8, -2.0, 0.2), 3, n=14, col=C(255, 120, 100))
    hp = red_hoodie_prop("hoodie_give", None, (-0.45, -2.3, 1.05))
    locs(hp, [(1, (-0.45, -2.3, 1.05)), (8, (-0.45, -2.3, 1.05)), (26, (0.45, -2.75, 1.05))])
    hide(hp, [(1, True), (5, False)])
    arm_fwd(r2.armL, [(5, 1.2), (26, 1.2), (34, 0.0)]); arm_fwd(r2.armR, [(5, 1.2), (26, 1.2), (34, 0.0)])
    arm_fwd(o.armL, [(14, 0.0), (24, 1.1)]); arm_fwd(o.armR, [(14, 0.0), (24, 1.1)])
    hp2 = red_hoodie_prop("hoodie_held", None, (0.45, -2.75, 1.05)); hide(hp2, [(1, True), (27, False)]); hide(hp, [(27, True)])
    move(r2, [(40, (-0.8, -2.0)), (70, (-2.0, 4.0)), (150, (-10.0, 30.0))], period=16)
    kx(o.head, 60, 0.0); kx(o.head, 70, 0.4)
    order = sorted(lamps, key=lambda lp: (lp.root.location - Vector((0, -3, 0))).length, reverse=True)
    for i, lp in enumerate(order):
        lamp_off(lp, k1 + 10 + int(i * 70 / max(1, len(order))))
    for nm in ("alex_fl-1", "alex_fl1", "col_w_spot", "col_e_spot", "Nepomucen_spot"):
        if nm in bpy.data.objects:
            L = bpy.data.objects[nm]; e = L.data.energy
            energy_keys(L, [(1, e), (k1 + 84, e), (k1 + 86, 0), (k1 + 89, e * 0.5), (k1 + 91, 0)])
    ftext("koszt", "?", (0.8, -3.0, 3.6), 1.2, (1.0, 0.25, 0.2), k1 + 60)
    snow_fx("snow17", (2, -10, 18), (60, 60, 36), n=12000, flake=0.08)
    cam([(1, (-2.0, -7.2, 1.75), (0.0, -2.5, 1.6)), (k1, (-1.9, -7.5, 1.85), (0.0, -2.5, 1.6)), (N, (-9.0, -34.0, 34.0), (0.0, 8.0, 5.0))])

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
