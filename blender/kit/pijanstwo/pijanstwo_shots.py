"""'Pijaństwo' (Krasicki) blocky animation - Sarmatian nobles, a manor house and a feast hall.
  & "E:\\blender.exe" --background --python pijanstwo_shots.py -- --shot 3 --frame 40     (one frame, half res)
  & "E:\\blender.exe" --background --python pijanstwo_shots.py -- --shot 3                (whole shot)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction.
"""
import os
_s = open(os.path.join(KIT, "skapiec", "skapiec_shots.py"), encoding="utf-8").read()
exec(_s[:_s.rindex("# ===================================================================== shots")])

WHITEWALL = mat_tex("whitewall", 8, 8, C(238, 234, 222), 0.04)
SHINGLE = mat_tex("shingle", 8, 8, None, 0.1, lambda x, y: C(90, 64, 44) if (x + (2 if y % 2 else 0)) % 4 else C(66, 46, 32))
FUR = mat_tex("fur", 8, 8, None, 0.2, lambda x, y: C(90, 64, 40))
SASH = mat_tex("sash", 8, 8, None, 0.03, lambda x, y: [C(230, 190, 60), C(170, 30, 40), C(230, 190, 60), C(40, 90, 60)][y % 4])
OUTFITS.update({
    "kontusz_red":   dict(main=C(236, 200, 80), sleeve=C(170, 30, 40), pants=C(170, 30, 40), boots=C(200, 150, 40)),
    "kontusz_blue":  dict(main=C(236, 230, 210), sleeve=C(40, 70, 150), pants=C(40, 70, 150), boots=C(200, 150, 40)),
    "kontusz_green": dict(main=C(236, 200, 80), sleeve=C(40, 110, 70), pants=C(40, 110, 70), boots=C(30, 24, 20)),
    "kontusz_purple": dict(main=C(236, 230, 210), sleeve=C(110, 40, 110), pants=C(110, 40, 110), boots=C(200, 150, 40)),
    "kontusz_brown": dict(main=C(236, 200, 80), sleeve=C(120, 80, 50), pants=C(120, 80, 50), boots=C(30, 24, 20)),
    "bishop":        dict(main=C(120, 30, 110), sleeve=C(120, 30, 110), pants=C(120, 30, 110), boots=C(20, 20, 20)),
})

def seated(c):
    """sit down: thighs point FORWARD (negative x in this rig - positive would swing the legs behind the body)"""
    c.root.location.z -= 0.15
    c.legL.rotation_euler.x = c.legR.rotation_euler.x = -1.5

# ===================================================================== Sarmatian costume
def kontusz(c, col):
    """long robe over the zupan, open at the front (zupan shows as a stripe), with a striped sash"""
    m = mat_flat(c.name + "_kont", col)
    mesh_obj(c.name + "_kontusz", [((-0.29, -0.16, 0.12), (-0.04, 0.16, 0.8)), ((0.04, -0.16, 0.12), (0.29, 0.16, 0.8)),
                                   ((-0.29, -0.04, 0.12), (0.29, 0.16, 0.8))], m, c.root)
    mesh_obj(c.name + "_kont_top", [((-0.27, -0.14, 0.0), (-0.06, 0.14, 0.76)), ((0.06, -0.14, 0.0), (0.27, 0.14, 0.76)),
                                    ((-0.27, -0.02, 0.0), (0.27, 0.14, 0.76))], m, c.body)
    mesh_obj(c.name + "_pas", [((-0.3, -0.17, 0.05), (0.3, 0.17, 0.2))], SASH, c.body)
def mustache(c, col):
    mesh_obj(c.name + "_must", [((-0.2, -0.28, 0.12), (0.2, -0.25, 0.19)), ((-0.24, -0.28, 0.0), (-0.16, -0.25, 0.14)),
                                ((0.16, -0.28, 0.0), (0.24, -0.25, 0.14))], mat_flat(c.name + "_mc", col), c.head)
def tuft(c, col):
    """'podgolony leb': shaved sides, a tuft of hair on top"""
    mesh_obj(c.name + "_tuft", [((-0.18, -0.24, 0.48), (0.18, 0.15, 0.56)), ((-0.12, -0.27, 0.36), (0.12, -0.2, 0.52))], mat_flat(c.name + "_tc", col), c.head)
