"""'Potop streszczony w Minecrafcie' - reuses the 'Kmicic i kolubryna' library (Jasna Gora, the Swedish camp, the battery + kolubryna,
   the explosion, the barn, Swedes, Miller, the Kiemliczes) plus the Sarmatian nobles, horses, dworek, salon and hall of the older sets,
   and adds: snowy Lauda, the village of Wolmontowicze (huts, a tavern, roofs on fire), Olenka, Wolodyjowski, Janusz and Boguslaw
   Radziwill, king Jan Kazimierz, the Kiejdany hall, a roadside cross, the Carpathian pass, a battlefield, the Upita church and the wedding.
  & "E:\\blender.exe" --background --python potop_shots.py -- --shot 3 --frame 40
"""
import os
_k = open(os.path.join(KIT, "kmicic", "kmicic_shots.py"), encoding="utf-8").read()
exec(_k[:_k.rindex("# ===================================================================== shots")])

TAG_COL.update({"Oleńka": (1.0, 0.55, 0.8), "Wołodyjowski": (0.35, 0.9, 1.0), "Radziwiłł": (0.8, 0.45, 1.0), "Bogusław": (1.0, 0.45, 0.2),
                "Jan Kazimierz": (1.0, 0.95, 0.55), "Ksiądz": (0.92, 0.92, 0.92), "Butrym": (0.6, 1.0, 0.45), "Kompan": (0.9, 0.62, 0.42),
                "Billewicz": (0.85, 0.85, 1.0)})
SNOWG = mat_tex("snowg", 16, 16, C(236, 240, 248), 0.04)
SNOWW = mat_flat("snoww", C(244, 246, 250))
ROCKM = mat_tex("rockm", 16, 16, None, 0.1, lambda x, y: C(128, 124, 120) if random.random() > 0.3 else C(100, 96, 94))
PLRED = mat_tex("plbanner", 8, 8, None, 0.0, lambda x, y: C(245, 245, 245) if 2 <= x <= 5 and 2 <= y <= 5 else C(200, 24, 36))
HEARTM = mat_flat("heart5", C(230, 40, 70), emit=1.2)
PETALS = [mat_flat(f"pet{i}", c, emit=0.6) for i, c in enumerate([C(255, 160, 190), C(255, 255, 255), C(255, 220, 90), C(230, 80, 110)])]
ERMINE = mat_tex("ermine", 8, 8, None, 0.0, lambda x, y: C(30, 30, 30) if (x % 4 == 1 and y % 4 == 1) else C(246, 246, 240))
FACE_NX, FACE_PX = (math.pi / 2, 0, -math.pi / 2), (math.pi / 2, 0, math.pi / 2)

# ===================================================================== helpers
def ftext(name, txt, loc, size, col, f0=1, f1=None, rot=(math.pi / 2, 0, 0)):
    t = text3d(name, txt, loc, size, mat_emit(name + "m", col, 1.3), rot=rot)
    hw = len(txt) * size * 0.33 + size * 0.25
    mesh_obj(name + "_plate", [((-hw, -size * 0.62, -0.05), (hw, size * 0.62, -0.03))], mat_emit("plate5", (0.04, 0.04, 0.06), 0.2, alpha=0.72), t)
    hide(t, [(1, True), (max(1, f0), False)] + ([(f1, True)] if f1 else []))
    return t

def pop(ob, f, dur=3, s=1.0):
    ob.scale = (0, 0, 0); ob.keyframe_insert("scale", frame=1); ob.keyframe_insert("scale", frame=max(1, f))
    ob.scale = (s * 1.15,) * 3; ob.keyframe_insert("scale", frame=f + dur); ob.scale = (s,) * 3; ob.keyframe_insert("scale", frame=f + dur + 3)

def unpop(ob, f, dur=5):
    ob.keyframe_insert("scale", frame=f); ob.scale = (0, 0, 0); ob.keyframe_insert("scale", frame=f + dur)

def wide_sparkles(name, area, f0, n=40, col=C(255, 240, 200)):
    m = mat_flat(name + "m", col, emit=4)
    for i in range(n):
        p = mesh_obj(f"{name}{i}", [((-0.07, -0.07, -0.07), (0.07, 0.07, 0.07))], m, None,
                     (random.uniform(area[0], area[1]), random.uniform(area[2], area[3]), random.uniform(area[4], area[5])))
        fs = f0 + random.randint(0, 24)
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs)
        p.scale = (1, 1, 1); p.keyframe_insert("scale", frame=fs + 4); p.keyframe_insert("location", frame=fs)
        p.location.z += 1.2; p.keyframe_insert("location", frame=fs + 30); p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=fs + 30)

def heart_split(name, loc, f_in, f_break, s=0.45):
    """a big heart that pops in and then cracks into two halves that fall apart"""
    halves = []
    for side in (-1, 1):
        b = [((0, -0.06, -0.5), (0.5, 0.06, 0.1)), ((0.05, -0.06, 0.1), (0.5, 0.06, 0.45))] if side > 0 else \
            [((-0.5, -0.06, -0.5), (0, 0.06, 0.1)), ((-0.5, -0.06, 0.1), (-0.05, 0.06, 0.45))]
        h = mesh_obj(f"{name}{side}", b, HEARTM, None, loc)
        pop(h, f_in, 4, s)
        h.keyframe_insert("location", frame=f_break); h.keyframe_insert("rotation_euler", frame=f_break)
        h.location = (loc[0] + side * 0.5, loc[1], loc[2] - 1.0); h.keyframe_insert("location", frame=f_break + 16)
        h.rotation_euler.y = side * 0.9; h.keyframe_insert("rotation_euler", frame=f_break + 16)
        hide(h, [(1, False), (f_break + 18, True)])
        halves.append(h)
    return halves

def hearts_rise(name, loc, f0, n=6):
    for i in range(n):
        h = heart_obj(f"{name}{i}", None, (loc[0] + random.uniform(-0.8, 0.8), loc[1], loc[2]))
        fs = f0 + i * 5
        h.scale = (0, 0, 0); h.keyframe_insert("scale", frame=1); h.keyframe_insert("scale", frame=fs)
        h.scale = (0.6, 0.6, 0.6); h.keyframe_insert("scale", frame=fs + 4); h.keyframe_insert("location", frame=fs)
        h.location.z += 1.6; h.keyframe_insert("location", frame=fs + 34); h.scale = (0, 0, 0); h.keyframe_insert("scale", frame=fs + 36)

def roof_fire(name, x, y, z, f0, n=7, w=2.2):
    fl = []
    for i in range(n):
        p = mesh_obj(f"{name}{i}", [((-0.3, -0.3, 0), (0.3, 0.3, 0.9))], random.choice([FIRE_O, FIRE_Y, FIRE_R]), None,
                     (x + random.uniform(-w, w), y + random.uniform(-1.2, 1.2), z))
        fs = f0 + i * 2
        p.scale = (0, 0, 0); p.keyframe_insert("scale", frame=1); p.keyframe_insert("scale", frame=fs)
        for f in range(fs + 3, N + 30, 4):
            s = random.uniform(0.8, 1.6); p.scale = (s, s, s * random.uniform(0.8, 1.8)); p.keyframe_insert("scale", frame=f)
        fl.append(p)
    L = point((x, y - 2.0, z + 1.0), 0, (1, 0.5, 0.2), 1.0)
    L.data.keyframe_insert("energy", frame=f0); flicker(L, f0 + 4, N + 20, 900)
    puff(name + "sm", (x, y, z + 1.2), f0 + 6, 6, 1.4, SMOKE, rise=6, life=90)
    return fl

def hut(x, y, face="-y", name="hut", w=5.0, d=4.0, snow=True):
    root = link(bpy.data.objects.new(name, None)); root.location = (x, y, 0)
    root.rotation_euler.z = {"-y": 0.0, "+x": math.pi / 2, "-x": -math.pi / 2, "+y": math.pi}[face]
    mesh_obj(name + "_w", [{"lo": (-w / 2, -d / 2, 0), "hi": (w / 2, d / 2, 2.6), "tile": 1}], LOG, root)
    roof = [{"lo": (-w / 2 - 0.5 + i * 0.1, -d / 2 - 0.5 + i * 0.42, 2.6 + i * 0.42), "hi": (w / 2 + 0.5 - i * 0.1, d / 2 + 0.5 - i * 0.42, 3.02 + i * 0.42), "tile": 1} for i in range(6)]
    mesh_obj(name + "_r", roof, THATCH, root)
    if snow:
        mesh_obj(name + "_snow", [((-w / 2 - 0.5 + i * 0.1, -d / 2 - 0.52 + i * 0.42, 3.02 + i * 0.42), (w / 2 + 0.5 - i * 0.1, -d / 2 - 0.1 + i * 0.42, 3.1 + i * 0.42)) for i in range(6)], SNOWW, root)
    mesh_obj(name + "_d", [((-0.5, -d / 2 - 0.05, 0), (0.5, -d / 2 + 0.01, 1.9), 0), ((1.0, -d / 2 - 0.05, 1.0), (1.9, -d / 2 + 0.01, 1.8), 1)],
             [mat_flat("hutdoor", C(70, 46, 28)), GLASS_DARK], root)
    return root

