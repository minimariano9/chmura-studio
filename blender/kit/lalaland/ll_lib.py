"""La La Land kit, part 1: light tools (pedestal spotlights, light shafts, dimming), skies, materials, cast, props.
   Loaded by lalaland_shots.py (exec) - builds on the Hamlet/Latarnie chain."""
import os, bmesh
from mathutils import Vector, Matrix
_k = open(os.path.join(KIT, "hamlet", "hamlet_shots.py"), encoding="utf-8").read()
exec(_k[:_k.index("# ===================================================================== outfits + cast")])

cam_data.clip_end = 9000
TAG_COL.update({"Mia": (1.0, 0.84, 0.3), "Sebastian": (0.45, 0.78, 1.0), "Keith": (0.55, 1.0, 0.55), "Szef": (1.0, 0.42, 0.35),
                "Greg": (0.85, 0.85, 0.9), "Mąż": (0.8, 0.7, 1.0), "Córka": (1.0, 0.65, 0.85), "Reżyserka": (1.0, 0.6, 0.95),
                "Gwiazda": (1.0, 0.9, 0.5), "Fotograf": (0.8, 0.9, 1.0)})

# ===================================================================== light tools
def world_bg():
    return [n for n in scn.world.node_tree.nodes if n.type == "BACKGROUND"][0]

def world_keys(keys):
    s = world_bg().inputs["Strength"]
    for f, v in keys:
        s.default_value = v; s.keyframe_insert("default_value", frame=max(1, f))

def sky3(stops, strength=1.0):
    """gradient sky with any number of stops: [(height 0..1, rgb)], 0 = horizon"""
    w = bpy.data.worlds.new("sky3"); scn.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld"); tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = stops[0][0]; cr.elements[0].color = (*stops[0][1], 1)
    cr.elements[1].position = stops[-1][0]; cr.elements[1].color = (*stops[-1][1], 1)
    for p, c in stops[1:-1]:
        e = cr.elements.new(p); e.color = (*c, 1)
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"]); nt.links.new(bg.outputs[0], out.inputs["Surface"])
    return bg

def magic_hour(strength=1.0):
    """the purple-and-orange La La Land dusk"""
    sky3([(0.0, (1.0, 0.5, 0.26)), (0.035, (1.0, 0.42, 0.36)), (0.09, (0.78, 0.36, 0.52)), (0.18, (0.42, 0.28, 0.62)),
          (0.32, (0.16, 0.14, 0.46)), (0.5, (0.05, 0.06, 0.24))], strength)

def blue_hour(strength=1.0):
    sky3([(0.0, (0.3, 0.32, 0.62)), (0.08, (0.16, 0.2, 0.52)), (0.3, (0.05, 0.08, 0.32)), (0.5, (0.02, 0.03, 0.16))], strength)

def la_day(strength=1.0):
    sky3([(0.0, (0.92, 0.88, 0.8)), (0.06, (0.72, 0.8, 0.9)), (0.25, (0.38, 0.58, 0.88)), (0.5, (0.2, 0.42, 0.84))], strength)

def golden(strength=1.0):
    sky3([(0.0, (1.0, 0.86, 0.62)), (0.06, (0.86, 0.86, 0.84)), (0.22, (0.56, 0.68, 0.86)), (0.5, (0.3, 0.46, 0.78))], strength)

def dark_room(strength=0.25, col=(0.05, 0.05, 0.08)):
    sky3([(0.0, col), (0.5, col)], strength)

def spot(loc, target, energy, col=(1.0, 0.86, 0.64), size=28, blend=0.35, radius=0.08, shadow=True, name="spot"):
    L = bpy.data.lights.new(name, "SPOT"); L.energy = energy; L.color = col
    L.spot_size = math.radians(size); L.spot_blend = blend; L.shadow_soft_size = radius
    try:
        L.use_shadow = shadow
    except (AttributeError, TypeError):
        pass
    o = link(bpy.data.objects.new(name, L)); o.location = loc
    d = Vector(target) - Vector(loc)
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, -1)).rotation_difference(d)
    return o

def area(loc, target, energy, col=(1, 1, 1), size=4.0, name="area"):
    L = bpy.data.lights.new(name, "AREA"); L.energy = energy; L.color = col; L.size = size
    o = link(bpy.data.objects.new(name, L)); o.location = loc
    d = Vector(target) - Vector(loc)
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, -1)).rotation_difference(d)
    return o