def kolpak(c, feather=C(240, 240, 240)):
    mesh_obj(c.name + "_kolpak", [((-0.3, -0.3, 0.46), (0.3, 0.3, 0.62), 0), ((-0.24, -0.24, 0.62), (0.24, 0.24, 0.8), 1),
                                  ((-0.04, -0.32, 0.6), (0.04, -0.29, 0.68), 2), ((0.06, -0.29, 0.62), (0.12, -0.23, 1.15), 3)],
             [FUR, mat_flat(c.name + "_kc", C(170, 30, 40)), mat_flat("jewelk", C(120, 220, 255), emit=2), mat_flat(c.name + "_feather", feather)], c.head)
def karabela(c, in_hand=False):
    if in_hand:
        return mesh_obj(c.name + "_karabela", [((-0.03, -0.12, -0.04), (0.03, 0.08, 0.04), 1)] +
                        [((-0.025, -0.12 - 0.12 * i, -0.04 + 0.008 * i * i), (0.025, -0.0 - 0.12 * i, 0.02 + 0.008 * i * i), 0) for i in range(7)],
                        [STEEL, GOLD], c.armR, (0, -0.02, -0.62))
    return mesh_obj(c.name + "_scabbard", [((0.28, -0.05, -0.75), (0.33, 0.05, 0.1), 0), ((0.27, -0.06, 0.0), (0.34, 0.06, 0.15), 1)],
                    [mat_flat("scab", C(60, 30, 20)), GOLD], c.body)
def goblet(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_goblet", [((-0.03, -0.03, -0.72), (0.03, 0.03, -0.6), 0), ((-0.1, -0.1, -0.6), (0.1, 0.1, -0.42), 0),
                                         ((-0.08, -0.08, -0.44), (0.08, 0.08, -0.43), 1)], [GOLD, mat_flat("winec", C(150, 20, 40))], a, (0, -0.1, 0))

def noble(name, outfit, kcol, hair, tag=None, pos=(0, 0, 0), hat=True, sabre=True, **k):
    c = make_char(name, outfit, pos, 0, hair=hair, eye=C(70, 90, 120), bald=True, tag=tag, tag_z=3.25 if hat else 2.6, **k)
    tuft(c, hair); mustache(c, hair); kontusz(c, kcol)
    if hat:
        kolpak(c, random.choice([C(240, 240, 240), C(30, 30, 30), C(200, 60, 60)]))
    if sabre:
        karabela(c)
    return c
def sarmata(pos=(0, 0, 0), name="Sarmata", **k):        # the hung-over one
    return noble(name, "kontusz_red", C(170, 30, 40), C(90, 60, 36), tag="Sarmata", pos=pos, **k)
def szlachcic(pos=(0, 0, 0), name="Szlachcic", **k):    # the friend he talks to (another nobleman)
    return noble(name, "kontusz_blue", C(40, 70, 150), C(150, 110, 60), tag="Szlachcic", pos=pos, **k)
def wojciech(pos=(0, 0, 0), **k):
    return noble("Wojciech", "kontusz_green", C(40, 110, 70), C(40, 30, 24), tag="Wojciech", pos=pos, **k)
def jan(pos=(0, 0, 0), **k):
    return noble("Jan", "kontusz_purple", C(110, 40, 110), C(200, 160, 90), tag="Jan", pos=pos, **k)
def guest(i, pos=(0, 0, 0), **k):
    o, col = random.choice([("kontusz_brown", C(120, 80, 50)), ("kontusz_green", C(40, 110, 70)), ("kontusz_purple", C(110, 40, 110))])
    return noble(f"Gosc{i}", o, col, random.choice([C(90, 60, 36), C(40, 30, 24), C(160, 160, 160)]), pos=pos, **k)
def krasicki(pos=(0, 0, 0)):
    c = make_char("Krasicki", "bishop", pos, 0, hair=C(236, 236, 230), eye=C(70, 90, 120), tag="Krasicki", tag_z=2.8)
    long_skirt(c, C(120, 30, 110))
    mesh_obj("zucchetto", [((-0.2, -0.2, 0.48), (0.2, 0.2, 0.56))], mat_flat("zuc", C(170, 20, 60)), c.head)
    mesh_obj("cross", [((-0.03, -0.14, 0.25), (0.03, -0.13, 0.6)), ((-0.12, -0.14, 0.45), (0.12, -0.13, 0.5))], GOLD, c.body)
    mesh_obj("quill", [((-0.02, -0.02, -0.35), (0.02, 0.02, 0.25))], WHITE, c.armR, (0, -0.12, -0.62))
    return c