def bare_tree(x, y, h=5, name="bare"):
    b = [((x - 0.25, y - 0.25, 0), (x + 0.25, y + 0.25, h))]
    for k, (dx, dy, z) in enumerate(((1, 0, 0.55), (-1, 0.3, 0.7), (0.2, 1, 0.8), (-0.3, -1, 0.62))):
        zz = h * z
        b.append(((x + min(0, dx * 1.4) - 0.1, y + min(0, dy * 1.4) - 0.1, zz), (x + max(0, dx * 1.4) + 0.1, y + max(0, dy * 1.4) + 0.1, zz + 0.2)))
        b.append(((x + dx * 1.4 - 0.1, y + dy * 1.4 - 0.1, zz), (x + dx * 1.4 + 0.1, y + dy * 1.4 + 0.1, zz + 1.0)))
    mesh_obj(name, b, BARK)

def snowfall(name, cx, cy, n=240, area=14.0):
    boxes = []
    for _ in range(n):
        x, y, z = random.uniform(-area, area), random.uniform(-area / 2, area), random.uniform(0, 12)
        boxes.append(((x - 0.04, y - 0.04, z), (x + 0.04, y + 0.04, z + 0.08)))
    root = link(bpy.data.objects.new(name, None))
    mesh_obj(name + "_m", boxes, mat_flat("flake5", C(255, 255, 255), emit=0.6), root)
    locs(root, [(1, (cx, cy, 2.0)), (N, (cx + 0.8, cy, -2.5))])

def rider(c, hname, keys, period=10):
    h = horse(hname, (0, 0, 0)); ride(c, h)
    move_horse(h, keys, period=period); gallop(h, keys[0][0], keys[-1][0], period)
    return h

def jump_joy(c, f0, f1):
    arm_fwd(c.armL, [(f0, 0), (f0 + 6, 2.8)]); arm_fwd(c.armR, [(f0, 0), (f0 + 6, 2.8)])
    f = f0 + 6
    while f < f1:
        klz(c.root, f, 0.0); klz(c.root, f + 5, 0.25); f += 10
    klz(c.root, f, 0.0)

def teleport(c, f, pos):
    c.root.keyframe_insert("location", frame=f - 1); c.root.location = pos; c.root.keyframe_insert("location", frame=f)