def _cone_mesh(name, length, r0, r1, seg=28):
    bm = bmesh.new()
    try:
        bmesh.ops.create_cone(bm, cap_ends=False, cap_tris=False, segments=seg, radius1=r0, radius2=r1, depth=length,
                              matrix=Matrix.Translation((0, 0, length / 2)))
    except TypeError:
        bmesh.ops.create_cone(bm, cap_ends=False, cap_tris=False, segments=seg, diameter1=r0, diameter2=r1, depth=length,
                              matrix=Matrix.Translation((0, 0, length / 2)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return me

SHAFTS = []
def light_shaft(name, apex, target, r_end, col=(1.0, 0.86, 0.62), alpha=0.06, layers=3, r_start=0.12, f_on=None, f_off=None):
    """visible beam of light (stacked see-through cones: bright core, soft edge). Opens like an iris at f_on."""
    apex, target = Vector(apex), Vector(target); d = target - apex
    root = root_at(name, tuple(apex))
    root.rotation_mode = "QUATERNION"; root.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    for i in range(layers):
        k = 1.0 - i * 0.3
        me = _cone_mesh(f"{name}{i}", d.length, r_start * k, r_end * k)
        m = mat_emit(f"{name}m{i}", col, 1.0, alpha=alpha * (1 + i * 0.6))
        try:
            m.surface_render_method = "BLENDED"
        except (AttributeError, TypeError):
            pass
        ob = link(bpy.data.objects.new(f"{name}{i}", me)); ob.data.materials.append(m); ob.parent = root
        ob.visible_shadow = False
    if f_on:
        root.scale = (0.02, 0.02, 1); root.keyframe_insert("scale", frame=1); root.keyframe_insert("scale", frame=max(1, f_on))
        root.scale = (1, 1, 1); root.keyframe_insert("scale", frame=f_on + 12)
    if f_off:
        root.keyframe_insert("scale", frame=f_off); root.scale = (0.02, 0.02, 1); root.keyframe_insert("scale", frame=f_off + 10)
    SHAFTS.append(root)
    return root

def dim(lights, f0, k=0.05, dur=20, f_back=None):
    """fade a list of lights to k of their energy (and back at f_back)"""
    for L in lights:
        if L is None:
            continue
        e = L.data.energy
        keys = [(1, e), (f0, e), (f0 + dur, e * k)]
        if f_back:
            keys += [(f_back, e * k), (f_back + dur, e)]
        energy_keys(L, keys)

def dim_mats(mats, f0, k=0.05, dur=20, f_back=None):
    for m in mats:
        if m is None or not m.node_tree:
            continue
        for n in m.node_tree.nodes:
            s = n.inputs.get("Emission Strength") if n.type == "BSDF_PRINCIPLED" else (n.inputs.get("Strength") if n.type == "EMISSION" else None)
            if s is None or s.default_value <= 0:
                continue
            v = s.default_value
            keys = [(1, v), (f0, v), (f0 + dur, v * k)] + ([(f_back, v * k), (f_back + dur, v)] if f_back else [])
            for f, val in keys:
                s.default_value = val; s.keyframe_insert("default_value", frame=f)

def all_lights(exclude=()):
    return [o for o in bpy.data.objects if o.type == "LIGHT" and o not in exclude]

def pedestal(target, f0, energy=1400, col=(1.0, 0.85, 0.62), height=7.5, r=1.25, offset=(0.0, 0.0), world_to=0.04,
             dim_k=0.04, shaft=True, alpha=0.05, mats=(), keep=(), f_off=None, size=None, name="ped", face=True, face_z=1.75):
    """THE La La Land moment: a hard spotlight falls on someone and everything else sinks into darkness."""
    tx, ty, tz = target
    apex = (tx + offset[0], ty + offset[1], tz + height)
    others = all_lights(exclude=keep)
    dim(others, f0, dim_k, 24, f_off)
    if world_to is not None:
        s = world_bg().inputs["Strength"].default_value
        world_keys([(1, s), (f0, s), (f0 + 24, s * world_to)] + ([(f_off, s * world_to), (f_off + 24, s)] if f_off else []))
    dim_mats(mats, f0, dim_k, 24, f_off)
    ang = size or math.degrees(2 * math.atan(r * 1.15 / math.dist(apex, target)))
    S = spot(apex, target, 0, col, ang, 0.18, 0.05, name=name + "_L")
    energy_keys(S, [(1, 0), (f0, 0), (f0 + 10, energy)] + ([(f_off, energy), (f_off + 10, 0)] if f_off else []))
    sh = light_shaft(name + "_sh", apex, (tx, ty, tz - 0.05), r, col, alpha, f_on=f0, f_off=f_off) if shaft else None
    if face:
        PED_FACES.append((target, f0, f_off, col, face_z, name))
    pool = mesh_obj(name + "_pool", disc(0, 0, r * 0.95, 0.006, 0.012, step=0.12), mat_emit(name + "_pm", col, 0.6, alpha=0.28), None, (tx, ty, tz))
    pool.visible_shadow = False
    pool.scale = (0, 0, 1); pool.keyframe_insert("scale", frame=1); pool.keyframe_insert("scale", frame=max(1, f0))
    pool.scale = (1, 1, 1); pool.keyframe_insert("scale", frame=f0 + 12)
    if f_off:
        pool.keyframe_insert("scale", frame=f_off); pool.scale = (0, 0, 1); pool.keyframe_insert("scale", frame=f_off + 10)
    return S, sh

PED_FACES = []
def ped_face_lights():
    """called once the camera is animated: a soft key light from the camera side onto the face of whoever stands
       in a pedestal spotlight (top light alone leaves the face in its own shadow)"""
    for target, f0, f_off, col, fz, name in PED_FACES:
        tx, ty, tz = target
        head = Vector((tx, ty, tz + fz))
        fs = sorted({f0 + 12, (f0 + N) // 2, N - 2})
        tot = Vector((0, 0, 0)); n = 0
        for f in fs:
            scn.frame_set(max(1, min(N, f)))
            tot += CAM.matrix_world.translation.copy(); n += 1
        cpos = tot / n
        d = cpos - head; dist = d.length
        if dist < 0.5:
            continue
        flat = Vector((d.x, d.y, 0)).normalized() if Vector((d.x, d.y)).length > 0.1 else Vector((0, -1, 0))
        side = Vector((-flat.y, flat.x, 0)) * 0.6
        pos = head + flat * min(2.6, dist * 0.7) + side + Vector((0, 0, 0.55))
        e = 42 * (pos - head).length ** 2
        L = spot(tuple(pos), tuple(head), 0, tuple(0.5 + 0.5 * c for c in col), 34, 0.85, 0.15, False, name=name + "_face")
        energy_keys(L, [(1, 0), (max(1, f0), 0), (f0 + 12, e)] + ([(f_off, e), (f_off + 10, 0)] if f_off else []))
    scn.frame_set(1)

def dust_in_beam(name, center, size, n=400):
    """slow golden dust motes (haze in the beam)"""
    return snow_fx(name, center, size, n=n, flake=0.025, speed=0.08, drift=0.25)

# ===================================================================== materials
def C2(r, g, b):
    return C(r, g, b)
BLACKP = mat_r("blackp", C(14, 14, 16), 0.12, 0.02)
KEYS = mat_tex("pkeys", 21, 4, None, 0.0, lambda x, y: C(20, 20, 22) if (y < 2 and x % 3 != 2 and (x // 3) % 7 not in (2, 6)) else C(240, 238, 230))
CREAM = mat_flat("cream", C(236, 226, 200))
CONCRETE = mat_tex("concrete", 16, 16, None, 0.06, lambda x, y: C(150, 148, 144) if random.random() > 0.2 else C(128, 126, 122))
DIRT_D = mat_tex("dirtd", 16, 16, None, 0.15, lambda x, y: random.choice([C(84, 70, 58), C(72, 60, 50), C(96, 82, 66), C(66, 58, 50)]))
DRYG = mat_tex("dryg", 16, 16, None, 0.15, lambda x, y: random.choice([C(120, 112, 70), C(104, 96, 60), C(136, 124, 78), C(90, 86, 56)]))
STUMP = mat_tex("stump", 8, 8, None, 0.1, lambda x, y: C(70, 52, 40) if x % 3 else C(52, 38, 30))
PALM_T = mat_tex("palmt", 8, 8, None, 0.06, lambda x, y: C(140, 120, 94) if y % 2 else C(116, 98, 76))
PALM_L = mat_tex("palml", 8, 8, None, 0.12, lambda x, y: random.choice([C(60, 110, 50), C(74, 128, 56), C(48, 92, 42)]))
PINE_L = mat_tex("pinel", 8, 8, None, 0.12, lambda x, y: random.choice([C(36, 62, 38), C(44, 74, 44), C(30, 54, 34)]))
OAK_L = mat_tex("oakl", 8, 8, None, 0.12, lambda x, y: random.choice([C(56, 84, 46), C(70, 98, 52), C(46, 72, 40)]))
TRUNK = mat_flat("trunkll", C(70, 56, 46))
STUCCO_W = mat_tex("stuccow", 16, 16, None, 0.03, lambda x, y: C(240, 238, 230) if (y % 16) else C(214, 212, 204))
STUCCO_P = [mat_tex(f"stuccop{i}", 8, 8, c, 0.04) for i, c in enumerate([C(236, 214, 180), C(226, 186, 170), C(200, 216, 214), C(240, 226, 196), C(214, 200, 230)])]
ROOF_F = mat_flat("rooff", C(110, 106, 104))
ASPH = mat_r("asphll", None, 0.5, 0.05, lambda x, y: C(48, 48, 52) if random.random() > 0.12 else C(62, 62, 66))
LANE = mat_flat("lanel", C(236, 220, 140), emit=0.2)
WALK = mat_r("walkll", None, 0.7, 0.04, lambda x, y: C(186, 182, 174) if x % 8 and y % 8 else C(150, 146, 140))
LAWN = mat_tex("lawn", 16, 16, None, 0.1, lambda x, y: random.choice([C(76, 120, 56), C(86, 132, 62), C(66, 108, 50)]))
WOOD_W = mat_tex("woodw", 16, 16, None, 0.06, lambda x, y: C(96, 60, 36) if y % 4 == 0 else random.choice([C(136, 88, 52), C(126, 80, 48)]))
RED_LEATH = mat_tex("redleath", 8, 8, None, 0.05, lambda x, y: C(110, 20, 28) if (x + y) % 4 else C(80, 12, 20))
VELVET_R = mat_tex("velvetr", 8, 16, None, 0.05, lambda x, y: C(120, 18, 36) if x % 2 else C(90, 12, 28))
VELVET_B = mat_tex("velvetb", 8, 16, None, 0.05, lambda x, y: C(24, 40, 130) if x % 2 else C(16, 28, 100))
TUFT = mat_tex("tuft", 8, 8, None, 0.05, lambda x, y: C(16, 16, 20) if (x % 4 == 0 and y % 4 == 0) else C(34, 32, 38))
TABLECL = mat_flat("tablecl", C(240, 238, 232))
BRASS = mat_r("brass", C(222, 172, 70), 0.25, 0.03)
CHROME = mat_r("chrome", C(210, 214, 220), 0.15, 0.02)
WHITE_W = mat_flat("whitew", C(236, 234, 228))
NEON_PK = mat_emit("neonpk", (1.0, 0.3, 0.7), 10)
NEON_BL = mat_emit("neonbl", (0.25, 0.55, 1.0), 10)
NEON_TQ = mat_emit("neontq", (0.2, 1.0, 0.85), 9)
NEON_YL = mat_emit("neonyl", (1.0, 0.8, 0.25), 10)
NEON_RD = mat_emit("neonrd", (1.0, 0.18, 0.15), 10)
WARM_BULB = mat_emit("warmbulb", (1.0, 0.75, 0.45), 9)
CANDLE_F = mat_emit("candlef", (1.0, 0.65, 0.3), 12)
POOLW = mat_layers("poolw", 16, 16, lambda x, y: random.choice([C(40, 170, 200), C(50, 190, 214), C(70, 210, 226)]),
                   lambda x, y: random.choice([(0.05, 0.45, 0.6), (0.08, 0.55, 0.7), (0.2, 0.7, 0.8)]), emit=1.6, rough=0.1)
SCREEN_W = mat_emit("screenw", (0.95, 0.92, 0.85), 2.2)
STARF = mat_emit("starf", (0.85, 0.92, 1.0), 9)
STARF2 = mat_emit("starf2", (0.6, 0.75, 1.0), 6)
CLOUD_B = mat_emit("cloudb", (0.4, 0.55, 1.0), 0.9, alpha=0.32)
CLOUD_B2 = mat_emit("cloudb2", (0.55, 0.68, 1.0), 1.0, alpha=0.18)
OBS_W = mat_tex("obsw", 16, 16, None, 0.02, lambda x, y: C(232, 232, 228) if (x % 16 and y % 8) else C(206, 206, 202))
DOME = mat_tex("domem", 16, 16, None, 0.06, lambda x, y: C(54, 48, 44) if (x % 4) else C(40, 36, 34))
SLIT_W = mat_emit("slitw", (1.0, 0.78, 0.45), 4)
for _m in (CLOUD_B, CLOUD_B2):
    try:
        _m.surface_render_method = "BLENDED"
    except (AttributeError, TypeError):
        pass

GOLDT = (1.0, 0.82, 0.35); PINKT = (1.0, 0.5, 0.75); BLUET = (0.55, 0.85, 1.0); WHITET = (1, 1, 1); REDT = (1.0, 0.3, 0.28)

# ===================================================================== cast
SKIN_M = C(240, 204, 180)
HAIR_MIA = C(176, 78, 42)
HAIR_SEB = C(150, 112, 66)
OUTFITS.update({
    "mia_bar":   dict(main=C(240, 240, 236), sleeve=C(240, 240, 236), pants=C(44, 54, 84), boots=C(40, 34, 30)),
    "mia_yel":   dict(main=C(246, 200, 36), sleeve=SKIN_M, pants=SKIN_M, boots=C(26, 26, 28)),
    "mia_blue":  dict(main=C(36, 76, 206), sleeve=SKIN_M, pants=SKIN_M, boots=C(30, 50, 150)),
    "mia_green": dict(main=C(52, 132, 88), sleeve=SKIN_M, pants=SKIN_M, boots=C(40, 34, 30)),
    "mia_navy":  dict(main=C(30, 40, 84), sleeve=SKIN_M, pants=SKIN_M, boots=C(26, 26, 40)),
    "mia_black": dict(main=C(22, 22, 26), sleeve=SKIN_M, pants=SKIN_M, boots=C(20, 20, 22)),
    "mia_white": dict(main=C(244, 242, 236), sleeve=C(244, 242, 236), pants=C(112, 146, 196), boots=C(230, 226, 220)),
    "mia_red":   dict(main=C(196, 30, 46), sleeve=SKIN_M, pants=SKIN_M, boots=C(40, 30, 30)),
    "mia_coat":  dict(main=C(200, 160, 110), sleeve=C(200, 160, 110), pants=C(40, 40, 48), boots=C(40, 30, 24)),
    "seb_shirt": dict(main=C(236, 238, 240), sleeve=C(236, 238, 240), pants=C(48, 50, 58), boots=C(24, 24, 26)),
    "seb_vest":  dict(main=C(26, 26, 30), sleeve=C(236, 238, 240), pants=C(30, 30, 34), boots=C(20, 20, 20)),
    "seb_80s":   dict(main=C(196, 30, 44), sleeve=C(196, 30, 44), pants=C(40, 40, 46), boots=C(230, 230, 230)),
    "seb_brown": dict(main=C(122, 66, 42), sleeve=C(122, 66, 42), pants=C(40, 36, 36), boots=C(30, 22, 18)),
    "seb_grey":  dict(main=C(122, 122, 128), sleeve=C(122, 122, 128), pants=C(112, 112, 118), boots=C(24, 24, 26)),
    "seb_black": dict(main=C(24, 24, 30), sleeve=C(24, 24, 30), pants=C(22, 22, 28), boots=C(16, 16, 18)),
    "seb_leath": dict(main=C(30, 28, 30), sleeve=C(30, 28, 30), pants=C(36, 36, 44), boots=C(20, 20, 20)),
    "seb_blue":  dict(main=C(100, 140, 196), sleeve=C(100, 140, 196), pants=C(170, 160, 136), boots=C(110, 76, 48)),
    "keith":     dict(main=C(36, 44, 80), sleeve=C(36, 44, 80), pants=C(30, 34, 50), boots=C(20, 20, 20)),
    "boss":      dict(main=C(70, 70, 76), sleeve=C(70, 70, 76), pants=C(60, 60, 66), boots=C(20, 20, 20)),
    "greg":      dict(main=C(30, 40, 80), sleeve=C(30, 40, 80), pants=C(186, 170, 130), boots=C(90, 60, 40)),
    "david":     dict(main=C(88, 90, 96), sleeve=C(88, 90, 96), pants=C(70, 72, 78), boots=C(20, 20, 20)),
    "kid":       dict(main=C(240, 150, 190), sleeve=C(240, 150, 190), pants=C(240, 150, 190), boots=C(240, 240, 240)),
    "castd":     dict(main=C(28, 28, 32), sleeve=C(28, 28, 32), pants=C(28, 28, 32), boots=C(20, 20, 20)),
    "band":      dict(main=C(20, 20, 24), sleeve=C(20, 20, 24), pants=C(24, 24, 28), boots=C(16, 16, 16)),
    "guest1":    dict(main=C(240, 120, 60), sleeve=SKIN_M, pants=SKIN_M, boots=C(200, 60, 40)),
    "guest2":    dict(main=C(60, 190, 170), sleeve=C(60, 190, 170), pants=C(40, 40, 50), boots=C(230, 230, 230)),
    "guest3":    dict(main=C(230, 200, 60), sleeve=C(230, 200, 60), pants=C(60, 60, 140), boots=C(230, 230, 230)),
    "guest4":    dict(main=C(200, 60, 160), sleeve=SKIN_M, pants=SKIN_M, boots=C(30, 30, 30)),
    "guest5":    dict(main=C(140, 200, 240), sleeve=C(140, 200, 240), pants=C(230, 230, 230), boots=C(60, 40, 30)),
    "diner1":    dict(main=C(50, 50, 60), sleeve=C(50, 50, 60), pants=C(40, 40, 46), boots=C(20, 20, 20)),
    "diner2":    dict(main=C(150, 40, 60), sleeve=SKIN_M, pants=SKIN_M, boots=C(40, 30, 30)),
    "diner3":    dict(main=C(90, 70, 50), sleeve=C(90, 70, 50), pants=C(50, 44, 40), boots=C(30, 24, 20)),
    "worker":    dict(main=C(60, 90, 160), sleeve=C(60, 90, 160), pants=C(40, 50, 70), boots=C(60, 40, 30)),
    "star":      dict(main=C(236, 228, 214), sleeve=C(236, 228, 214), pants=C(236, 228, 214), boots=C(160, 120, 80)),
})
_LL_OUT = {k for k in OUTFITS if k.startswith(("mia_", "seb_", "guest", "diner")) or k in ("keith", "boss", "greg", "david", "kid", "castd", "band", "worker", "star")}
_bf_ll = body_front
def body_front(name, outfit):
    if outfit not in _LL_OUT:
        return _bf_ll(name, outfit)
    m = OUTFITS[outfit]["main"]; dk = tuple(v * 0.72 for v in m); g = [[m] * 8 for _ in range(12)]
    WH, TIE = C(238, 240, 242), C(26, 26, 32)
    if outfit == "seb_shirt":
        g[0] = [WH, WH, C(200, 202, 206), WH, WH, C(200, 202, 206), WH, WH]
        for y in range(0, 10):
            g[y][3] = g[y][4] = TIE if y > 0 else C(40, 40, 46)
        for y in (2, 5, 8):
            g[y][2] = C(214, 216, 220)
        g[11] = [C(30, 26, 24)] * 8
    elif outfit in ("seb_vest", "seb_grey", "seb_black", "seb_brown", "keith", "boss", "greg", "david", "seb_leath"):
        shirt = C(238, 240, 242) if outfit != "seb_leath" else C(60, 60, 70)
        for y in range(0, 6):
            for x in (3, 4):
                g[y][x] = shirt
            if y < 3:
                g[y][2] = g[y][5] = shirt if y < 1 else dk
        if outfit in ("seb_vest", "seb_grey", "boss", "keith", "david"):
            for y in range(1, 7):
                g[y][3] = g[y][4] = TIE if outfit != "keith" else C(140, 30, 40)
        if outfit == "seb_vest":
            for y in range(6, 11, 2):
                g[y][4] = C(200, 200, 200)
        if outfit in ("seb_black", "seb_brown"):
            g[0][3] = g[0][4] = SKIN
        g[7][1] = g[7][6] = dk
    elif outfit == "seb_80s":
        for y in range(12):
            g[y][3] = g[y][4] = C(40, 200, 200) if y % 3 else C(240, 240, 240)
        g[0] = [dk, dk, C(40, 200, 200), C(40, 200, 200), C(40, 200, 200), C(40, 200, 200), dk, dk]
        for y in range(12):
            g[y][2] = g[y][5] = dk
    elif outfit == "mia_bar":
        g[0] = [m, m, SKIN_M, SKIN_M, SKIN_M, SKIN_M, m, m]
        apron = C(52, 60, 86)
        for y in range(4, 12):
            for x in range(1, 7):
                g[y][x] = apron
        g[3][1] = g[3][6] = apron; g[5][5] = C(240, 200, 60)
    elif outfit.startswith("mia_") and outfit not in ("mia_white", "mia_coat"):
        g[0] = [SKIN_M, SKIN_M, m, SKIN_M, SKIN_M, m, SKIN_M, SKIN_M]
        g[1] = [SKIN_M if x in (2, 3, 4, 5) else m for x in range(8)]
        g[2][3] = g[2][4] = SKIN_M
        if outfit == "mia_yel":
            for (x, y) in ((1, 5), (5, 4), (3, 8), (6, 9), (2, 10), (4, 6)):
                g[y][x] = C(255, 226, 90)
            g[6] = [C(226, 180, 30)] * 8
        elif outfit == "mia_green":
            g[6] = [C(36, 100, 64)] * 8
        elif outfit == "mia_blue":
            for (x, y) in ((2, 4), (5, 6), (3, 9), (6, 10)):
                g[y][x] = C(90, 130, 240)
        elif outfit == "mia_black":
            g[0] = [SKIN_M, SKIN_M, SKIN_M, m, m, SKIN_M, SKIN_M, SKIN_M]
            g[1] = [SKIN_M, SKIN_M, m, m, m, m, SKIN_M, SKIN_M]
    elif outfit == "mia_white":
        g[0] = [m, m, SKIN_M, SKIN_M, SKIN_M, SKIN_M, m, m]
        g[9] = [C(150, 110, 70)] * 8
        for y in range(10, 12):
            g[y] = [C(112, 146, 196)] * 8
    elif outfit == "mia_coat":
        for y in range(12):
            g[y][3] = dk
        g[0] = [dk] * 8; g[5][2] = g[8][2] = C(60, 40, 30)
    elif outfit == "band":
        g[0][3] = g[0][4] = C(220, 220, 220)
    elif outfit.startswith("guest") or outfit.startswith("diner") or outfit in ("kid", "worker", "castd", "star"):
        if outfit in ("guest1", "guest4", "diner2", "kid"):
            g[0] = [SKIN_M, SKIN_M, m, SKIN_M, SKIN_M, m, SKIN_M, SKIN_M]
        if outfit == "worker":
            g[2][5] = g[3][5] = C(240, 240, 240)
        if outfit == "guest2":
            for y in range(12):
                for x in range(8):
                    if (x + y) % 5 == 0:
                        g[y][x] = C(250, 230, 80)
        if outfit == "guest3":
            for y in range(0, 12, 3):
                g[y] = [C(240, 80, 120)] * 8
    return image(name + "_bodyF", g)

def short_skirt(c, col, flare=0.4, z0=0.36):
    return mesh_obj(c.name + "_sskirt", [((-0.3 - flare * 0.2, -0.2 - flare * 0.12, z0), (0.3 + flare * 0.2, 0.2 + flare * 0.12, 0.84)),
                                         ((-0.27, -0.17, 0.84), (0.27, 0.17, 0.92))], mat_tex(c.name + "_ssk", 8, 8, col, 0.05), c.root)

def hair_long(c, col, length=0.75):
    hm = mat_flat(c.name + "_hl", col)
    mesh_obj(c.name + "_hairback", [((-0.27, 0.16, 0.5 - length), (0.27, 0.3, 0.52)), ((-0.29, -0.12, 0.05), (-0.25, 0.28, 0.5)),
                                    ((0.25, -0.12, 0.05), (0.29, 0.28, 0.5)), ((-0.28, -0.27, 0.4), (0.28, 0.28, 0.56))], hm, c.head)

def hair_slick(c, col):
    hm = mat_flat(c.name + "_hs", col)
    mesh_obj(c.name + "_hairtop", [((-0.265, -0.27, 0.42), (0.265, 0.27, 0.6)), ((-0.2, -0.29, 0.5), (0.22, -0.2, 0.64)),
                                   ((-0.265, 0.1, 0.1), (0.265, 0.27, 0.45))], hm, c.head)

def lips(c, col=C(190, 50, 60)):
    set_face_pixels(c, [(3, 5, col), (4, 5, col)])

MIA_DRESS = {"mia_yel": C(246, 200, 36), "mia_blue": C(36, 76, 206), "mia_green": C(52, 132, 88), "mia_navy": C(30, 40, 84),
             "mia_black": C(22, 22, 26), "mia_red": C(196, 30, 46)}
def mia(pos=(0, 0, 0), outfit="mia_yel", name="Mia", tag="Mia", long_skirt_=False):
    c = make_char(name, outfit, pos, 0, hair=HAIR_MIA, eye=C(80, 150, 170), skin=SKIN_M, long_hair=True, tag=tag, tag_z=2.75)
    hair_long(c, HAIR_MIA); lips(c)
    set_face_pixels(c, [(2, 4, C(240, 170, 160)), (5, 4, C(240, 170, 160))])     # a little blush
    if outfit in MIA_DRESS:
        if long_skirt_:
            long_skirt(c, MIA_DRESS[outfit])
        else:
            short_skirt(c, MIA_DRESS[outfit])
    return c

def seb(pos=(0, 0, 0), outfit="seb_shirt", name="Sebastian", tag="Sebastian"):
    c = make_char(name, outfit, pos, 0, hair=HAIR_SEB, eye=C(70, 110, 160), tag=tag, tag_z=2.8)
    hair_slick(c, HAIR_SEB)
    set_face_pixels(c, [(2, 6, tuple(v * 0.9 for v in SKIN)), (5, 6, tuple(v * 0.9 for v in SKIN))])
    return c

def keith(pos=(0, 0, 0), name="Keith", tag="Keith"):
    c = make_char(name, "keith", pos, 0, hair=C(22, 18, 16), eye=C(50, 36, 28), skin=C(120, 80, 56), beard=None, tag=tag, tag_z=2.7)
    set_face_pixels(c, [(x, 6, C(30, 24, 20)) for x in (1, 2, 5, 6)] + [(x, 7, C(30, 24, 20)) for x in range(1, 7)])
    return c

def boss(pos=(0, 0, 0), name="Szef", tag="Szef"):
    c = make_char(name, "boss", pos, 0, hair=C(170, 166, 160), eye=C(70, 70, 80), bald=True, glasses=True, tag=tag, tag_z=2.6)
    return c

def greg(pos=(0, 0, 0), name="Greg", tag="Greg"):
    return make_char(name, "greg", pos, 0, hair=C(214, 180, 110), eye=C(70, 110, 160), tag=tag, tag_z=2.6)

def husband(pos=(0, 0, 0), name="Maz", tag="Mąż"):
    return make_char(name, "david", pos, 0, hair=C(60, 44, 32), eye=C(70, 80, 70), beard=C(60, 44, 32), tag=tag, tag_z=2.6)

def daughter(pos=(0, 0, 0), name="Corka", tag="Córka"):
    c = make_char(name, "kid", pos, 0, hair=C(176, 96, 52), eye=C(80, 150, 170), skin=SKIN_M, long_hair=True, tag=tag, tag_z=2.7)
    hair_long(c, C(176, 96, 52), 0.5); short_skirt(c, C(240, 150, 190))
    c.root.scale = (0.62, 0.62, 0.62)
    return c

def director_w(pos=(0, 0, 0), name="Rezyserka", tag="Reżyserka"):
    c = make_char(name, "castd", pos, 0, hair=C(30, 26, 26), eye=C(70, 70, 80), glasses=True, long_hair=True, tag=tag, tag_z=2.6)
    return c

def extra(i, outfit=None, pos=(0, 0, 0), name=None):
    rnd = random.Random(i * 53 + 7)
    o = outfit or rnd.choice(["guest1", "guest2", "guest3", "guest4", "guest5"])
    fem = o in ("guest1", "guest4", "diner2", "mia_black", "kid") or rnd.random() < 0.3
    skin = rnd.choice([SKIN, SKIN_M, C(196, 150, 110), C(140, 96, 70), C(110, 76, 56)])
    hc = rnd.choice([C(30, 24, 20), C(120, 76, 40), C(220, 190, 120), C(70, 50, 36), C(170, 60, 40)])
    c = make_char(name or f"Gosc{i}", o, pos, 0, hair=hc,
                  eye=rnd.choice([C(60, 90, 140), C(70, 60, 40), C(60, 110, 80)]), skin=skin, long_hair=fem, tag=None,
                  beard=None if fem or rnd.random() < 0.7 else C(60, 46, 36))
    if fem:
        hair_long(c, hc, 0.55)
        if o in ("guest1", "guest4", "diner2"):
            short_skirt(c, OUTFITS[o]["main"])
    return c

# ===================================================================== motion helpers
def play_piano(c, f0, f1, speed=5, amp=0.12, base=1.25):
    """hands on the keys, little alternating strikes + a swaying head"""
    f, s = f0, 1
    while f <= f1:
        arm_fwd(c.armL, [(f, base + amp * (s > 0))]); arm_fwd(c.armR, [(f, base + amp * (s < 0))])
        ky(c.armL, f, -0.22 - 0.06 * s); ky(c.armR, f, 0.22 - 0.06 * s)
        f += speed; s = -s
    f = f0
    while f <= f1:
        kz(c.head, f, 0.1 * math.sin(f * 0.11)); kx(c.head, f, 0.12 + 0.05 * math.sin(f * 0.07))
        f += 6

def arms_out(c, f, a=1.35, dur=6):
    """arms spread to the sides (the dance silhouette of the poster)"""
    ky(c.armL, f, 0); ky(c.armR, f, 0)
    ky(c.armL, f + dur, a); ky(c.armR, f + dur, -a)

def arms_down(c, f, dur=6):
    ky(c.armL, f + dur, 0); ky(c.armR, f + dur, 0)

def tap_dance(c, f0, f1, speed=5, hop=0.08):
    """tap steps: legs kick alternately, tiny bounce"""
    f, s = f0, 1
    z = c.root.location.z
    while f <= f1:
        kx(c.legL, f, -0.5 * (s > 0)); kx(c.legR, f, -0.5 * (s < 0))
        klz(c.root, f, z + (hop if s > 0 else 0))
        f += speed; s = -s
    kx(c.legL, f1 + 4, 0); kx(c.legR, f1 + 4, 0); klz(c.root, f1 + 4, z)

def twirl(c, f0, f1, turns=1.0):
    a = c.root.rotation_euler.z
    kz(c.root, f0, a); kz(c.root, f1, a + turns * 2 * math.pi)
    c.facing = a + turns * 2 * math.pi

def talk(c, f0, f1, speed=7):
    nod_talk(c, f0, f1, speed)

def gesture(c, f0, f1, arm="R", speed=10, lo=0.5, hi=1.1):
    a = c.armR if arm == "R" else c.armL
    f, s = f0, 1
    while f <= f1:
        arm_fwd(a, [(f, hi if s > 0 else lo)]); f += speed; s = -s
    arm_fwd(a, [(f1 + 6, 0.0)])

def hold_hands(c1, c2, f):
    """c1 and c2 side by side: c1's right arm and c2's left arm reach towards each other"""
    arm_fwd(c1.armR, [(f, 0.0), (f + 6, 0.45)]); ky(c1.armR, f + 6, 0.5)
    arm_fwd(c2.armL, [(f, 0.0), (f + 6, 0.45)]); ky(c2.armL, f + 6, -0.5)

def lean_in(c, f0, f1, a=0.18):
    kx(c.body, f0, 0); kx(c.body, f1, a); kx(c.head, f0, 0); kx(c.head, f1, a * 0.6)

def stand(c, f, ground=0.0):
    kx(c.legL, f, 0); kx(c.legR, f, 0); klz(c.root, f, ground)

def run(c, keys, period=8):
    return move(c, keys, period=period, swing=0.85)

def look_at_cam(c, f, cam_xy, turn=4):
    face(c, f, cam_xy, turn=turn)

# ===================================================================== FX
def note_obj(name, loc, mat, parent=None, s=1.0):
    """pixel music note (the font has no glyph)"""
    b = [((-0.14, -0.03, -0.1), (0.06, 0.03, 0.04)), ((0.02, -0.03, -0.02), (0.07, 0.03, 0.42)), ((0.07, -0.03, 0.3), (0.2, 0.03, 0.42)),
         ((0.14, -0.03, 0.22), (0.2, 0.03, 0.32))]
    ob = mesh_obj(name, [((x0 * s, y0 * s, z0 * s), (x1 * s, y1 * s, z1 * s)) for (x0, y0, z0), (x1, y1, z1) in b], mat, parent, loc)
    return ob

NOTE_MATS = [mat_emit("notey", (1.0, 0.82, 0.35), 5), mat_emit("noteb", (0.45, 0.75, 1.0), 5), mat_emit("notep", (1.0, 0.5, 0.8), 5)]
def notes_rise(name, loc, f0, f1, every=7, spread=0.7, rise=2.2, life=40, mats=None, s=1.0, cam_xy=None):
    k = 0
    for f in range(f0, f1, every):
        m = (mats or NOTE_MATS)[k % len(mats or NOTE_MATS)]
        p0 = (loc[0] + random.uniform(-spread, spread), loc[1] + random.uniform(-spread * 0.3, spread * 0.3), loc[2])
        n = note_obj(f"{name}{k}", p0, m, None, s * random.uniform(0.8, 1.2))
        if cam_xy:
            n.rotation_euler.z = face_rz(p0, cam_xy)
        n.scale = (0, 0, 0); n.keyframe_insert("scale", frame=1); n.keyframe_insert("scale", frame=f)
        n.scale = (1, 1, 1); n.keyframe_insert("scale", frame=f + 4); n.keyframe_insert("location", frame=f)
        n.location = (p0[0] + random.uniform(-0.5, 0.5), p0[1], p0[2] + rise); n.keyframe_insert("location", frame=f + life)
        n.keyframe_insert("scale", frame=f + life - 6); n.scale = (0, 0, 0); n.keyframe_insert("scale", frame=f + life)
        k += 1

def star_field_dome(name, center, r, n=1600, zmin=0.0, seed=3):
    """stars on the inside of a dome / sky sphere"""
    rnd = random.Random(seed); b1, b2 = [], []
    cx, cy, cz = center
    for i in range(n):
        u = rnd.uniform(zmin, 1.0); a = rnd.uniform(0, 2 * math.pi); rr = math.sqrt(1 - u * u)
        p = (cx + r * rr * math.cos(a), cy + r * rr * math.sin(a), cz + r * u)
        s = rnd.choice([0.02, 0.025, 0.035, 0.05]) * r / 12
        (b1 if rnd.random() < 0.6 else b2).append(((p[0] - s, p[1] - s, p[2] - s), (p[0] + s, p[1] + s, p[2] + s)))
    o1 = mesh_obj(name + "_a", b1, STARF); o2 = mesh_obj(name + "_b", b2, STARF2)
    for o in (o1, o2):
        o.visible_shadow = False
    return o1, o2

def twinkle(obj, f0, f1, base=9.0, every=6):
    m = obj.data.materials[0].copy(); obj.data.materials[0] = m
    s = [n for n in m.node_tree.nodes if n.type == "EMISSION"][0].inputs["Strength"]
    for f in range(f0, f1 + every, every):
        s.default_value = base * random.uniform(0.6, 1.25); s.keyframe_insert("default_value", frame=f)

def cloud_bank(name, cx, cy, z, w, d, n=40, seed=5, mats=(CLOUD_B, CLOUD_B2)):
    """fluffy blue cloud floor (planetarium dance)"""
    rnd = random.Random(seed); b1, b2 = [], []
    for i in range(n):
        x, y = rnd.uniform(cx - w, cx + w), rnd.uniform(cy - d, cy + d); s = rnd.uniform(0.8, 2.2); h = rnd.uniform(0.3, 0.9)
        (b1 if i % 2 else b2).append(((x - s, y - s * 0.7, z - h), (x + s, y + s * 0.7, z + h * 0.4)))
    o = [mesh_obj(name + "_1", b1, mats[0]), mesh_obj(name + "_2", b2, mats[1])]
    for ob in o:
        ob.visible_shadow = False
    return o

def drift(ob, f0, f1, dx=0.0, dy=0.0, dz=0.0):
    p = tuple(ob.location)
    locs(ob, [(f0, p), (f1, (p[0] + dx, p[1] + dy, p[2] + dz))])

def hearts_float(name, loc, f0, n=6):
    hearts_rise(name, loc, f0, n)

def title_text(name, txt, loc, size, col, f0, cam_xy, f1=None, extrude=0.0, emit=2.2):
    t = text3d(name, txt, loc, size, mat_emit(name + "m", col, emit), rot=(math.pi / 2, 0, face_rz(loc, cam_xy)))
    if extrude:
        t.data.extrude = extrude
    t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=1); t.keyframe_insert("scale", frame=max(1, f0))
    t.scale = (1.08,) * 3; t.keyframe_insert("scale", frame=f0 + 5); t.scale = (1,) * 3; t.keyframe_insert("scale", frame=f0 + 9)
    if f1:
        t.keyframe_insert("scale", frame=f1); t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=f1 + 5)
    return t

def season_card(word, sub, f0, col, cam=(0, -6.0, 1.6), aim=(0, 0, 1.6), bgcol=(0.02, 0.02, 0.04)):
    """season title over whatever is behind (big pixel word)"""
    title_text("season", word, (aim[0], aim[1], aim[2] + 0.2), 1.1, col, f0, cam[:2], emit=3.0)
    if sub:
        title_text("seasons", sub, (aim[0], aim[1], aim[2] - 0.9), 0.36, (1, 1, 1), f0 + 6, cam[:2])

def falling(name, area, f0, f1, n=60, mats=None, size=0.12, fall=6.0, spin=True, seed=9):
    """falling petals / leaves (spring blossom, autumn leaves)"""
    rnd = random.Random(seed)
    mats = mats or [mat_flat("petal", C(250, 190, 210), emit=0.6)]
    for i in range(n):
        x, y, z = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), rnd.uniform(area[4], area[5])
        p = mesh_obj(f"{name}{i}", [((-size, -size * 0.15, -size * 0.6), (size, size * 0.15, size * 0.6))], mats[i % len(mats)], None, (x, y, z))
        fs = f0 + rnd.randint(-40, 0)
        p.keyframe_insert("location", frame=fs)
        p.location = (x + rnd.uniform(-1.5, 1.5), y + rnd.uniform(-0.5, 0.5), z - fall); p.keyframe_insert("location", frame=fs + 90)
        if spin:
            rotz(p, [(fs, 0), (fs + 90, rnd.uniform(4, 9))]); rotx(p, [(fs, 0), (fs + 90, rnd.uniform(2, 6))])