def servant_f(i, pos=(0, 0, 0)):
    c = make_char(f"Sluga{i}", "servant", pos, 0, hair=C(60, 40, 26))
    mesh_obj(f"Sluga{i}_apron", [((-0.27, -0.16, -0.35), (0.27, -0.13, 0.45))], WHITE, c.body); return c

def stars(c, f0, f1):
    """dizzy stars circling the hangover head"""
    piv = link(bpy.data.objects.new(c.name + "_stars", None)); piv.parent = c.root; piv.location = (0, 0, 2.3)
    rotz(piv, [(f0, 0), (f1, 0.25 * (f1 - f0))])
    m = mat_flat("star", C(255, 230, 90), emit=4)
    for i in range(4):
        a = i / 4 * 2 * math.pi
        mesh_obj(f"{c.name}_st{i}", [((-0.06, -0.02, -0.06), (0.06, 0.02, 0.06))], m, piv, (0.45 * math.cos(a), 0.45 * math.sin(a), 0))
    return piv

def drink(c, f, dur=10, arm="R"):
    a = c.armR if arm == "R" else c.armL
    arm_fwd(a, [(f, 0.3), (f + dur // 2, 2.2), (f + dur, 2.2), (f + dur + 6, 0.5)])
    ky(a, f, 0); ky(a, f + dur // 2, 0.5 if arm == "R" else -0.5); ky(a, f + dur + 6, 0)
    kx(c.head, f + dur // 2, 0); kx(c.head, f + dur // 2 + 3, -0.35); kx(c.head, f + dur + 4, 0)

def sway(c, f0, f1, amp=0.12, period=24):
    f, s = f0, 1
    while f < f1:
        ky(c.root, f, amp * s); f += period // 2; s = -s
    ky(c.root, f1, 0)

# ===================================================================== sets
def dworek(ox=0, oy=8, mode="dawn"):
    light_preset(mode)
    ground("grass", GRASS, 70, ox, oy - 8, -0.01)
    mesh_obj("dw_walls", [{"lo": (ox - 7, oy, 0), "hi": (ox + 7, oy + 7, 3.6), "tile": 1}], WHITEWALL)
    mesh_obj("dw_roof", [{"lo": (ox - 7.6 + i * 0.25, oy - 0.6 + i * 0.55, 3.6 + i * 0.55), "hi": (ox + 7.6 - i * 0.25, oy + 7.6 - i * 0.55, 4.15 + i * 0.55), "tile": 1} for i in range(7)], SHINGLE)
    mesh_obj("porch", [{"lo": (ox - 2.4, oy - 2.4, 3.3), "hi": (ox + 2.4, oy + 0.2, 3.6), "tile": 1}] +
             [{"lo": (ox - 2.4 + i * 0.4, oy - 2.4, 3.6 + i * 0.35), "hi": (ox + 2.4 - i * 0.4, oy - 2.2, 3.95 + i * 0.35), "tile": 1} for i in range(5)], WHITEWALL)
    mesh_obj("columns", [((ox + x - 0.18, oy - 2.2, 0), (ox + x + 0.18, oy - 1.84, 3.3)) for x in (-2.0, -0.7, 0.7, 2.0)], mat_flat("colw", C(246, 244, 236)))
    mesh_obj("dw_door", [((ox - 0.6, oy - 0.05, 0), (ox + 0.6, oy, 2.3))], mat_flat("doorw", C(90, 60, 36)))
    for wx in (-5, -3.5, 3.5, 5):
        mesh_obj("dw_win", [((ox + wx - 0.5, oy - 0.05, 1.0), (ox + wx + 0.5, oy, 2.4))], GLASS_DARK)
        mesh_obj("dw_shut", [((ox + wx - 0.85, oy - 0.07, 1.0), (ox + wx - 0.5, oy - 0.02, 2.4)), ((ox + wx + 0.5, oy - 0.07, 1.0), (ox + wx + 0.85, oy - 0.02, 2.4))], mat_flat("shut", C(40, 90, 60)))
    ring_trees(ox, oy, 14, 40, 60, keep_out=lambda x, y: y < oy and abs(x - ox) < 12)
    mesh_obj("bench", [((ox - 1.4, oy - 4.2, 0.45), (ox + 1.4, oy - 3.7, 0.55)), ((ox - 1.3, oy - 4.1, 0), (ox - 1.1, oy - 3.8, 0.45)), ((ox + 1.1, oy - 4.1, 0), (ox + 1.3, oy - 3.8, 0.45))], WOOD)
    flowers(30, (ox - 8, ox + 8, oy - 8, oy - 3))

def hall(ox=0, oy=0, lit=True):
    room(ox, oy, 14, 10, 4.8, PLANK, PLANK, back_window=False, lights=False)
    mesh_obj("beams", [((ox - 7, oy + y - 0.15, 4.4), (ox + 7, oy + y + 0.15, 4.7)) for y in (-3, 0, 3)], WOOD)
    # long table with a white cloth and food
    mesh_obj("tbl", [((ox - 4, oy + 0.6, 0.8), (ox + 4, oy + 2.2, 0.9)), ((ox - 3.9, oy + 0.7, 0), (ox - 3.7, oy + 2.1, 0.8)), ((ox + 3.7, oy + 0.7, 0), (ox + 3.9, oy + 2.1, 0.8))], WOOD)
    mesh_obj("tcloth", [((ox - 4.1, oy + 0.5, 0.9), (ox + 4.1, oy + 2.3, 0.96))], CLOTH)
    food = [((ox - 0.5, oy + 1.1, 0.96), (ox + 0.5, oy + 1.7, 1.4), 0), ((ox - 0.6, oy + 1.0, 0.96), (ox + 0.6, oy + 1.8, 1.02), 1)]
    for x in np.arange(ox - 3.4, ox + 3.5, 1.1):
        food.append(((x - 0.1, oy + 0.8, 0.96), (x + 0.1, oy + 1.0, 1.26), 2)); food.append(((x + 0.2, oy + 1.8, 0.96), (x + 0.45, oy + 2.0, 1.08), 3))
    mesh_obj("food", food, [mat_flat("roast", C(150, 80, 40)), WHITE, GOLD, mat_flat("bread", C(200, 150, 90))])
    mesh_obj("benches", [((ox - 4, oy + 2.5, 0.45), (ox + 4, oy + 3.0, 0.55)), ((ox - 4, oy - 0.2, 0.45), (ox + 4, oy + 0.3, 0.55))], WOOD)
    # ancestor portraits, the king's portrait, antlers, barrels, candles
    for i, x in enumerate((ox - 5, ox - 2.6, ox + 2.6, ox + 5)):
        mesh_obj(f"anc{i}", [((x - 0.6, oy + 4.9, 1.8), (x + 0.6, oy + 5.0, 3.4), 0), ((x - 0.45, oy + 4.88, 1.95), (x + 0.45, oy + 4.9, 3.25), 1)],
                 [GILT, mat_flat(f"ancp{i}", random.choice([C(120, 40, 40), C(60, 50, 40), C(40, 60, 90)]))])
    mesh_obj("kingp", [((ox - 0.8, oy + 4.9, 2.2), (ox + 0.8, oy + 5.0, 4.2), 0), ((ox - 0.65, oy + 4.88, 2.35), (ox + 0.65, oy + 4.9, 4.05), 1),
                       ((ox - 0.25, oy + 4.86, 3.6), (ox + 0.25, oy + 4.87, 3.85), 2)],
             [GILT, mat_flat("kingcanvas", C(150, 30, 50)), GOLD])
    text3d("krol", "KRÓL", (ox, oy + 4.85, 2.6), 0.22, mat_flat("ink", C(240, 220, 160)), rot=(math.pi / 2, 0, 0))
    mesh_obj("antlers", [((ox + dx - 0.04, oy + 4.9, 3.9), (ox + dx + 0.04, oy + 4.95, 4.3)) for dx in (-0.3, -0.15, 0.15, 0.3)], mat_flat("antler", C(220, 200, 170)))
    mesh_obj("barrels", [((ox + 5.2 + 0.0, oy + 3.6 - i * 1.1, 0), (ox + 6.2, oy + 4.5 - i * 1.1, 1.0)) for i in range(3)], mat_flat("barrel", C(130, 84, 46)))
    mesh_obj("candles", [((x - 0.05, oy + 1.4, 0.96), (x + 0.05, oy + 1.5, 1.3)) for x in np.arange(ox - 3.0, ox + 3.1, 2.0)], CANDLE)
    if lit:
        for x in (ox - 3, ox, ox + 3):
            point((x, oy + 1.4, 2.2), 140, (1, 0.7, 0.4), 0.6)
        point((ox, oy - 3.5, 3.5), 140, (1, 0.8, 0.6), 1.5)

def seat_row(names_fns, y, xs, facing_y, start_seated=True):
    out = []
    for fn, x in zip(names_fns, xs):
        c = fn(); place(c, (x, y), (x, facing_y)); c.facing = c.root.rotation_euler.z
        if start_seated:
            seated(c)
        idle(c, 1, N); out.append(c)
    return out

# ===================================================================== shots
def shot1():   # title: a Polish manor house
    dworek()
    s = sarmata(); place(s, (-0.6, 3.8), (-0.6, -10)); idle(s, 1, N)
    cam([(1, (4, -10, 3.4), (0, 6, 3.0)), (N, (2.5, -7, 2.6), (0, 6, 2.4))])

def shot2():   # a hung-over sarmata tells another nobleman about yesterday's party
    dworek()
    s = sarmata(); z = szlachcic()
    place(s, (-0.95, 4.0), (0.95, 4.0)); place(z, (0.95, 4.0), (-0.95, 4.0))
    for c in (s, z):
        seated(c); idle(c, 1, N)
    arm_fwd(s.armL, [(1, 2.3)]); ky(s.armL, 1, -0.45)               # hand to his aching head
    stars(s, 1, N)
    nod_talk(s, 10, N, speed=8)
    thought(s, round(N * 0.55), "heart", z=3.6) if False else None
    cam([(1, (0.0, -0.8, 2.0), (0.0, 4.0, 1.7)), (N, (0.0, -0.2, 2.0), (0.0, 4.0, 1.7))])

def shot3():   # dinner is served; the nobles get drunk fast, almost unconscious
    hall()
    back = seat_row([sarmata, szlachcic, wojciech, jan] + [lambda i=i: guest(i) for i in range(2)], 2.75, [-3.0, -1.8, -0.6, 0.6, 1.8, 3.0], -10)
    for i, sv in enumerate((servant_f(0), servant_f(1))):
        x0 = -6.0 + i * 0.8
        sv.root.location = (x0, -1.4, 0)
        mesh_obj(f"platter{i}", [((-0.35, -0.55, -0.7), (0.35, -0.1, -0.64), 0), ((-0.2, -0.45, -0.64), (0.2, -0.2, -0.45), 1)], [GOLD, mat_flat("roast2", C(150, 80, 40))], sv.armR)
        arm_fwd(sv.armR, [(1, 1.2)])
        move(sv, [(1, (x0, -1.4)), (PF(1) - 4, (x0 + 4.5, -0.3))], period=14)
        face(sv, PF(1) - 2, (x0 + 4.5, 2.0), turn=4)
    for c in back:
        goblet(c)
        f = PF(1) + random.randint(0, 8)
        while f < N - 16:
            drink(c, f); f += 22 + random.randint(0, 6)
        sway(c, PF(1) + 10, N, amp=0.15)
    sleepy_one = back[4]
    kx(sleepy_one.head, N - 30, 0); kx(sleepy_one.head, N - 22, 0.9)          # head drops on the table
    cuts([(0, (-3.2, -3.4, 2.0), (-2.5, 0.8, 1.4), (-2.6, -3.2, 2.0), (-1.0, 0.8, 1.4)),
          (1, (0.0, -3.8, 2.6), (0.0, 2.4, 1.5), (0.0, -3.2, 2.4), (0.0, 2.4, 1.5))])

def shot4():   # drunk, they start debating politics, the state of the country, future conquests
    hall()
    mesh_obj("mapa", [((-2.6, 4.9, 1.4), (-1.2, 4.95, 2.6), 0)], mat_tex("mapc", 8, 8, None, 0.05, lambda x, y: C(220, 200, 150) if (x * y) % 5 else C(170, 60, 50)))
    text3d("mapt", "MAPA", (-1.9, 4.85, 2.75), 0.2, mat_flat("ink2", C(60, 40, 20)), rot=(math.pi / 2, 0, 0))
    nob = [sarmata(), szlachcic(), wojciech(), jan(), guest(0)]
    pos = [(-2.4, 3.0), (-0.6, 3.2), (0.8, 3.0), (2.4, 3.2), (-3.6, 3.4)]
    for c, p in zip(nob, pos):
        place(c, p, (0, 3.6 - 6)); idle(c, 1, N); sway(c, 1, N, amp=0.08, period=30)
    for i, c in enumerate(nob):
        f0 = PF(1) + i * 5
        point_at(c, f0, (-1.9, 4.9) if i % 2 == 0 else (0, 2.0))                    # pointing at the map / at each other
        nod_talk(c, f0 + 6, N, speed=7)
    w = nob[2]
    karabela(w, in_hand=True); hide(bpy.data.objects["Wojciech_scabbard"], [(1, False)])
    arm_fwd(w.armR, [(PF(2) - 2, 0.3), (PF(2) + 4, 2.7)])                         # raises his sabre: conquests!
    exclaim(w, PF(2), "!", (1, 0.3, 0.3), z=3.5)
    cuts([(0, (0.0, -2.2, 2.3), (0.0, 3.2, 1.9), (0.0, -1.8, 2.3), (0.0, 3.2, 1.9)),
          (1, (-3.0, -1.2, 2.2), (-1.0, 3.6, 2.0), (-2.6, -0.9, 2.2), (-1.0, 3.6, 2.0)),
          (2, (2.6, -0.8, 1.6), (0.8, 3.0, 2.2), (2.4, -0.6, 1.6), (0.8, 3.0, 2.3))])

def shot5():   # Wojciech, Jan and one of the sarmatians start a fight about the king
    hall()
    w, j, g = wojciech(), jan(), guest(5)
    place(w, (-1.0, -1.0), (1.0, -0.6)); place(j, (1.0, -0.6), (-1.0, -1.0)); place(g, (0.0, -2.2), (0.0, -0.8))
    for c in (w, j, g):
        idle(c, 1, N)
    exclaim(w, PF(0) + 8, "!", (1, 0.3, 0.3), z=3.5); exclaim(j, PF(0) + 12, "!", (1, 0.3, 0.3), z=3.5)
    fight = PF(1)
    for c in (w, j, g):
        f, s = fight + random.randint(0, 4), 1
        while f < N:
            a = c.armR if s > 0 else c.armL
            arm_fwd(a, [(f, 0.4), (f + 3, 1.6), (f + 6, 0.4)]); f += 6; s = -s     # punches forward, at the one they face
    face(g, fight + 10, (1.0, -0.6), turn=4)
    dust = [mesh_obj(f"bdust{i}", [((-0.5, -0.5, -0.4), (0.5, 0.5, 0.4))], mat_emit("bd", (0.85, 0.8, 0.7), 0.6, alpha=0.18), None,
                     (random.uniform(-1.6, 1.6), random.uniform(-0.6, 0.6), random.uniform(0.1, 0.5))) for i in range(6)]
    for d in dust:
        d.scale = (0, 0, 0); d.keyframe_insert("scale", frame=1); d.keyframe_insert("scale", frame=fight)
        d.scale = (0.9, 0.9, 0.6); d.keyframe_insert("scale", frame=fight + 12)
    stool = mesh_obj("stool", [((-0.3, -0.3, 0), (0.3, 0.3, 0.5))], WOOD, None, (2.4, -1.4, 0))
    locs(stool, [(fight + 6, (2.4, -1.4, 0)), (fight + 18, (-1.8, 0.6, 2.4)), (fight + 30, (-3.6, 2.0, 0))])
    rotx(stool, [(fight + 6, 0), (fight + 30, 6)])
    cuts([(0, (0.0, -6.0, 2.4), (0.0, -1.0, 1.7), (0.0, -5.4, 2.4), (0.0, -1.0, 1.7)),
          (1, (2.6, -4.6, 1.9), (0.0, -1.2, 1.6), (2.2, -4.2, 1.9), (0.0, -1.2, 1.6))])

def shot6():   # the friend tries to moralise; the other says he must have a drink
    dworek()
    s = sarmata(); z = szlachcic()
    place(s, (-0.95, 4.0), (0.95, 4.0)); place(z, (0.95, 4.0), (-0.95, 4.0))
    for c in (s, z):
        seated(c); idle(c, 1, N)
    stars(s, 1, N)
    arm_fwd(s.armL, [(1, 2.3)]); ky(s.armL, 1, -0.45)
    mor = PF(1)
    arm_fwd(z.armR, [(mor, 0), (mor + 6, 2.6)])                    # finger raised: a moral lesson
    nod_talk(z, mor + 4, PF(2))
    jug = mesh_obj("dzban", [((-0.12, -0.12, 0), (0.12, 0.12, 0.35), 0), ((-0.08, -0.08, 0.35), (0.08, 0.08, 0.45), 0)], [mat_flat("jugc", C(150, 100, 60))], None, (-1.5, 3.7, 0.55))
    dr = PF(2) + 6
    arm_fwd(z.armR, [(dr - 4, 2.6), (dr + 2, 0.3)])
    jg = mesh_obj("dzban2", [((-0.12, -0.12, -0.2), (0.12, 0.12, 0.15))], mat_flat("jugc", C(150, 100, 60)), s.armR, (0, -0.15, -0.65))
    hide(jug, [(1, False), (dr, True)]); hide(jg, [(1, True), (dr, False)])
    drink(s, dr + 2, dur=16)
    exclaim(z, dr + 10, "?!", (1, 0.85, 0.3), z=3.4)
    cuts([(0, (0.0, -0.8, 2.0), (0.0, 4.0, 1.7), (0.0, -0.4, 2.0), (0.0, 4.0, 1.7)),
          (1, (1.8, 0.6, 2.0), (0.6, 4.0, 1.9), (1.6, 0.9, 2.0), (0.6, 4.0, 1.9)),
          (2, (-1.8, 0.6, 2.0), (-0.6, 4.0, 1.8), (-1.6, 0.9, 2.0), (-0.6, 4.0, 1.8))])

def shot7():   # Krasicki mocks Sarmatian customs
    room(0, 0, 10, 8, 4.5, WALLGREEN, PLANK)
    bookshelf(-2.8, 3.4, 3)
    desk(0, 1.2, papers="SATYRY")
    k = krasicki(); place(k, (0, 2.3), (0, -10)); seated(k); idle(k, 1, N)
    f, s = 1, 1
    while f < N:
        arm_fwd(k.armR, [(f, 1.0 + 0.1 * s)]); f += 5; s = -s
    laugh(k, round(N * 0.4), N)
    cam([(1, (0.4, -1.6, 2.1), (0, 1.8, 1.7)), (N, (0.3, -1.2, 2.0), (0, 1.8, 1.7))])

def shot8():   # caricature: the nobleman who only wants to drink and quarrel
    hall()
    s = sarmata(); place(s, (0, 1.0), (0, -10)); idle(s, 1, N); goblet(s)
    grow = PF(0) + 10
    for ob, sc in ((s.head, 1.7),):
        ob.scale = (1, 1, 1); ob.keyframe_insert("scale", frame=1); ob.keyframe_insert("scale", frame=grow)
        ob.scale = (sc,) * 3; ob.keyframe_insert("scale", frame=grow + 8)
    float_text("karykatura", "KARYKATURA", (0, 0.4, 4.2), 0.42, (1, 0.85, 0.3), grow)
    f = PF(2)
    drink(s, f, dur=10)
    for i, x in enumerate((-2.2, 2.2)):
        c = guest(10 + i); place(c, (x, 1.6), (0, 1.0)); idle(c, 1, N); goblet(c)
        point_at(c, PF(2) + 10 + i * 4, (0, 1.0)); nod_talk(c, PF(2) + 14, N, speed=6)
    arm_fwd(s.armL, [(PF(2) + 16, 0), (PF(2) + 22, 2.6)]); exclaim(s, PF(2) + 18, "!!", (1, 0.3, 0.3), z=4.0)
    cuts([(0, (0.3, -2.4, 2.4), (0, 1.0, 2.4), (0.3, -2.0, 2.6), (0, 1.0, 2.6)),
          (2, (0, -4.6, 2.6), (0, 1.4, 2.0), (0, -6.0, 3.6), (0, 1.4, 1.8))])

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