def km(name, tag="Kmicic", pos=(0, 0, 0)):
    return noble(name, "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag=tag, pos=pos)

def sabre_up(c, f, arm="R"):
    a = c.armR if arm == "R" else c.armL
    arm_fwd(a, [(f, 0.3), (f + 5, 2.9)])

def lean_fall(c, f0, f1):
    r = c.root
    kx(r, f0, 0); klz(r, f0, 0)
    kx(r, f1, -math.pi / 2); klz(r, f1, 0.27)

def swap_tag(c, new, f, col_spark=C(255, 220, 120)):
    b = name_tag(new, c.root, c.tag.location.z)
    hide(c.tag, [(1, False), (f, True)]); hide(b, [(1, True), (f, False)])
    sparkles(c.name + "_swfx", (c.root.location.x, c.root.location.y, 2.6), f - 2, n=16, col=col_spark)
    return b

# ===================================================================== cast
def olenka(name="Olenka", pos=(0, 0, 0)):
    c = make_char(name, "gown", pos, 0, hair=C(236, 206, 140), eye=C(70, 120, 200), long_hair=True, tag="Oleńka", tag_z=2.85)
    long_skirt(c, C(150, 190, 232))
    mesh_obj(name + "_ribbon", [((-0.27, 0.2, 0.3), (0.27, 0.27, 0.4))], mat_flat("ribbon", C(60, 110, 200)), c.head)
    return c
def wolodyjowski(name="Wolodyjowski", pos=(0, 0, 0)):
    c = noble(name, "kontusz_blue", C(40, 70, 150), C(200, 170, 110), tag="Wołodyjowski", pos=pos)
    c.root.scale = (0.86, 0.86, 0.86)
    return c
def janusz(name="Janusz", pos=(0, 0, 0)):
    c = noble(name, "kontusz_purple", C(110, 40, 110), C(40, 30, 24), tag="Radziwiłł", pos=pos, sabre=False)
    mesh_obj(name + "_ermine", [((-0.32, 0.14, -0.7), (0.32, 0.22, 0.8)), ((-0.34, -0.18, 0.68), (0.34, 0.22, 0.82))], ERMINE, c.body)
    mesh_obj(name + "_mace", [((-0.03, -0.03, -1.0), (0.03, 0.03, -0.5), 0), ((-0.09, -0.09, -1.15), (0.09, 0.09, -0.98), 1)], [GOLD, GOLD], c.armR, (0, -0.05, 0))
    return c
def boguslaw(name="Boguslaw", pos=(0, 0, 0)):
    c = make_char(name, "suit", pos, 0, hair=C(70, 44, 28), eye=C(60, 60, 70), tag="Bogusław", grin=True)
    frock(c, C(150, 30, 60)); wig(c, C(80, 52, 32)); mustache(c, C(70, 44, 28))
    return c
def krol(name="Krol", pos=(0, 0, 0)):
    c = noble(name, "kontusz_red", C(150, 20, 40), C(80, 60, 40), tag="Jan Kazimierz", pos=pos, hat=False, sabre=True)
    crown(c); mesh_obj(name + "_ermine", [((-0.32, 0.14, -0.7), (0.32, 0.22, 0.8)), ((-0.34, -0.18, 0.68), (0.34, 0.22, 0.82))], ERMINE, c.body)
    return c
def ksiadz(name="Ksiadz", pos=(0, 0, 0)):
    c = make_char(name, "habit", pos, 0, hair=C(190, 190, 190), eye=C(80, 80, 80), bald=True, tag="Ksiądz")
    long_skirt(c, C(24, 24, 28))
    mesh_obj(name + "_stole", [((-0.12, -0.15, -0.2), (0.12, -0.13, 0.75))], GOLD, c.body)
    return c
def butrym(i, pos=(0, 0, 0), tag=None):
    o, col = [("kontusz_brown", C(120, 80, 50)), ("kontusz_green", C(40, 110, 70)), ("kontusz_blue", C(40, 70, 150))][i % 3]
    return noble(f"Butrym{i}", o, col, random.choice([C(90, 60, 36), C(40, 30, 24), C(170, 170, 170), C(200, 160, 90)]), tag=tag, pos=pos)
def kompan(i, pos=(0, 0, 0), tag=None):
    o, col = [("kontusz_red", C(120, 20, 30)), ("kontusz_brown", C(90, 50, 30)), ("kontusz_green", C(30, 80, 50))][i % 3]
    return noble(f"Kompan{i}", o, col, random.choice([C(60, 40, 26), C(30, 24, 20), C(120, 80, 40)]), tag=tag, pos=pos, grin=True)

# ===================================================================== sets
def lauda(ox=0, oy=8, mode="dawn", snow=True):
    """the Billewicz manor (Wodokty) in the snowy Lauda countryside; huts of the zascianek to the east"""
    dworek(ox, oy, mode)
    if snow:
        ground("snowc", SNOWG, 120, ox, oy - 8, 0.0)
        mesh_obj("dw_roofsnow", [((ox - 7.6 + i * 0.25, oy - 0.62 + i * 0.55, 4.15 + i * 0.55), (ox + 7.6 - i * 0.25, oy - 0.2 + i * 0.55, 4.22 + i * 0.55)) for i in range(7)], SNOWW)
    mesh_obj("lroad", [{"lo": (ox - 1.6, -80, 0.0), "hi": (ox + 1.6, oy - 2.4, 0.015), "tile": 1}], mat_tex("sroad", 16, 16, None, 0.1, lambda x, y: C(200, 196, 190) if random.random() > 0.3 else C(150, 130, 110)))
    for i in range(5):
        hut(ox + 26 + i * 8, oy + 14 + (i % 2) * 3, "-y", name=f"lhut{i}", snow=snow)
    fence = [((ox + x - 0.08, -3.0 - 0.08, 0), (ox + x + 0.08, -3.0 + 0.08, 1.0)) for x in range(-12, 13, 2) if abs(x) > 2]
    fence += [((ox - 12, -3.05, 0.6), (ox - 2, -2.95, 0.7)), ((ox + 2, -3.05, 0.6), (ox + 12, -2.95, 0.7))]
    mesh_obj("lfence", fence, WOOD)

def village(ox=0, mode="dusk", snow=True, tavern=True):
    light_preset(mode)
    ground("vg", SNOWG if snow else GRASS, 120, ox, 10, -0.01)
    mesh_obj("vroad", [{"lo": (ox - 40, -1.6, -0.005), "hi": (ox + 40, 1.6, 0.012), "tile": 1}], mat_tex("vroadm", 16, 16, None, 0.1, lambda x, y: C(170, 150, 130) if random.random() > 0.3 else C(130, 110, 90)))
    hs = []
    for i, x in enumerate((-14, -7, 0, 7, 14)):
        hs.append(hut(ox + x, 6.0, "-y", name=f"vhut{i}", snow=snow))
    if tavern:
        hut(ox + 11.0, -6.5, "+y", name="karczma", w=8.0, d=5.0, snow=snow)
        mesh_obj("ksign", [((ox + 11.0 - 1.1, -3.92, 2.3), (ox + 11.0 + 1.1, -3.86, 2.9))], WOOD)
        text3d("ksignt", "KARCZMA", (ox + 11.0, -3.84, 2.58), 0.22, mat_flat("ksink", C(250, 230, 180), emit=0.4), rot=(math.pi / 2, 0, math.pi))
    for i in range(6):
        bare_tree(ox - 30 + i * 12, 16 + (i % 2) * 5, 5, name=f"vtree{i}")
    return hs

def kiejdany_hall(ox=0, oy=0):
    light_preset("dusk")
    room(ox, oy, 12, 10, 5.0, mat_tex("redwall", 16, 16, None, 0.06, lambda x, y: C(140, 30, 40) if (x // 4 + y // 4) % 2 else C(120, 24, 34)), PARQUET, back_window=False, lights=True)
    chandelier(ox, oy + 1.0, 4.2)
    mesh_obj("kframe", [((ox - 3.9, oy + 4.9, 2.0), (ox - 2.5, oy + 5.0, 3.8), 0), ((ox - 3.75, oy + 4.88, 2.15), (ox - 2.65, oy + 4.9, 3.65), 1)], [GOLD, mat_flat("kpaint", C(120, 80, 60), 0.2)])
    mesh_obj("throne", [((ox - 0.6, oy + 2.8, 0), (ox + 0.6, oy + 3.6, 0.55)), ((ox - 0.6, oy + 3.45, 0.55), (ox + 0.6, oy + 3.7, 2.4)), ((ox - 0.7, oy + 3.45, 2.2), (ox + 0.7, oy + 3.75, 2.5))], [GOLD])
    mesh_obj("thronecloth", [((ox - 0.5, oy + 2.85, 0.55), (ox + 0.5, oy + 3.4, 0.6)), ((ox - 0.5, oy + 3.4, 0.6), (ox + 0.5, oy + 3.44, 2.2))], mat_flat("velvet", C(110, 20, 60)))
    mesh_obj("carpet", [((ox - 1.2, oy - 4.6, 0.0), (ox + 1.2, oy + 3.0, 0.03))], mat_flat("carpetr", C(150, 20, 40)))
    mesh_obj("rtable", [((ox + 1.6, oy + 0.2, 0.85), (ox + 3.6, oy + 1.4, 0.95)), ((ox + 1.7, oy + 0.3, 0), (ox + 1.9, oy + 1.3, 0.85)), ((ox + 3.3, oy + 0.3, 0), (ox + 3.5, oy + 1.3, 0.85))], WOOD)
    for i, (x, mat) in enumerate(((-4.6, SWFLAG), (4.6, SWFLAG))):
        mesh_obj(f"hbanner{i}", [((ox + x - 0.7, oy + 4.92, 1.6), (ox + x + 0.7, oy + 4.96, 4.2))], mat_flat("radz", C(170, 30, 40)) if i == 0 else mat)

def church_upita(ox=0, oy=0):
    light_preset("interior")
    mesh_obj("ch_floor", [{"lo": (ox - 6, oy - 9, -0.3), "hi": (ox + 6, oy + 9, 0), "tile": 1}], PLANK)
    w = [{"lo": (ox - 6.3, oy - 9, 0), "hi": (ox - 6, oy + 9, 7), "tile": 1}, {"lo": (ox + 6, oy - 9, 0), "hi": (ox + 6.3, oy + 9, 7), "tile": 1},
         {"lo": (ox - 6.3, oy + 9, 0), "hi": (ox + 6.3, oy + 9.3, 7), "tile": 1}, {"lo": (ox - 6.3, oy - 9.3, 0), "hi": (ox - 1.4, oy - 9, 7), "tile": 1},
         {"lo": (ox + 1.4, oy - 9.3, 0), "hi": (ox + 6.3, oy - 9, 7), "tile": 1}, {"lo": (ox - 1.4, oy - 9.3, 3.2), "hi": (ox + 1.4, oy - 9, 7), "tile": 1}]
    mesh_obj("ch_walls", w, LOG)
    mesh_obj("ch_ceiling", [{"lo": (ox - 6.3, oy - 9.3, 7), "hi": (ox + 6.3, oy + 9.3, 7.3), "tile": 1}], PLANK)
    mesh_obj("ch_beams", [((ox - 6, oy + y - 0.15, 6.4), (ox + 6, oy + y + 0.15, 6.8)) for y in (-6, -2, 2, 6)], WOOD)
    # altar with gold retable and candles
    mesh_obj("ch_step", [{"lo": (ox - 4, oy + 5, 0), "hi": (ox + 4, oy + 9, 0.4), "tile": 1}], PLANK)
    mesh_obj("ch_altar", [((ox - 1.6, oy + 7.4, 0.4), (ox + 1.6, oy + 8.4, 1.5), 0), ((ox - 1.7, oy + 7.3, 1.5), (ox + 1.7, oy + 8.5, 1.6), 1),
                          ((ox - 2.2, oy + 8.6, 0.4), (ox + 2.2, oy + 8.95, 5.6), 2), ((ox - 1.2, oy + 8.55, 2.0), (ox + 1.2, oy + 8.6, 4.6), 3),
                          ((ox - 0.08, oy + 8.5, 3.0), (ox + 0.08, oy + 8.55, 4.4), 2), ((ox - 0.5, oy + 8.5, 3.9), (ox + 0.5, oy + 8.55, 4.05), 2)],
             [CLOTH, WHITE, GOLD, mat_flat("painting", C(70, 90, 140), emit=0.3)])
    cand = [((ox + x - 0.06, oy + 7.7, 1.6), (ox + x + 0.06, oy + 7.82, 2.1)) for x in (-1.3, -0.7, 0.7, 1.3)]
    mesh_obj("ch_cand", cand, CANDLE)
    for x in (-1.0, 1.0):
        point((ox + x, oy + 7.2, 2.4), 90, (1, 0.7, 0.4), 0.3)
    # pews
    for side in (-1, 1):
        for i in range(5):
            y = oy - 6 + i * 2.2
            mesh_obj(f"pew{side}_{i}", [((ox + side * 1.2, y, 0.45), (ox + side * 5.2, y + 0.6, 0.55)), ((ox + side * 1.2, y + 0.55, 0.55), (ox + side * 5.2, y + 0.65, 1.1))], WOOD)
    # windows
    for y in (-5, 0, 5):
        mesh_obj("ch_win", [((ox - 6.02, oy + y - 0.6, 2.4), (ox - 5.98, oy + y + 0.6, 4.6)), ((ox + 5.98, oy + y - 0.6, 2.4), (ox + 6.02, oy + y + 0.6, 4.6))],
                 mat_flat("chwin", C(220, 230, 255), emit=1.5))
    point((ox, oy, 6.0), 900, (1, 0.9, 0.8), 3.0); point((ox, oy - 7, 3.0), 300, (1, 0.9, 0.8), 2.0)
    point((ox, oy + 6, 4.0), 300, (1, 0.85, 0.6), 2.0)

def church_outside(ox=0, oy=0, mode="dawn"):
    light_preset(mode)
    ground("chg", GRASS, 140, ox, oy, -0.01)
    mesh_obj("cho_body", [{"lo": (ox - 6, oy, 0), "hi": (ox + 6, oy + 16, 6), "tile": 1}], LOG)
    mesh_obj("cho_roof", [{"lo": (ox - 6.6 + i * 0.75, oy - 0.4, 6 + i * 0.7), "hi": (ox + 6.6 - i * 0.75, oy + 16.4, 6.7 + i * 0.7), "tile": 1} for i in range(8)], SHINGLE)
    mesh_obj("cho_tower", [{"lo": (ox - 2, oy - 2.5, 0), "hi": (ox + 2, oy + 1.5, 11), "tile": 1}], LOG)
    mesh_obj("cho_spire", [((ox - 2.3 + i * 0.4, oy - 2.8 + i * 0.4, 11 + i * 0.9), (ox + 2.3 - i * 0.4, oy + 1.8 - i * 0.4, 11.9 + i * 0.9)) for i in range(5)] +
             [((ox - 0.06, oy - 0.56, 15.5), (ox + 0.06, oy - 0.44, 17.0)), ((ox - 0.4, oy - 0.56, 16.3), (ox + 0.4, oy - 0.44, 16.45))], [SHINGLE])
    mesh_obj("cho_cross", [((ox - 0.06, oy - 0.56, 15.5), (ox + 0.06, oy - 0.44, 17.0)), ((ox - 0.4, oy - 0.56, 16.3), (ox + 0.4, oy - 0.44, 16.45))], GOLD)
    mesh_obj("cho_door", [((ox - 1.0, oy - 2.56, 0), (ox + 1.0, oy - 2.5, 2.8))], mat_flat("chdoor", C(80, 50, 30)))
    mesh_obj("cho_path", [{"lo": (ox - 1.4, oy - 30, 0), "hi": (ox + 1.4, oy - 2.5, 0.02), "tile": 1}], GRAVEL)
    ring_trees(ox, oy + 8, 18, 44, 60, keep_out=lambda x, y: y < oy and abs(x - ox) < 14)
    flowers(220, (ox - 14, ox + 14, oy - 26, oy - 3))

def mountains(ox=0, oy=0):
    light_preset("dawn")
    ground("mtg", SNOWG, 160, ox, oy + 30, -0.01)
    mesh_obj("mtroad", [{"lo": (ox - 40, oy - 1.6, -0.005), "hi": (ox + 40, oy + 1.6, 0.012), "tile": 1}], mat_tex("mroad", 16, 16, None, 0.1, lambda x, y: C(150, 140, 130) if random.random() > 0.3 else C(120, 110, 100)))
    rnd = random.Random(15)
    for i, (x, y, h, r) in enumerate(((-30, 34, 26, 16), (-6, 46, 34, 20), (22, 38, 28, 17), (44, 54, 30, 18), (-50, 60, 30, 18), (8, 70, 38, 22))):
        steps = 8
        rock = [{"lo": (ox + x - r * (1 - k / steps), oy + y - r * (1 - k / steps), h * k / steps), "hi": (ox + x + r * (1 - k / steps), oy + y + r * (1 - k / steps), h * (k + 1) / steps), "tile": 1} for k in range(steps)]
        mesh_obj(f"mt{i}", rock[:5], ROCKM); mesh_obj(f"mts{i}", rock[5:], SNOWG)
    # rocks along the pass where the ambush waits
    for i in range(10):
        x, y = rnd.uniform(-18, 18), rnd.choice([rnd.uniform(4, 9), rnd.uniform(-9, -5)])
        s = rnd.uniform(0.8, 2.0)
        mesh_obj(f"rk{i}", [((ox + x - s, oy + y - s * 0.8, 0), (ox + x + s, oy + y + s * 0.8, s * 1.3))], ROCKM)
    pts = [(int(ox + rnd.uniform(-60, 60)), int(oy + rnd.uniform(14, 30)), rnd.randint(5, 8)) for _ in range(28)]
    forest(pts)

def battlefield(ox=0, oy=0):
    light_preset("dusk")
    ground("bfg", GRASS, 150, ox, oy, -0.01)
    mesh_obj("bfmud", [{"lo": (ox - 30, oy - 10, -0.005), "hi": (ox + 30, oy + 10, 0.01), "tile": 1}], DIRT)
    for i in range(10):
        puff(f"bfs{i}", (ox + random.uniform(-20, 20), oy + random.uniform(4, 14), 0.8), random.randint(1, 30), 4, 1.6, SMOKE_L, rise=4, life=120)

# ===================================================================== shots
def shot1():   # title: snowy Lauda - the manor, the huts and riders on the road
    lauda(0, 8, "dawn")
    snowfall("sf", 0, -10, 400, 30)
    for i, c in enumerate([kmicic()] + [kompan(j) for j in range(3)]):
        x0 = 0.8 - (i % 2) * 1.6
        rider(c, f"h{i}", [(1, (x0, -44 - i * 3)), (N, (x0, -34 - i * 3))])
    cam([(1, (-20.0, -66.0, 20.0), (0.0, -16.0, 2.0)), (N, (-16.0, -60.0, 17.0), (0.0, -10.0, 2.0))])

def shot2():   # the year 1655
    lauda(0, 8, "dawn")
    snowfall("sf", 0, -10, 300, 20)
    ftext("rok", "1655", (0.0, -16.0, 6.6), 2.0, (1, 0.8, 0.2), 4)
    for i, c in enumerate([kmicic()] + [kompan(j) for j in range(3)]):
        x0 = 0.8 - (i % 2) * 1.6
        rider(c, f"h{i}", [(1, (x0, -34 - i * 3)), (N, (x0, -26 - i * 3))])
    cam([(1, (6.0, -42.0, 6.0), (0.0, 2.0, 5.0)), (N, (5.0, -36.0, 5.4), (0.0, 2.0, 5.4))])

def shot3():   # Kmicic, a hot-headed young officer, comes to Lauda to Olenka Billewiczowna
    lauda(0, 8, "dawn")
    snowfall("sf", 0, -10, 300, 20)
    k1, k2 = PF(1), PF(2)
    k = kmicic(); riders = [k] + [kompan(j, tag="Kompan" if j == 0 else None) for j in range(3)]
    for i, c in enumerate(riders):
        x0 = 0.8 - (i % 2) * 1.8
        rider(c, f"h{i}", [(1, (x0, -40 - i * 2.6)), (k2 - 2, (x0, -12 - i * 2.6))])
    sabre = karabela(k, in_hand=True); sabre_up(k, 10)
    exclaim(k, 14, "!", (1, 0.45, 0.1), z=3.6)
    ftext("lauda", "LAUDA", (0.0, 4.0, 9.0), 1.4, (1, 0.85, 0.3), k1 + 4)
    o = olenka(pos=(0.6, 4.6, 0)); place(o, (0.6, 4.6), (0.2, 2.0)); idle(o, 1, N)
    kc = km("KmicicC", pos=(0.2, 2.2, 0))
    place(kc, (0.2, 2.2), (0.6, 4.6)); idle(kc, 1, N)
    kx(kc.root, k2 + 10, 0); kx(kc.root, k2 + 16, 0.35); kx(kc.root, k2 + 28, 0)
    pop_heart("h3", None, k2 + 30, z=3.0).location = (0.4, 3.4, 3.0)
    cuts([(0, (4.0, -48.0, 2.6), (0.0, -40.0, 2.2), (4.0, -30.0, 2.8), (0.0, -20.0, 2.2)),
          (1, (-14.0, -36.0, 12.0), (0.0, -4.0, 2.0), (-10.0, -30.0, 9.0), (0.0, -2.0, 2.4)),
          (2, (3.6, -2.4, 2.4), (0.4, 3.4, 2.0), (3.2, -1.8, 2.4), (0.4, 3.4, 2.1))])

def shot4():   # whom, according to her grandfather's will, he is to marry
    lauda(0, 8, "dawn")
    o = olenka(pos=(1.0, 3.6, 0)); place(o, (1.0, 3.6), (-1.0, 3.6)); idle(o, 1, N)
    k = kmicic(pos=(-1.0, 3.6, 0)); place(k, (-1.0, 3.6), (1.0, 3.6)); idle(k, 1, N)
    d = noble("Billewicz", "kontusz_brown", C(120, 80, 50), C(236, 236, 236), tag="Billewicz", pos=(0.0, 4.8, 1.6))
    place(d, (0.0, 4.8), (0.0, -6)); d.root.location.z = 1.6; ghost_all(d)
    pop(d.root, 4, 5); nod_talk(d, 12, 60)
    sc = mesh_obj("testament", [((-0.7, -0.02, -0.5), (0.7, 0.02, 0.5), 0), ((-0.75, -0.04, 0.45), (0.75, 0.04, 0.6), 1), ((-0.75, -0.04, -0.6), (0.75, 0.04, -0.45), 1),
                                ((-0.12, -0.05, -0.42), (0.12, -0.03, -0.2), 2)], [PAPER, WOOD, mat_flat("seal5", C(170, 20, 30))], None, (0.0, 3.4, 2.4))
    pop(sc, 10, 4)
    text3d("testt", "TESTAMENT", (0.0, 3.36, 2.55), 0.16, mat_flat("ink5", C(40, 30, 20)), parent=None)
    hide(bpy.data.objects["testt"], [(1, True), (14, False)])
    for i, x in enumerate((-0.25, 0.25)):
        r = mesh_obj(f"ring{i}", [((-0.14, -0.03, -0.14), (0.14, 0.03, -0.09)), ((-0.14, -0.03, 0.09), (0.14, 0.03, 0.14)),
                                  ((-0.14, -0.03, -0.14), (-0.09, 0.03, 0.14)), ((0.09, -0.03, -0.14), (0.14, 0.03, 0.14))], GOLD, None, (x, 3.4, 1.55))
        pop(r, 34 + i * 4, 4)
    hearts_rise("h4", (0.0, 3.5, 2.2), 44, 5)
    ftext("slub", "ŚLUB", (0.0, 3.6, 3.5), 0.38, (1, 0.6, 0.8), 40)
    cam([(1, (0.4, -2.6, 2.4), (0.0, 3.6, 2.3)), (N, (0.3, -1.8, 2.3), (0.0, 3.6, 2.4))])

def shot5():   # Kmicic's companions brawl in the area, so the local nobles kill them
    village(0, "dusk")
    ks = []
    for i in range(4):
        c = kompan(i, tag="Kompan" if i == 0 else None); x = -6.0 + i * 1.3
        place(c, (x, -1.0), (x, -8)); idle(c, 1, N); ks.append(c)
        goblet(c, "L"); arm_fwd(c.armL, [(1, 1.0)]); laugh(c, 4, 50)
        pistol(f"kp{i}", c.armR)
        for f in range(8 + i * 7, 50, 22):
            arm_fwd(c.armR, [(f - 3, 0.5), (f, 2.9), (f + 6, 0.5)])
            flash(f"kpf{i}_{f}", (x, -1.0, 3.2), f + 1, 0.35); puff(f"kpp{i}_{f}", (x, -1.0, 3.4), f + 1, 2, 0.5)
    fence = mesh_obj("bfence", [((-0.06, -0.06, 0), (0.06, 0.06, 1.0)), ((-1.5, -0.04, 0.6), (1.5, 0.04, 0.7))], WOOD, None, (-1.0, 2.6, 0))
    fence.keyframe_insert("rotation_euler", frame=30); fence.rotation_euler.x = 1.5; fence.keyframe_insert("rotation_euler", frame=36)
    clash = round(N * 0.62)
    bs = []
    for i in range(5):
        b = butrym(i, tag="Butrym" if i == 0 else None); x0 = 8.0 + i * 1.2
        b.root.location = (x0, 1.0 + (i % 2), 0); karabela(b, in_hand=True)
        move(b, [(clash - 34, (x0, 1.0 + (i % 2))), (clash - 4, (-2.0 + i * 1.0, -0.2 + (i % 2) * 0.6))], period=10, swing=0.6)
        sabre_up(b, clash - 30)
        arm_fwd(b.armR, [(clash, 2.9), (clash + 4, 1.0)])
        exclaim(b, clash - 30, "!", (1, 0.2, 0.2), z=3.6) if i == 0 else None
        bs.append(b)
    for i in range(3):
        flash(f"clash{i}", (-3.5 + i * 1.3, -0.6, 1.8), clash + i * 3, 0.5)
    for i, c in enumerate(ks):
        face(c, clash - 14, (2.0, 0.0), turn=3)
        lean_fall(c, clash + 4 + i * 2, clash + 12 + i * 2)
        if c.tag:
            hide(c.tag, [(1, False), (clash + 6, True)])
    for i in range(4):
        cr = mesh_obj(f"cross{i}", [((-0.07, -0.07, 0), (0.07, 0.07, 1.2)), ((-0.4, -0.07, 0.75), (0.4, 0.07, 0.88))], WOOD, None, (-6.0 + i * 1.3, 4.0, 0))
        pop(cr, clash + 26 + i * 3, 4)
    cuts([(0, (-2.0, -9.0, 2.0), (-4.0, 0.0, 2.0), (-1.4, -8.4, 2.1), (-3.6, 0.0, 2.1)),
          (0.5, (1.0, -10.0, 3.4), (-1.0, 0.6, 1.4), (0.4, -9.0, 3.6), (-2.0, 0.6, 1.2))])

def shot6():   # in revenge Kmicic burns the village of Wolmontowicze, and then abducts Olenka
    light_preset("night")
    hs = village(0, "night", tavern=False)
    k = kmicic(pos=(-3.0, -0.4, 0)); place(k, (-3.0, -0.4), (0.0, 6.0)); idle(k, 1, N)
    t, L = torch_obj(k); flicker(L, 1, N, 90); arm_fwd(k.armR, [(1, 0.6), (6, 2.6), (14, 1.2)])
    for i, x in enumerate((-14, -7, 0, 7, 14)):
        roof_fire(f"rf{i}", x, 6.0, 4.4, 10 + abs(x) // 7 * 6)
    for i in range(4):
        v = make_char(f"Wiesniak{i}", "peasant", (0, 0, 0), 0, hair=random.choice([C(90, 70, 50), C(170, 160, 150)])); x0 = -6 + i * 4
        v.root.location = (x0, 3.2, 0)
        move(v, [(14 + i * 3, (x0, 3.2)), (14 + i * 3 + 34, (x0 + 8, -8.0))], period=10, swing=0.7)
        hands_to_face(v, 12 + i * 3)
    cut = round(N * 0.55)
    ox = 300
    ground("vg2", SNOWG, 120, ox, 0, -0.02)
    for i in range(6):
        bare_tree(ox - 20 + i * 8, 8 + (i % 2) * 3, 5, name=f"ntree{i}")
    k2 = km("KmicicR"); h = rider(k2, "kh", [(cut - 4, (ox - 10, 0.0)), (N + 10, (ox + 12, 0.0))])
    o = olenka(); o.root.parent = h.root; o.root.location = (0, -0.55, 1.15); o.legL.rotation_euler = (0.5, -0.5, 0); o.legR.rotation_euler = (0.5, 0.5, 0)
    arm_fwd(o.armL, [(1, 2.6)]); arm_fwd(o.armR, [(1, 2.6)])
    exclaim(o, cut + 6, "!", (1, 0.3, 0.6), z=3.0)
    point((ox, -6, 6), 600, (0.6, 0.7, 1.0), 4)
    cuts([(0, (-1.0, -10.0, 3.0), (-1.0, 4.0, 3.0), (-1.6, -9.0, 3.6), (-1.0, 4.0, 3.6)),
          (0.55, (ox - 6.0, -8.0, 2.4), (ox - 4.0, 0.0, 2.2), (ox + 8.0, -8.0, 2.4), (ox + 6.0, 0.0, 2.2))])

def shot7():   # colonel Wolodyjowski saves her, beats Kmicic in a duel, but spares his life
    lauda(0, 8, "dusk")
    snowfall("sf", 0, -4, 260, 14)
    k1 = PF(1)
    o = olenka(pos=(3.4, 4.2, 0)); place(o, (3.4, 4.2), (0.0, 0.0)); idle(o, 1, N)
    w = wolodyjowski(); w.root.location = (-8.0, -3.0, 0)
    move(w, [(1, (-8.0, -3.0)), (k1 - 6, (-1.4, 0.0))], period=12)
    face(w, k1 - 5, (1.4, 0.0), turn=3)
    k = kmicic(pos=(1.4, 0.0, 0)); place(k, (1.4, 0.0), (-1.4, 0.0)); idle(k, 1, k1 + 40)
    ws = karabela(w, in_hand=True); ks = karabela(k, in_hand=True)
    for i, f in enumerate(range(k1, k1 + 40, 8)):
        arm_fwd(w.armR, [(f, 1.0), (f + 4, 2.2), (f + 8, 1.0)]); arm_fwd(k.armR, [(f + 2, 1.0), (f + 5, 2.0), (f + 8, 1.0)])
        flash(f"duel{i}", (0.0, 0.0, 2.0), f + 4, 0.35)
    hide(ks, [(1, False), (k1 + 40, True)])
    fs = mesh_obj("flysabre", [((-0.03, -0.6, -0.03), (0.03, 0.2, 0.03))], STEEL, None, (0.9, 0.0, 1.8))
    hide(fs, [(1, True), (k1 + 40, False)])
    locs(fs, [(k1 + 40, (0.9, 0.0, 1.8)), (k1 + 52, (3.4, -1.0, 0.05))]); rotx(fs, [(k1 + 40, 0), (k1 + 52, 6.0)])
    lean_fall(k, k1 + 42, k1 + 50)
    arm_fwd(w.armR, [(k1 + 56, 1.6), (k1 + 66, 0.4)])
    hide(ws, [(1, False), (k1 + 66, True)])
    arm_fwd(w.armL, [(k1 + 70, 0), (k1 + 76, 1.4)])
    sparkles("mercy", (0.0, 0.0, 2.0), k1 + 70, n=18, col=C(255, 240, 180))
    ftext("darow", "DAROWANE ŻYCIE", (0.0, 1.2, 3.4), 0.36, (1, 0.85, 0.3), k1 + 72)
    cuts([(0, (-6.0, -9.0, 2.4), (-2.0, 0.0, 1.8), (-4.0, -8.0, 2.4), (-1.0, 0.0, 1.8)),
          (1, (0.4, -5.6, 2.0), (0.0, 0.2, 1.6), (0.2, -4.6, 2.2), (0.0, 0.2, 1.4))])

def shot8():   # the Swedes invade Poland
    light_preset("dusk")
    ground("sg", SNOWG, 160, 0, 20, -0.01)
    i = 0
    for r in range(5):
        for j in range(9):
            x0 = -8 + j * 2.0 + (r % 2) * 1.0; y0 = 6 + r * 2.2
            s = swede(i, (x0, y0, 0)); i += 1
            if r == 0 and j in (1, 7):
                carried_flag(s)
            move(s, [(1, (x0, y0)), (N + 10, (x0, y0 - 6))], period=12, swing=0.5, arms=False)
            arm_fwd(s.armR, [(1, 0.35)])
    for j in range(5):
        flag(-14 + j * 7, 22, 6.0, 0, f"sfl{j}")
    flood = mesh_obj("flood", [((-40, -1, 0), (40, 60, 0.4))], mat_emit("floodm", (0.2, 0.4, 0.95), 0.6, alpha=0.35), None, (0, 10, 0))
    flood.scale = (1, 1, 0); flood.keyframe_insert("scale", frame=1); flood.scale = (1, 1, 1); flood.keyframe_insert("scale", frame=N)
    ftext("potop", "POTOP", (0.0, 14.0, 8.4), 2.6, (0.35, 0.6, 1.0), 4)
    cam([(1, (0.0, -14.0, 7.5), (0.0, 12.0, 2.0)), (N, (0.0, -11.0, 6.5), (0.0, 12.0, 2.6))])

def shot9():   # Kmicic enters the service of hetman Janusz Radziwill, who betrays the king and makes a deal with the Swedes
    kiejdany_hall(0, 0)
    k1 = PF(1)
    j = janusz(pos=(0, 3.1, 0)); place(j, (0, 3.1), (0, -6)); seated(j); idle(j, 1, N)
    arm_fwd(j.armR, [(1, 0.9)])
    k = kmicic(pos=(0, 0.6, 0)); place(k, (0, 0.6), (0, 3.1)); kneel(k, 1)
    hand_on_heart(k, 8, 30)
    sparkles("oath", (0, 1.0, 2.0), 30, n=14, col=C(255, 220, 120))
    # after the cut: Radziwill shakes hands with a Swedish envoy over the treaty
    j2 = janusz("JanuszB", pos=(1.8, 0.0, 0)); place(j2, (1.8, 0.0), (3.4, 0.0)); idle(j2, 1, N)
    sw = miller((3.4, 0.0, 0), name="Szwedzki"); place(sw, (3.4, 0.0), (1.8, 0.0)); idle(sw, 1, N)
    for c in (j2, sw):
        hide(c.root, [(1, True), (k1, False)])
    hide(sw.tag, [(1, True), (k1, True)]); st = name_tag("Szwed", sw.root, sw.tag.location.z); hide(st, [(1, True), (k1, False)])
    for c in (j, k):
        hide(c.root, [(1, False), (k1, True)])
    for c in (j2, sw):
        arm_fwd(c.armR, [(k1 + 4, 0), (k1 + 10, 1.3)])
        for f in range(k1 + 12, k1 + 40, 6):
            arm_fwd(c.armR, [(f, 1.3), (f + 3, 1.05)])
    doc = mesh_obj("ugoda", [((-0.4, -0.3, 0.96), (0.4, 0.3, 0.97))], PAPER, None, (2.6, 0.8, 0))
    pt = bpy.data.objects.get("portrait") or None
    coins_pile(3.0, 1.2, 0.95, n=14, r=0.25)
    ftext("zdrada", "ZDRADA", (2.6, 2.2, 3.2), 0.5, (1, 0.2, 0.2), k1 + 16)
    crownx = mesh_obj("kcrown", [((-0.3, -0.05, 0), (0.3, 0.05, 0.12)), ((-0.3, -0.05, 0.12), (-0.18, 0.05, 0.35)), ((-0.06, -0.05, 0.12), (0.06, 0.05, 0.4)), ((0.18, -0.05, 0.12), (0.3, 0.05, 0.35))], GOLD, None, (-3.2, 4.8, 3.7))
    crownx.keyframe_insert("location", frame=k1 + 18); crownx.keyframe_insert("rotation_euler", frame=k1 + 18)
    crownx.location = (-3.0, 4.2, 0.05); crownx.keyframe_insert("location", frame=k1 + 32); crownx.rotation_euler.y = 1.4; crownx.keyframe_insert("rotation_euler", frame=k1 + 32)
    cuts([(0, (3.2, -3.0, 2.0), (0.0, 2.0, 1.6), (2.8, -2.4, 2.0), (0.0, 2.0, 1.6)),
          (1, (2.6, -3.6, 2.2), (2.4, 0.6, 1.8), (2.6, -3.0, 2.2), (2.4, 0.6, 1.9))])

def shot10():  # Olenka considers Kmicic a traitor
    lauda(0, 8, "dusk")
    o = olenka(pos=(0.8, 3.8, 0)); place(o, (0.8, 3.8), (-0.6, 1.8)); idle(o, 1, N)
    k = kmicic(pos=(-0.6, 1.8, 0)); place(k, (-0.6, 1.8), (0.8, 3.8)); idle(k, 1, N)
    point_at(o, 8, (-0.6, 1.8))
    exclaim(o, 12, "!", (1, 0.2, 0.2), z=3.1)
    ftext("zdrajca", "ZDRAJCA!", (0.2, 4.4, 3.4), 0.4, (1, 0.2, 0.2), 14)
    heart_split("hs10", (0.1, 2.8, 3.4), 4, 26)
    kx(k.head, 30, 0.4)
    cam([(1, (2.6, -1.6, 2.2), (0.0, 3.0, 2.2)), (N, (2.3, -1.2, 2.2), (0.0, 3.0, 2.3))])

def shot11():  # learning the truth about the Radziwills, he abducts prince Boguslaw, but Boguslaw escapes and badly wounds him
    kiejdany_hall(0, 0)
    k1, k2 = PF(1), PF(2)
    j = janusz(pos=(-0.6, 2.2, 0)); place(j, (-0.6, 2.2), (0.6, 2.2)); idle(j, 1, k1); laugh(j, 6, k1)
    b = boguslaw(pos=(0.6, 2.2, 0)); place(b, (0.6, 2.2), (-0.6, 2.2)); idle(b, 1, k1); laugh(b, 10, k1)
    coins_pile(0.0, 2.9, 0.0, n=20, r=0.4)
    k = kmicic(pos=(2.8, -0.4, 0)); place(k, (2.8, -0.4), (0.0, 2.2)); idle(k, 1, k1)
    exclaim(k, 20, "!", (1, 0.85, 0.3), z=3.6)
    ftext("prawda", "PRAWDA", (0.0, 3.4, 4.3), 0.4, (1, 0.85, 0.3), 24)
    # B: on the snowy road with the captive prince
    ox = 300
    light_preset("dusk")
    ground("rg", SNOWG, 140, ox, 0, -0.02)
    mesh_obj("rroad", [{"lo": (ox - 50, -1.6, -0.005), "hi": (ox + 50, 1.6, 0.012), "tile": 1}], mat_tex("sroad2", 16, 16, None, 0.1, lambda x, y: C(200, 196, 190) if random.random() > 0.3 else C(150, 130, 110)))
    for i in range(8):
        bare_tree(ox - 28 + i * 8, 6 + (i % 2) * 3, 5, name=f"rtree{i}")
    kr = km("KmicicR"); rider(kr, "krh", [(k1 - 2, (ox - 10, -0.6)), (k2 - 2, (ox + 3, -0.6))])
    br = boguslaw("BoguslawR"); rider(br, "brh", [(k1 - 2, (ox - 13, 0.8)), (k2 - 2, (ox + 0, 0.8))])
    tied(br)
    # C: Boguslaw breaks free and fires
    cx = 600
    ground("rg2", SNOWG, 80, cx, 0, -0.02)
    for i in range(5):
        bare_tree(cx - 14 + i * 7, 6 + (i % 2) * 2, 5, name=f"ctree{i}")
    kc = km("KmicicCC", pos=(cx - 1.0, 0.0, 0)); place(kc, (cx - 1.0, 0.0), (cx + 1.0, 0.0)); idle(kc, 1, k2 + 14)
    bc = boguslaw("BoguslawC", pos=(cx + 1.0, 0.0, 0)); place(bc, (cx + 1.0, 0.0), (cx - 1.0, 0.0)); idle(bc, 1, N)
    pistol("bpist", bc.armR)
    arm_fwd(bc.armR, [(k2 + 4, 0), (k2 + 10, 1.5)])
    flash("bshot", (cx + 0.2, -0.1, 2.0), k2 + 14, 0.7); puff("bshotp", (cx + 0.2, -0.1, 2.0), k2 + 14, 3, 0.6)
    fall_back(kc, k2 + 15, k2 + 30, (cx - 3.0, 0.0))
    dizzy((cx - 3.0 - 1.75, 0.0, 0.75), k2 + 32, N + 20)
    hide(kc.tag, [(1, False), (k2 + 16, True)])
    move(bc, [(k2 + 26, (cx + 1.0, 0.0)), (N + 10, (cx + 9.0, -3.0))], period=10, swing=0.7)
    cuts([(0, (1.0, -6.4, 2.4), (1.4, 1.0, 2.0), (1.0, -5.6, 2.4), (1.4, 1.0, 2.0)),
          (1, (ox - 4.0, -14.0, 3.0), (ox - 4.0, 0.0, 1.6), (ox - 3.6, -13.4, 3.0), (ox - 3.6, 0.0, 1.6)),
          (2, (cx + 0.6, -6.0, 2.0), (cx - 0.4, 0.0, 1.6), (cx + 0.2, -6.6, 2.4), (cx - 2.0, 0.0, 0.8))])

def shot12():  # Kmicic decides to atone for his sins
    light_preset("dusk")
    ground("pg", SNOWG, 120, 0, 10, -0.01)
    mesh_obj("bigcross", [((-0.14, -0.14, 0), (0.14, 0.14, 4.0)), ((-1.0, -0.14, 2.8), (1.0, 0.14, 3.1)), ((-0.3, -0.18, 3.2), (0.3, -0.14, 3.24))], WOOD, None, (0, 2.0, 0))
    mesh_obj("crossroof", [((-0.5, -0.4, 4.0), (0.5, 0.4, 4.15))], SHINGLE, None, (0, 2.0, 0))
    for i in range(5):
        bare_tree(-16 + i * 8, 12 + (i % 2) * 4, 5, name=f"ptree{i}")
    snowfall("sf", 0, 0, 200, 10)
    k = kmicic(pos=(0, 0.8, 0)); place(k, (0, 0.8), (0, 2.0)); kneel(k, 1); bandage(k)
    arm_fwd(k.armL, [(1, 1.3)]); arm_fwd(k.armR, [(1, 1.3)]); arm_in(k, 1, 0.5); kx(k.head, 1, 0.3)
    tears(k, 10, N)
    L = point((0, 1.2, 5.0), 0, (1, 0.9, 0.6), 0.8); L.data.keyframe_insert("energy", frame=8); L.data.energy = 300; L.data.keyframe_insert("energy", frame=30)
    sparkles("pok", (0, 1.4, 3.2), 18, n=16, col=C(255, 240, 180))
    ftext("pokuta", "POKUTA", (0.6, 1.8, 4.4), 0.5, (1, 0.85, 0.3), 14, rot=(math.pi / 2, 0, 0.66))
    cam([(1, (3.4, -1.8, 2.0), (0.0, 1.4, 2.0)), (N, (3.0, -1.4, 2.0), (0.0, 1.4, 2.2))])

def shot13():  # he changes his name to Babinicz and fights the Swedes
    light_preset("dawn")
    ground("bg", SNOWG, 140, 0, 10, -0.01)
    for i in range(6):
        bare_tree(-20 + i * 8, 14 + (i % 2) * 4, 5, name=f"btree{i}")
    k = kmicic(pos=(0, 0, 0)); place(k, (0, 0), (0, -6)); idle(k, 1, N)
    swap_tag(k, "Babinicz", 18)
    ks = karabela(k, in_hand=True); sabre_up(k, 40)
    for i in range(4):
        c = butrym(i + 10); x0 = -3.6 + i * 2.4
        if x0 > -0.5 and x0 < 0.5:
            x0 = 1.2
        h = horse(f"tr{i}", (x0, 3.4, 0)); ride(c, h); h.root.rotation_euler.z = 0.0
        sabre_up(c, 44 + i * 2); karabela(c, in_hand=True)
    flag(4.6, 5.0, 5.0, 0, "trflag")
    bpy.data.objects["trflag_cloth"].data.materials[0] = PLRED

    cam([(1, (0.6, -4.6, 1.2), (0.0, 1.0, 2.2)), (N, (0.4, -4.0, 1.2), (0.0, 1.0, 2.4))])

def shot14():  # defends Jasna Gora, blows up the Swedish kolubryna, is taken prisoner and barely escapes with his life
    jasna_gora(0, 40, "dusk")
    swede_camp(0, 6, 0, n=16, spread=(30, 8))
    for i, x in enumerate((-12, -4, 6, 14)):
        cannon_small(x, 12.5, ang_to((x, 12.5), (0, 40)), 0, f"cs{i}")
        for f in range(8 + i * 9, PF(1), 30):
            flash(f"csf{i}_{f}", (x * 0.97, 14.6, 0.85), f, 0.6); puff(f"csp{i}_{f}", (x * 0.97, 14.8, 1.0), f, 3, 0.9)
    for i, x in enumerate((-6, -2, 3, 7)):
        flash(f"dwf{i}", (x, 29.6, 9.6), 14 + i * 9, 0.35); puff(f"dwp{i}", (x, 29.4, 9.8), 14 + i * 9, 2, 0.6)
    k1, k2 = PF(1), PF(2)
    ox = 600
    kol = battery(ox, 0, night=False)
    boom = k1 + 8
    hide(kol.root, [(1, False), (boom, True)])
    explosion((ox, 0, 1.8), boom, 1.3)
    bx = 1200
    door = barn(bx, 0)
    kb = noble("KmicicB", "kontusz_red", C(170, 30, 40), C(150, 100, 50), tag="Babinicz", pos=(bx, 1.05, 0))
    place(kb, (bx, 1.05), (bx, -10)); ropes = tied(kb); struggle(kb, k2, k2 + 16, amp=0.12, step=6)
    km = kiemlicz("Kiemlicz", C(180, 180, 180), (bx - 0.9, 0.3, 0)); place(km, (bx - 0.9, 0.3), (bx, 1.05)); idle(km, 1, N)
    free = k2 + 22
    arm_fwd(km.armR, [(free - 6, 0.2), (free, 1.3), (free + 6, 0.2)])
    hide(ropes, [(1, False), (free, True)])
    kx(kb.armL, free, 0.5); kx(kb.armR, free, 0.5); kx(kb.armL, free + 1, 0); kx(kb.armR, free + 1, 0)
    ky(kb.armL, free, 0.3); ky(kb.armR, free, -0.3); ky(kb.armL, free + 1, 0); ky(kb.armR, free + 1, 0)
    move(kb, [(free + 6, (bx, 1.05)), (N + 10, (bx - 8.0, -1.0))], period=10, swing=0.7)
    cuts([(0, (-26, -10, 16), (0, 30, 7), (-21, -7, 13), (0, 30, 7.5)),
          (1, (ox + 12, -17, 4.5), (ox, 0, 3.2), (ox + 13, -19, 5.0), (ox, 0, 4.2)),
          (2, (bx + 3.4, -4.6, 2.6), (bx - 0.6, 0.4, 1.5), (bx + 3.0, -4.0, 2.6), (bx - 1.6, 0.0, 1.5))])
    cam_shake(boom, boom + 24, 0.4)

def shot15():  # he guards king Jan Kazimierz on his way home and saves him from death in the mountains
    mountains(0, 0)
    k1 = PF(1)
    kr = krol(); hk = rider(kr, "kingh", [(1, (-14.0, 0.0)), (k1 + 10, (-2.0, 0.0)), (N, (-1.2, 0.0))], period=12)
    es = []
    for i in range(2):
        c = butrym(20 + i); rider(c, f"eh{i}", [(1, (-18.0 - i * 3, 0.9 - i * 1.8)), (k1 + 10, (-6.0 - i * 3, 0.9 - i * 1.8)), (N, (-5.4 - i * 3, 0.9 - i * 1.8))], period=12)
    k = kmicic(tag="Babinicz"); hb = rider(k, "bh", [(1, (-11.0, -1.8)), (k1 + 10, (1.0, -1.8)), (N, (1.6, -1.8))], period=12)
    ks = karabela(k, in_hand=True)
    sws = []
    for i, (x, y) in enumerate(((6.0, 5.0), (9.0, 4.2), (7.6, 6.6))):
        s = swede(40 + i, (x, y, 1.2)); place(s, (x, y), (0.0, 0.0)); s.root.location.z = 1.2
        hide(s.root, [(1, True), (k1, False)])
        arm_fwd(s.armR, [(k1, 0.3), (k1 + 8, 1.4)])
        flash(f"amb{i}", (x - 1.0, y - 1.2, 2.6), k1 + 12 + i * 4, 0.45); puff(f"ambp{i}", (x - 1.0, y - 1.2, 2.6), k1 + 12 + i * 4, 2, 0.6)
        sws.append(s)
    exclaim(kr, k1 + 12, "!", (1, 0.2, 0.2), z=4.6)
    sabre_up(k, k1 + 14)
    for i in range(3):
        flash(f"kb{i}", (3.0 + i * 1.2, 2.4, 2.6), k1 + 22 + i * 6, 0.5)
    for i, s in enumerate(sws):
        p = (s.root.location.x, s.root.location.y)
        move(s, [(k1 + 30 + i * 3, p), (N + 10, (p[0] + 9, p[1] + 8))], period=10, swing=0.7)
    ftext("ratuje", "RATUJE KRÓLA", (0.0, 3.0, 6.0), 0.8, (1, 0.85, 0.3), k1 + 34)
    cuts([(0, (-4.0, -14.0, 4.0), (-6.0, 4.0, 3.0), (2.0, -14.0, 4.6), (-2.0, 4.0, 3.2)),
          (1, (-6.0, -8.0, 3.4), (2.0, 2.0, 2.6), (-5.0, -7.0, 3.6), (2.6, 2.0, 2.8))])

def shot16():  # he fights in further battles and gets wounded
    battlefield(0, 0)
    k1 = PF(1)
    k = kmicic(tag="Babinicz"); h = rider(k, "bh", [(1, (-12.0, 0.0)), (N, (6.0, 0.0))], period=8)
    ks = karabela(k, in_hand=True); sabre_up(k, 2)
    for i in range(5):
        c = butrym(30 + i); rider(c, f"ch{i}", [(1, (-15.0 - i * 2.0, -2.0 + (i % 3) * 1.8)), (N, (3.0 - i * 2.0, -2.0 + (i % 3) * 1.8))], period=8)
        karabela(c, in_hand=True); sabre_up(c, 2 + i)
    for j in range(8):
        s = swede(50 + j, (12.0, -5 + j * 1.4, 0)); place(s, (12.0, -5 + j * 1.4), (0, -5 + j * 1.4)); idle(s, 1, N)
        arm_fwd(s.armR, [(1, 1.4)])
        flash(f"vol{j}", (10.8, -5 + j * 1.4, 1.6), 10 + j * 2, 0.4); puff(f"volp{j}", (10.8, -5 + j * 1.4, 1.7), 10 + j * 2, 2, 0.6)
    flash("hit", (k.root.location.x, 0.0, 2.6), k1 + 4, 0.6)
    exclaim(k, k1 + 6, "!", (1, 0.2, 0.2), z=3.8)
    bd = bandage(k); hide(bd, [(1, True), (k1 + 12, False)])
    kx(k.root, k1 + 4, 0); kx(k.root, k1 + 10, 0.45)
    arm_fwd(k.armR, [(k1 + 4, 2.9), (k1 + 10, 0.4)])
    ftext("ranny", "RANNY", (2.0, 2.0, 4.6), 0.6, (1, 0.2, 0.2), k1 + 10)
    cam([(1, (-12.0, -9.0, 2.6), (-8.0, 0.0, 2.2)), (N, (3.0, -8.0, 2.6), (4.0, 0.0, 2.2))])

def shot17():  # meanwhile Olenka falls into prince Boguslaw's hands; he wants to win her, but she does not give in
    salon_fr(0, 0)
    k1, k2 = PF(1), PF(2)
    o = olenka(); o.root.location = (-4.0, -2.0, 0)
    move(o, [(1, (-4.0, -2.0)), (k1 - 6, (0.8, 1.2))], period=14)
    face(o, k1 - 5, (-0.8, 1.2), turn=3)
    b = boguslaw(); b.root.location = (-4.8, -2.8, 0)
    move(b, [(1, (-4.8, -2.8)), (k1 - 6, (-0.8, 1.2))], period=14)
    face(b, k1 - 5, (0.8, 1.2), turn=3)
    kneel(b, k1 + 2)
    fl = mesh_obj("rose", [((-0.02, -0.02, -0.5), (0.02, 0.02, 0.0), 0), ((-0.08, -0.08, -0.62), (0.08, 0.08, -0.48), 1)], [mat_flat("stem5", C(50, 110, 40)), mat_flat("rosec", C(220, 30, 60))], b.armR, (0, -0.1, -0.62))
    arm_fwd(b.armR, [(k1 + 2, 0.3), (k1 + 8, 1.5)])
    heart_split("hs17", (0.0, 1.2, 3.2), k1 + 10, k2 + 10)
    cross_arms(o, k2)
    for f in range(k2 + 2, k2 + 30, 6):
        kz(o.head, f, 0.4); kz(o.head, f + 3, -0.4)
    kz(o.head, k2 + 32, 0)
    exclaim(o, k2 + 4, "!", (1, 0.2, 0.2), z=3.1)
    ftext("nie", "NIE!", (1.0, 1.8, 3.4), 0.45, (1, 0.2, 0.2), k2 + 6)
    move(o, [(k2 + 36, (0.8, 1.2)), (N + 10, (4.0, -2.0))], period=14)
    cuts([(0, (2.6, -4.6, 2.4), (-1.6, 0.4, 1.6), (2.2, -4.2, 2.4), (-0.8, 0.8, 1.6)),
          (1, (0.4, -2.6, 2.0), (0.0, 1.2, 1.7), (0.3, -2.2, 2.0), (0.0, 1.2, 1.8))])

def shot18():  # Boguslaw is defeated, and the Swedes are driven out of the country
    light_preset("dawn")
    ground("fg", GRASS, 160, 0, 0, -0.01)
    k1 = PF(1)
    b = boguslaw(); hb = rider(b, "bh", [(1, (6.0, 0.0)), (k1, (-10.0, -2.0))], period=8)
    exclaim(b, 6, "!", (1, 0.85, 0.3), z=3.8)
    puff("dust", (6.0, 0.0, 0.3), 1, 6, 0.8, SMOKE_L, rise=1, life=40)
    ftext("przeg", "PRZEGRAŁ", (-1.0, 2.0, 4.0), 0.6, (1, 0.45, 0.2), 10)
    ox = 300
    ground("fg2", GRASS, 160, ox, 0, -0.02)
    i = 0
    for r in range(3):
        for j in range(6):
            x0 = ox - 2 + j * 1.4; y0 = -1 + r * 1.6
            s = swede(i, (x0, y0, 0)); i += 1
            move(s, [(k1 - 2, (x0, y0)), (N + 10, (x0 - 16, y0))], period=8, swing=0.75, arms=False)
            arm_fwd(s.armL, [(1, 2.6)]); arm_fwd(s.armR, [(1, 2.6)])
    for j in range(3):
        f = mesh_obj(f"dropflag{j}", [((-0.04, -0.04, 0), (0.04, 0.04, 2.2), 0), ((0.04, -0.02, 1.3), (1.0, 0.02, 2.1), 1)], [WOOD, SWFLAG], None, (ox + 1 + j * 3.0, -2.0 + j, 0))
        f.keyframe_insert("rotation_euler", frame=k1 + 4 + j * 4); f.rotation_euler.x = 1.5; f.keyframe_insert("rotation_euler", frame=k1 + 12 + j * 4)
    for j in range(5):
        c = butrym(60 + j, (ox + 10 + j * 1.3, 1.0, 0)); place(c, (ox + 10 + j * 1.3, 1.0), (ox, 1.0)); idle(c, 1, N)
        karabela(c, in_hand=True); sabre_up(c, k1 + 6 + j * 2); jump_joy(c, k1 + 12, N)
    pf = flag(ox + 12.5, 3.0, 6.0, 0, "plflag"); bpy.data.objects["plflag_cloth"].data.materials[0] = PLRED
    pop(pf, k1 + 4, 6)
    ftext("wyparci", "SZWEDZI WYPARCI", (ox + 4.0, 4.0, 4.6), 0.7, (1, 0.85, 0.3), k1 + 10)
    cuts([(0, (-2.0, -10.0, 2.4), (0.0, 0.0, 1.8), (-4.0, -9.0, 2.4), (-4.0, 0.0, 1.8)),
          (1, (ox + 4.0, -12.0, 3.4), (ox + 4.0, 1.0, 1.8), (ox + 2.0, -13.0, 4.0), (ox + 2.0, 1.0, 1.8))])

def _congregation(f_turn=None):
    church_upita(0, 0)
    p = ksiadz(pos=(0.0, 4.6, 0.4)); place(p, (0.0, 4.6), (0.0, -6)); p.root.location.z = 0.4; idle(p, 1, N)
    scroll(p); arm_fwd(p.armR, [(1, 1.3)]); arm_fwd(p.armL, [(1, 1.1)])
    seal = mesh_obj("lseal", [((-0.08, -0.02, -0.08), (0.08, 0.0, 0.08))], mat_flat("lsealm", C(180, 20, 30)), p.armR, (0, -0.25, -0.75))
    o = olenka(pos=(-2.0, 2.6, 0)); place(o, (-2.0, 2.6), (0.0, 4.6)); idle(o, 1, N)
    people = [o]
    for i, (x, y) in enumerate(((-3.4, 2.6), (2.0, 2.6), (3.4, 2.6), (-2.8, 0.4), (2.6, 0.4), (4.0, 0.4), (-4.2, 0.4))):
        c = butrym(70 + i, (x, y, 0), tag="Butrym" if i == 0 else None); place(c, (x, y), (x, 4.6)); idle(c, 1, N)
        people.append(c)
    k = kmicic(tag="Babinicz", pos=(0.6, -6.6, 0)); place(k, (0.6, -6.6), (0.0, 4.6)); idle(k, 1, N); bandage(k)
    return p, o, people, k

def shot19():  # in the Upita church the king's letter is read: it praises Babinicz's heroism and announces that he is Kmicic
    p, o, people, k = _congregation()
    k1 = PF(1)
    nod_talk(p, 4, N, speed=7)
    ftext("list", "LIST KRÓLA", (0.0, 5.6, 3.9), 0.36, (1, 0.85, 0.3), 10)
    ftext("bohat", "BOHATERSTWO BABINICZA", (0.0, 5.6, 3.4), 0.24, (1, 1, 1), 50)
    swap_tag(k, "Kmicic", k1 + 6)
    for i, c in enumerate(people):
        face(c, k1 + 2 + i, (0.6, -6.6), turn=6)
        if i % 2 == 0:
            exclaim(c, k1 + 8 + i, "!", (1, 0.85, 0.3), z=3.3)
    ftext("tokmicic", "BABINICZ = KMICIC", (0.6, -5.0, 3.6), 0.34, (1, 0.78, 0.18), k1 + 10, rot=(math.pi / 2, 0, math.pi))
    cuts([(0, (0.0, -8.4, 3.2), (0.0, 4.0, 1.8), (0.0, -6.6, 3.0), (0.0, 4.0, 2.0)),
          (0.32, (0.8, 1.2, 2.2), (0.0, 4.6, 2.2), (0.6, 1.8, 2.2), (0.0, 4.6, 2.4)),
          (1, (0.2, 3.6, 2.6), (0.6, -6.6, 1.8), (0.4, 2.6, 2.6), (0.6, -6.6, 1.8))])

def shot20():  # the Lauda nobles forgive him, and Olenka gives him her hand
    p, o, people, k = _congregation()
    k1 = PF(1)
    hide(k.tag, [(1, True)]); name_tag("Kmicic", k.root, k.tag.location.z)
    for i, c in enumerate(people[1:]):
        face(c, 1, (0.6, -6.6), turn=1)
        karabela(c, in_hand=True); sabre_up(c, 4 + i * 2); laugh(c, 10, k1)
    face(o, 1, (0.6, -6.6), turn=1)
    ftext("vivat", "VIVAT!", (0.0, 1.0, 3.8), 0.5, (1, 0.85, 0.3), 8)
    move(o, [(k1, (-2.0, 2.6)), (k1 + 40, (0.0, -5.4))], period=14)
    face(o, k1 + 41, (0.6, -6.6), turn=3)
    arm_fwd(o.armR, [(k1 + 42, 0), (k1 + 48, 1.4)])
    arm_fwd(k.armL, [(k1 + 46, 0), (k1 + 52, 1.4)])
    hearts_rise("h20", (0.3, -6.0, 2.6), k1 + 50, 6)
    cuts([(0, (2.6, -8.6, 2.8), (0.0, 0.0, 1.8), (2.4, -8.2, 2.8), (0.0, 0.0, 1.8)),
          (1, (3.0, -4.0, 2.2), (0.2, -6.0, 1.8), (2.6, -4.6, 2.2), (0.2, -6.0, 1.8))])

def shot21():  # Kmicic becomes a hero and marries his beloved
    church_outside(0, 0, "dawn")
    o = olenka(pos=(0.5, -4.2, 0)); place(o, (0.5, -4.2), (0.5, -10)); idle(o, 1, N); veil_w = mesh_obj("wveil", [((-0.3, 0.2, -0.9), (0.3, 0.32, 0.62)), ((-0.3, -0.3, 0.46), (0.3, 0.32, 0.6))], WHITE, o.head)
    mesh_obj("wreath", [((-0.3, -0.3, 0.6), (0.3, 0.3, 0.7))], mat_flat("wreathm", C(90, 160, 70)), o.head)
    mesh_obj("bouquet", [((-0.12, -0.12, -0.85), (0.12, 0.12, -0.6))], PETALS[0], o.armL, (0, -0.1, 0))
    arm_fwd(o.armL, [(1, 1.1)])
    k = kmicic(pos=(-0.5, -4.2, 0)); place(k, (-0.5, -4.2), (-0.5, -10)); idle(k, 1, N)
    arm_fwd(o.armR, [(1, 0.3)]); arm_fwd(k.armL, [(1, 0.3)])
    for i in range(10):
        side = -1 if i % 2 else 1; y = -6.0 - (i // 2) * 1.4
        c = butrym(80 + i, (side * 2.4, y, 0)); place(c, (side * 2.4, y), (0, y)); idle(c, 1, N)
        karabela(c, in_hand=True); sabre_up(c, 6 + i * 2); laugh(c, 14, N)
    for i in range(70):
        pt = mesh_obj(f"petal{i}", [((-0.05, -0.05, -0.02), (0.05, 0.05, 0.02))], random.choice(PETALS), None,
                      (random.uniform(-3, 3), random.uniform(-10, -2), random.uniform(3, 6)))
        locs(pt, [(1, tuple(pt.location)), (N, (pt.location.x + random.uniform(-1, 1), pt.location.y, random.uniform(0, 1.5)))])
    hearts_rise("h21", (0.0, -4.2, 2.8), 20, 8)
    ftext("slub", "ŚLUB", (0.0, -2.0, 4.4), 0.7, (1, 0.6, 0.8), 30)
    cam([(1, (0.4, -10.0, 1.8), (0.0, -4.2, 2.0)), (80, (0.6, -12.0, 3.0), (0.0, -4.0, 2.6)), (N, (8.0, -34.0, 18.0), (0.0, 0.0, 4.0))])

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
