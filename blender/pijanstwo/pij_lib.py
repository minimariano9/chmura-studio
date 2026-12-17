"""'Pijaństwo' (Krasicki) - Chmura Studio edition (Dec 2026).
Kit: the whole przedwiosnie7 chain (vendored in ../kit) + new sets for this video:
a grand Sarmatian manor (dusk / morning), a feast hall (sala biesiadna), the morning porch, Bishop Krasicki's library.
Loaded by pij_shots.py (exec)."""
exec(open(os.path.join(KIT, "przedwiosnie7", "p7_lib.py"), encoding="utf-8").read())

# ===================================================================== cast
TAG_COL.update({"Sarmata": (1.0, 0.5, 0.28), "Szlachcic": (0.35, 0.85, 1.0), "Wojciech": (0.45, 1.0, 0.45),
                "Jan": (0.85, 0.55, 1.0), "Krasicki": (1.0, 0.85, 0.3)})
OUTFITS.update({
    "zup_red":    dict(main=C(236, 200, 80), sleeve=C(170, 30, 40), pants=C(170, 30, 40), boots=C(200, 150, 40)),
    "zup_blue":   dict(main=C(236, 230, 210), sleeve=C(40, 70, 150), pants=C(40, 70, 150), boots=C(200, 150, 40)),
    "zup_green":  dict(main=C(236, 200, 80), sleeve=C(40, 110, 70), pants=C(40, 110, 70), boots=C(30, 24, 20)),
    "zup_purple": dict(main=C(236, 230, 210), sleeve=C(110, 40, 110), pants=C(110, 40, 110), boots=C(200, 150, 40)),
    "zup_brown":  dict(main=C(236, 200, 80), sleeve=C(120, 80, 50), pants=C(120, 80, 50), boots=C(30, 24, 20)),
    "zup_teal":   dict(main=C(240, 236, 220), sleeve=C(30, 110, 120), pants=C(30, 110, 120), boots=C(150, 30, 30)),
    "bishop2":    dict(main=C(120, 30, 110), sleeve=C(120, 30, 110), pants=C(120, 30, 110), boots=C(20, 20, 20)),
    "servant2":   dict(main=C(70, 60, 50), sleeve=C(236, 232, 222), pants=C(60, 50, 40), boots=C(30, 24, 20)),
})
FUR2 = mat_tex("fur2", 8, 8, None, 0.2, lambda x, y: C(96, 68, 42) if (x + y) % 3 else C(70, 50, 30))
SASH2 = mat_tex("sash2", 8, 8, None, 0.03, lambda x, y: [C(230, 190, 60), C(170, 30, 40), C(230, 190, 60), C(40, 90, 60)][y % 4])
WINE = mat_flat("wine2", C(120, 14, 34))

def kontusz2(c, col):
    m = mat_flat(c.name + "_kont", col)
    mesh_obj(c.name + "_kontusz", [((-0.29, -0.16, 0.12), (-0.05, 0.16, 0.8)), ((0.05, -0.16, 0.12), (0.29, 0.16, 0.8)),
                                   ((-0.29, -0.02, 0.12), (0.29, 0.16, 0.8))], m, c.root)
    mesh_obj(c.name + "_kont_top", [((-0.27, -0.14, 0.0), (-0.07, 0.14, 0.76)), ((0.07, -0.14, 0.0), (0.27, 0.14, 0.76)),
                                    ((-0.27, 0.0, 0.0), (0.27, 0.14, 0.76))], m, c.body)
    mesh_obj(c.name + "_pas", [((-0.3, -0.17, 0.05), (0.3, 0.17, 0.2))], SASH2, c.body)

def kolpak2(c, feather):
    mesh_obj(c.name + "_kolpak", [((-0.3, -0.3, 0.46), (0.3, 0.3, 0.62), 0), ((-0.24, -0.24, 0.62), (0.24, 0.24, 0.8), 1),
                                  ((-0.05, -0.32, 0.6), (0.05, -0.29, 0.7), 2), ((0.07, -0.29, 0.62), (0.13, -0.23, 1.15), 3)],
             [FUR2, mat_flat(c.name + "_kc", C(170, 30, 40)), mat_flat("jewelk2", C(120, 220, 255), emit=2), mat_flat(c.name + "_feather", feather)], c.head)

def blush(c):
    """red drunk cheeks + red nose on the face (head front is -Y)"""
    mesh_obj(c.name + "_blush", [((-0.22, -0.258, 0.13), (-0.11, -0.251, 0.2)), ((0.11, -0.258, 0.13), (0.22, -0.251, 0.2)),
                                 ((-0.04, -0.27, 0.18), (0.04, -0.25, 0.25))], mat_flat("blushc", C(220, 70, 70)), c.head)

def scabbard(c):
    return mesh_obj(c.name + "_scabbard", [((0.28, -0.05, -0.75), (0.33, 0.05, 0.1), 0), ((0.27, -0.06, 0.0), (0.34, 0.06, 0.15), 1)],
                    [mat_flat("scab", C(60, 30, 20)), GOLD], c.body)

def sabre_in_hand(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_karabela", [((-0.03, -0.12, -0.04), (0.03, 0.08, 0.04), 1)] +
                    [((-0.025, -0.12 - 0.12 * i, -0.04 + 0.008 * i * i), (0.025, -0.0 - 0.12 * i, 0.02 + 0.008 * i * i), 0) for i in range(7)],
                    [STEEL, GOLD], a, (0, -0.02, -0.62))

def goblet2(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_goblet", [((-0.03, -0.03, -0.72), (0.03, 0.03, -0.6), 0), ((-0.1, -0.1, -0.6), (0.1, 0.1, -0.42), 0),
                                         ((-0.08, -0.08, -0.44), (0.08, 0.08, -0.43), 1)], [GOLD, WINE], a, (0, -0.12, 0))

def jug_in_hand(c, arm="R"):
    a = c.armR if arm == "R" else c.armL
    return mesh_obj(c.name + "_jug", [((-0.13, -0.13, -0.95), (0.13, 0.13, -0.6), 0), ((-0.09, -0.09, -0.6), (0.09, 0.09, -0.5), 0),
                                      ((0.13, -0.03, -0.85), (0.18, 0.03, -0.65), 0)], [mat_flat("jugc", C(150, 100, 60))], a, (0, -0.12, 0))

def noble2(name, outfit, kcol, hair, tag=None, feather=C(240, 240, 240), hat=True, sleepy=False, drunk=False, scale=1.0):
    c = make_char(name, outfit, (0, 0, 0), 0, hair=hair, eye=C(70, 90, 120), bald=True, sleepy=sleepy, tag=tag,
                  tag_z=3.25 if hat else 2.6)
    mesh_obj(c.name + "_tuft", [((-0.18, -0.24, 0.48), (0.18, 0.15, 0.56)), ((-0.12, -0.27, 0.36), (0.12, -0.2, 0.52))], mat_flat(c.name + "_tc", hair), c.head)
    mustache(c, hair); kontusz2(c, kcol)
    if hat:
        kolpak2(c, feather)
    scabbard(c)
    if drunk:
        blush(c)
    if scale != 1.0:
        c.root.scale = (scale,) * 3
    return c

def sarmata(name="Sarmata", **k):        # the hung-over storyteller
    return noble2(name, "zup_red", C(170, 30, 40), C(90, 60, 36), tag="Sarmata", feather=C(240, 240, 240), **k)
def szlachcic(name="Szlachcic", **k):    # his friend
    return noble2(name, "zup_blue", C(40, 70, 150), C(150, 110, 60), tag="Szlachcic", feather=C(30, 30, 30), **k)
def wojciech(**k):
    return noble2("Wojciech", "zup_green", C(40, 110, 70), C(40, 30, 24), tag="Wojciech", feather=C(200, 60, 60), **k)
def jan(**k):
    return noble2("Jan", "zup_purple", C(110, 40, 110), C(200, 160, 90), tag="Jan", feather=C(240, 240, 240), **k)
_GUESTS = [("zup_brown", C(120, 80, 50)), ("zup_teal", C(30, 110, 120)), ("zup_green", C(40, 110, 70)), ("zup_purple", C(110, 40, 110)), ("zup_blue", C(40, 70, 150))]
def szl(i, **k):
    o, col = _GUESTS[i % len(_GUESTS)]
    return noble2(f"Szl{i}", o, col, [C(90, 60, 36), C(40, 30, 24), C(160, 160, 160), C(200, 160, 90)][i % 4],
                  feather=[C(240, 240, 240), C(30, 30, 30), C(200, 60, 60)][i % 3], **k)
def krasicki2():
    c = make_char("Krasicki", "bishop2", (0, 0, 0), 0, hair=C(236, 236, 230), eye=C(70, 90, 120), tag="Krasicki", tag_z=2.9)
    long_skirt(c, C(120, 30, 110))
    mesh_obj("zucchetto", [((-0.2, -0.2, 0.48), (0.2, 0.2, 0.56))], mat_flat("zuc", C(170, 20, 60)), c.head)
    mesh_obj("pcross", [((-0.03, -0.14, 0.25), (0.03, -0.13, 0.6)), ((-0.12, -0.14, 0.45), (0.12, -0.13, 0.5))], GOLD, c.body)
    mesh_obj("mozetta", [((-0.29, -0.15, 0.5), (0.29, 0.15, 0.78))], mat_flat("mozc", C(150, 20, 60)), c.body)
    return c
def servant(i):
    c = make_char(f"Sluga{i}", "servant2", (0, 0, 0), 0, hair=[C(60, 40, 26), C(150, 110, 60)][i % 2])
    mesh_obj(f"Sluga{i}_apron", [((-0.27, -0.16, -0.35), (0.27, -0.13, 0.45))], WHITE, c.body)
    return c

# ===================================================================== acting
def drink2(c, f, dur=10, arm="R"):
    a = c.armR if arm == "R" else c.armL
    arm_fwd(a, [(f, 0.3), (f + dur // 2, 1.9), (f + dur, 1.9), (f + dur + 6, 0.5)])
    ky(a, f, 0); ky(a, f + dur // 2, -0.4 if arm == "R" else 0.4); ky(a, f + dur + 6, 0)
    kx(c.head, f + dur // 2, 0); kx(c.head, f + dur // 2 + 3, -0.35); kx(c.head, f + dur + 4, 0)

def drink_loop(c, f0, f1, every=24, arm="R"):
    f = f0
    while f < f1 - 14:
        drink2(c, f, arm=arm); f += every + random.randint(0, 6)

def sway2(c, f0, f1, amp=0.12, period=24):
    f, s = f0, 1
    while f < f1:
        ky(c.root, f, amp * s); f += period // 2; s = -s
    ky(c.root, f1, 0)

def stars2(c, f0, f1, z=2.35):
    piv = link(bpy.data.objects.new(c.name + "_stars", None)); piv.parent = c.root; piv.location = (0, 0, z)
    rotz(piv, [(f0, 0), (f1, 0.22 * (f1 - f0))])
    m = mat_flat("star2", C(255, 230, 90), emit=4)
    for i in range(5):
        a = i / 5 * 2 * math.pi
        mesh_obj(f"{c.name}_st{i}", [((-0.06, -0.02, -0.06), (0.06, 0.02, 0.06))], m, piv, (0.45 * math.cos(a), 0.45 * math.sin(a), 0.05 * (i % 2)))
    return piv

def hand_to_head(c, f, arm="L"):
    a = c.armL if arm == "L" else c.armR
    arm_fwd(a, [(f, 0.0), (f + 6, 2.35)]); ky(a, f + 6, -0.45 if arm == "L" else 0.45)

def punches(c, f0, f1, every=6):
    f, s = f0, 1
    while f < f1 - 6:
        a = c.armR if s > 0 else c.armL
        arm_fwd(a, [(f, 0.4), (f + 3, 1.6), (f + 6, 0.4)]); f += every; s = -s

def cheer(c, f0, f1, speed=8):
    arm_fwd(c.armR, [(f0, 0.0), (f0 + 5, 2.8)]); arm_fwd(c.armL, [(f0, 0.0), (f0 + 5, 2.6)])
    f, s = f0 + 5, 1
    while f < f1:
        klz(c.root, f, c.root.location.z + (0.12 if s > 0 else 0)); f += speed; s = -s

def zzz(name, loc, f0, f1, cam_xy):
    for k in range(3):
        title_text(f"{name}{k}", "z" if k < 2 else "Z", (loc[0] + 0.25 * k, loc[1], loc[2] + 0.35 * k), 0.22 + 0.08 * k, (0.8, 0.9, 1.0), f0 + k * 8, cam_xy, f1)

# ===================================================================== pixel pictures
def px_img(name, rows, pal):
    return image(name, [[pal[ch] for ch in r] for r in rows])

PORTRAIT_PAL = {".": C(40, 30, 26), "s": C(226, 178, 140), "m": C(60, 40, 26), "f": C(96, 68, 42), "r": C(170, 30, 40),
                "g": C(236, 200, 80), "w": C(240, 240, 240), "b": C(40, 70, 150), "e": C(20, 20, 30), "k": C(240, 200, 60),
                "R": C(150, 20, 40), "W": C(250, 250, 250), "n": C(30, 110, 70), "p": C(110, 40, 110)}
def ancestor_img(i):
    body = "rbnp"[i % 4]
    rows = ["...ff...", "..ffff..", "..ssss..", "..eses..", "..ssss..", ".mmmmmm.", "..ssss..", "." + body * 6 + ".",
            body * 2 + "gg" * 1 + body * 4, body * 3 + "g" + body * 4, body * 8, body * 8]
    rows = [r[:8].ljust(8, ".") for r in rows]
    return px_img(f"anc_img{i}", rows, PORTRAIT_PAL)
def king_img():
    rows = ["..k.k.k..", "..kkkkk..", "..sssss..", "..esese..", "..sssss..", "..mmmmm..", "RRRssssRR", "RWRRgRRWR",
            "RWRRgRRWR", "RRRRgRRRR", "RWRRRRRWR", "RRRRRRRRR"]
    return px_img("king_img", rows, PORTRAIT_PAL)
def eagle_img():
    rows = ["rrrrrrrrr", "rrrrkrrrr", "rrrwwwrrr", "rwrwwwrwr", "rwwwwwwwr", "rrwwwwwrr", "rrrwwwrrr", "rrwrrrwrr", "rrrrrrrrr"]
    return px_img("eagle_img", rows, {"r": C(190, 24, 40), "w": C(245, 245, 245), "k": C(240, 200, 60)})

def framed_picture(name, img, x, y, z, w, h, rz=0.0, frame=None):
    """picture on a wall; local -Y is the visible side"""
    r = root_at(name, (x, y, z), rz)
    mesh_obj(name + "_fr", [((-w / 2 - 0.14, 0.0, -0.14), (w / 2 + 0.14, 0.08, h + 0.14))], frame or GILT, r)
    mesh_obj(name + "_cv", [((-w / 2, -0.02, 0), (w / 2, 0.0, h), 0, {"-Y": 0})], mat_img(name + "_m", img, emit=0.15), r)
    return r

KILIM = mat_tex("kilim", 16, 16, None, 0.03, lambda x, y: [C(170, 30, 40), C(230, 190, 70), C(40, 60, 110), C(236, 226, 200)][((abs(x - 8) + abs(y - 8)) // 2) % 4])
DAMASK = mat_tex("damask", 8, 8, None, 0.03, lambda x, y: C(150, 40, 36) if (x % 4 == 1 and y % 4 == 1) or (x % 4 == 3 and y % 4 == 3) else C(124, 30, 30))
PANEL = mat_tex("panel", 16, 16, None, 0.05, lambda x, y: C(70, 44, 26) if x % 8 == 0 or y % 8 == 0 else C(104, 68, 40))
OAK = mat_tex("oakfloor", 16, 16, None, 0.07, lambda x, y: C(140, 98, 58) if (x + 4 * (y // 4)) % 16 else C(96, 66, 38))
TILE_G = mat_tex("stovetile", 8, 8, None, 0.05, lambda x, y: C(230, 226, 210) if x % 8 == 0 or y % 8 == 0 else (C(40, 120, 90) if (x + y) % 4 else C(220, 190, 80)))
RUNNER = mat_tex("runner", 8, 8, None, 0.03, lambda x, y: C(170, 30, 40) if 1 < y < 6 else C(230, 190, 70))
BREAD = mat_flat("bread2", C(196, 140, 80))
ROAST = mat_tex("roastpig", 8, 8, None, 0.1, lambda x, y: C(170, 96, 44) if (x + y) % 3 else C(130, 70, 30))
APPLE = mat_flat("apple", C(200, 30, 30))
GRAPE = mat_flat("grape", C(90, 40, 110))
PLATE = mat_flat("plate2", C(236, 232, 222))

def candelabra(name, x, y, z, energy=40):
    mesh_obj(name, [((x - 0.12, y - 0.12, z), (x + 0.12, y + 0.12, z + 0.05), 0), ((x - 0.03, y - 0.03, z), (x + 0.03, y + 0.03, z + 0.45), 0),
                    ((x - 0.28, y - 0.03, z + 0.4), (x + 0.28, y + 0.03, z + 0.45), 0)] +
             [((x + dx - 0.035, y - 0.035, z + 0.45), (x + dx + 0.035, y + 0.035, z + 0.7), 1) for dx in (-0.25, 0, 0.25)] +
             [((x + dx - 0.02, y - 0.02, z + 0.7), (x + dx + 0.02, y + 0.02, z + 0.78), 2) for dx in (-0.25, 0, 0.25)],
             [GOLD, CANDLE, FIRE_Y])
    L = point((x, y, z + 0.95), energy, (1, 0.7, 0.38), 0.15)
    for f in range(1, N + 1, 4):
        L.data.energy = energy * random.uniform(0.8, 1.15); L.data.keyframe_insert("energy", frame=f)

def roast_pig(name, x, y, z, rz=0.0):
    r = root_at(name, (x, y, z), rz)
    mesh_obj(name + "_pl", [((-0.65, -0.35, 0), (0.65, 0.35, 0.04))], GOLD, r)
    mesh_obj(name + "_b", [((-0.45, -0.2, 0.04), (0.35, 0.2, 0.36)), ((0.3, -0.16, 0.08), (0.55, 0.16, 0.32)), ((-0.55, -0.05, 0.18), (-0.45, 0.05, 0.25)),
                           ((-0.35, -0.24, 0.04), (-0.25, 0.24, 0.1)), ((0.15, -0.24, 0.04), (0.25, 0.24, 0.1))], ROAST, r)
    mesh_obj(name + "_ap", [((0.55, -0.06, 0.15), (0.64, 0.06, 0.25))], APPLE, r)
    mesh_obj(name + "_green", [((-0.6, -0.33, 0.04), (0.6, -0.26, 0.08)), ((-0.6, 0.26, 0.04), (0.6, 0.33, 0.08))], mat_flat("parsley", C(60, 140, 50)), r)
    return r

def feast_table(x0, x1, y0, y1, z=0.82, seats=0):
    """long table with a white cloth, a red runner and a feast on it"""
    mesh_obj("ft_top", [((x0, y0, z - 0.1), (x1, y1, z)), ((x0 + 0.2, y0 + 0.2, 0), (x0 + 0.4, y0 + 0.4, z - 0.1)), ((x1 - 0.4, y0 + 0.2, 0), (x1 - 0.2, y0 + 0.4, z - 0.1)),
                         ((x0 + 0.2, y1 - 0.4, 0), (x0 + 0.4, y1 - 0.2, z - 0.1)), ((x1 - 0.4, y1 - 0.4, 0), (x1 - 0.2, y1 - 0.2, z - 0.1))], WOOD)
    mesh_obj("ft_cloth", [((x0 - 0.05, y0 - 0.05, z), (x1 + 0.05, y1 + 0.05, z + 0.03)), ((x0 - 0.06, y0 - 0.06, z - 0.32), (x1 + 0.06, y0 - 0.04, z + 0.03))], CLOTHW)
    mesh_obj("ft_runner", [((x0 + 0.3, (y0 + y1) / 2 - 0.22, z + 0.03), (x1 - 0.3, (y0 + y1) / 2 + 0.22, z + 0.04))], RUNNER)
    zc = z + 0.04; ym = (y0 + y1) / 2
    roast_pig("pig", (x0 + x1) / 2, ym, zc)
    food = []
    xs = np.arange(x0 + 0.7, x1 - 0.5, 1.1)
    for i, x in enumerate(xs):
        if abs(x - (x0 + x1) / 2) < 0.8:
            continue
        k = i % 4
        if k == 0:     # ham
            food += [((x - 0.3, ym - 0.2, zc), (x + 0.3, ym + 0.2, zc + 0.03), 2), ((x - 0.22, ym - 0.14, zc + 0.03), (x + 0.18, ym + 0.14, zc + 0.24), 0)]
        elif k == 1:   # bread loaves
            food += [((x - 0.25, ym - 0.12, zc), (x + 0.05, ym + 0.12, zc + 0.16), 1), ((x + 0.05, ym - 0.1, zc), (x + 0.3, ym + 0.1, zc + 0.13), 1)]
        elif k == 2:   # fruit pyramid
            food += [((x - 0.25, ym - 0.25, zc), (x + 0.25, ym + 0.25, zc + 0.05), 4)] + \
                    [((x - 0.2 + 0.13 * a, ym - 0.2 + 0.13 * b, zc + 0.05), (x - 0.09 + 0.13 * a, ym - 0.09 + 0.13 * b, zc + 0.16), 3 if (a + b) % 2 else 5) for a in range(3) for b in range(3)] + \
                    [((x - 0.06, ym - 0.06, zc + 0.16), (x + 0.06, ym + 0.06, zc + 0.27), 3)]
        else:          # sausage ring + mustard pot
            food += [((x - 0.25, ym - 0.25, zc), (x + 0.25, ym + 0.25, zc + 0.03), 2)] + \
                    [((x - 0.2 + 0.2 * math.cos(a) - 0.05, ym + 0.2 * math.sin(a) - 0.05, zc + 0.03), (x + 0.2 * math.cos(a) + 0.05 - 0.2 + 0.2, ym + 0.2 * math.sin(a) + 0.05, zc + 0.1), 6)
                     for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
        food += [((x + 0.4, ym - 0.08, zc), (x + 0.56, ym + 0.08, zc + 0.36), 7), ((x + 0.44, ym - 0.04, zc + 0.36), (x + 0.52, ym + 0.04, zc + 0.46), 7)]   # wine bottle
    mesh_obj("ft_food", food, [mat_flat("ham", C(200, 110, 100)), BREAD, GOLD, APPLE, PLATE, GRAPE, mat_flat("sausage", C(140, 60, 40)), mat_flat("bottle", C(40, 70, 40))])
    for x in np.arange(x0 + 1.6, x1 - 1.0, 3.2):
        candelabra(f"cdl{x:.1f}", x, ym + 0.05, zc)
    # place settings along the far side (where the guests sit)
    ps = []
    for x in np.arange(x0 + 0.8, x1 - 0.4, 1.2):
        ps += [((x - 0.2, y1 - 0.55, zc), (x + 0.2, y1 - 0.15, zc + 0.02), 0), ((x + 0.25, y1 - 0.45, zc), (x + 0.33, y1 - 0.37, zc + 0.22), 1),
               ((x + 0.22, y1 - 0.48, zc + 0.16), (x + 0.36, y1 - 0.34, zc + 0.26), 1)]
    mesh_obj("ft_places", ps, [PLATE, GOLD])

def feast_hall(night=True):
    """the sala biesiadna of a Sarmatian manor: beamed ceiling, panelled walls, kilims, sabres, ancestors and the king"""
    W, D, H = 18.0, 12.0, 5.4
    light_preset("interior")
    mesh_obj("fh_floor", [{"lo": (-W / 2, -D / 2 - 6, -0.3), "hi": (W / 2, D / 2, 0), "tile": 1}], OAK)
    walls = [{"lo": (-W / 2, D / 2, 0), "hi": (W / 2, D / 2 + 0.3, H), "tile": 1}, {"lo": (-W / 2 - 0.3, -D / 2 - 6, 0), "hi": (-W / 2, D / 2, H), "tile": 1},
             {"lo": (W / 2, -D / 2 - 6, 0), "hi": (W / 2 + 0.3, D / 2, H), "tile": 1}]
    mesh_obj("fh_walls", walls, DAMASK)
    mesh_obj("fh_wains", [{"lo": (-W / 2, D / 2 - 0.08, 0), "hi": (W / 2, D / 2, 1.4), "tile": 1}, {"lo": (-W / 2, -D / 2 - 6, 0), "hi": (-W / 2 + 0.08, D / 2, 1.4), "tile": 1},
                          {"lo": (W / 2 - 0.08, -D / 2 - 6, 0), "hi": (W / 2, D / 2, 1.4), "tile": 1}], PANEL)
    mesh_obj("fh_rail", [((-W / 2, D / 2 - 0.14, 1.4), (W / 2, D / 2, 1.5)), ((-W / 2, -D / 2 - 6, 1.4), (-W / 2 + 0.14, D / 2, 1.5)),
                         ((W / 2 - 0.14, -D / 2 - 6, 1.4), (W / 2, D / 2, 1.5)), ((-W / 2, D / 2 - 0.12, H - 0.35), (W / 2, D / 2, H - 0.2))], GOLD)
    mesh_obj("fh_ceil", [{"lo": (-W / 2 - 0.3, -D / 2 - 6, H), "hi": (W / 2 + 0.3, D / 2 + 0.3, H + 0.3), "tile": 1}], PLANK)
    mesh_obj("fh_beams", [((-W / 2, y - 0.18, H - 0.4), (W / 2, y + 0.18, H)) for y in np.arange(-D / 2 - 5, D / 2, 2.2)] +
             [((x - 0.2, -D / 2 - 6, H - 0.55), (x + 0.2, D / 2, H - 0.4)) for x in (-4.5, 4.5)], mat_flat("beam", C(70, 46, 28)))
    # back wall: the king in the middle, eagle above, ancestors left and right, two tall windows at the ends
    framed_picture("king", king_img(), 0, D / 2 - 0.1, 1.85, 1.7, 2.1)
    framed_picture("eagle", eagle_img(), 0, D / 2 - 0.1, 4.25, 0.7, 0.7, frame=GOLD)
    for i, x in enumerate((-4.6, -2.4, 2.4, 4.6)):
        framed_picture(f"anc{i}", ancestor_img(i), x, D / 2 - 0.1, 2.2, 1.1, 1.55)
    for wx in (-7.3, 7.3):
        mesh_obj(f"fh_win{wx}", [((wx - 0.75, D / 2 - 0.06, 1.6), (wx + 0.75, D / 2 - 0.02, 4.2))],
                 mat_emit("nightwin", (0.12, 0.18, 0.42) if night else (0.8, 0.9, 1.0), 0.9))
        mesh_obj(f"fh_lead{wx}", [((wx - 0.8, D / 2 - 0.1, z), (wx + 0.8, D / 2 - 0.05, z + 0.05)) for z in np.arange(1.6, 4.25, 0.43)] +
                 [((wx + dx - 0.025, D / 2 - 0.1, 1.6), (wx + dx + 0.025, D / 2 - 0.05, 4.2)) for dx in (-0.75, -0.25, 0.25, 0.75)], mat_flat("lead", C(40, 36, 34)))
        mesh_obj(f"fh_curt{wx}", [((wx - 1.2, D / 2 - 0.2, 1.2), (wx - 0.8, D / 2 - 0.08, 4.6)), ((wx + 0.8, D / 2 - 0.2, 1.2), (wx + 1.2, D / 2 - 0.08, 4.6)),
                                  ((wx - 1.25, D / 2 - 0.22, 4.4), (wx + 1.25, D / 2 - 0.08, 4.75))], RED)
    if night:   # the moon outside the left window
        mesh_obj("fh_moon", [((-7.0, D / 2 + 1.5, 3.4), (-6.6, D / 2 + 1.6, 3.8))], mat_emit("moon", (1.0, 0.95, 0.8), 3))
    # side walls: kilims, crossed sabres on round shields, antlers, a hunting horn
    for sx in (-1, 1):
        xw = sx * (W / 2 - 0.06)
        for k, yk in enumerate((-4.5, 1.5)):
            mesh_obj(f"kilim{sx}{k}", [((xw - 0.04 * sx - 0.02, yk - 1.3, 1.7), (xw + 0.02, yk + 1.3, 4.3))], KILIM)
        for k, yk in enumerate((-1.5, 4.3)):
            r = root_at(f"arms{sx}{k}", (xw - sx * 0.12, yk, 3.0), math.pi / 2 * sx)
            mesh_obj(f"shield{sx}{k}", [((-0.45 + 0.1 * abs(j - 4) * 0.0, 0, -0.45 + j * 0.1), (0.45, 0.08, -0.35 + j * 0.1)) for j in range(9)] +
                     [((-0.12, -0.04, -0.12), (0.12, 0.0, 0.12))], [mat_flat("shieldc", C(150, 30, 36))], r)
            sab = mesh_obj(f"sabres{sx}{k}", [((-0.04, -0.1, -0.85), (0.04, -0.06, 0.85))], STEEL, r); sab.rotation_euler.y = 0.7
            sab2 = mesh_obj(f"sabresb{sx}{k}", [((-0.04, -0.1, -0.85), (0.04, -0.06, 0.85))], STEEL, r); sab2.rotation_euler.y = -0.7
            mesh_obj(f"hilt{sx}{k}", [((-0.62, -0.12, 0.5), (-0.48, -0.06, 0.66)), ((0.48, -0.12, 0.5), (0.62, -0.06, 0.66))], GOLD, r)
        ra = root_at(f"antl{sx}", (xw - sx * 0.1, -6.8, 3.6), math.pi / 2 * sx)
        mesh_obj(f"antlers{sx}", [((-0.2, 0, -0.15), (0.2, 0.1, 0.15))] + [((dx * 0.1 - 0.03, -0.05, 0.1 + abs(dx) * 0.05), (dx * 0.1 + 0.03, 0.0, 0.5 + abs(dx) * 0.08)) for dx in (-4, -3, -2, 2, 3, 4)] +
                 [((-0.42, -0.05, 0.3), (-0.2, 0.0, 0.36)), ((0.2, -0.05, 0.3), (0.42, 0.0, 0.36))], mat_flat("antler2", C(220, 200, 170)), ra)
    # the tiled stove in the back-right corner
    sx0, sy0 = 6.9, 4.2
    mesh_obj("stove", [{"lo": (sx0 - 0.8, sy0 - 0.7, 0), "hi": (sx0 + 0.8, sy0 + 0.7, 3.2), "tile": 0.4}, {"lo": (sx0 - 0.95, sy0 - 0.85, 0), "hi": (sx0 + 0.95, sy0 + 0.85, 0.4), "tile": 0.4},
                       {"lo": (sx0 - 0.95, sy0 - 0.85, 3.2), "hi": (sx0 + 0.95, sy0 + 0.85, 3.4), "tile": 0.4}], TILE_G)
    mesh_obj("stove_crown", [((sx0 - 0.5 + 0.25 * k, sy0 - 0.75, 3.4), (sx0 - 0.4 + 0.25 * k, sy0 + 0.75, 3.7)) for k in range(5)], GOLD)
    # wine barrels with taps on the left, a servant's side table
    for k in range(3):
        bx, by = -7.6, -2.6 + k * 1.15
        mesh_obj(f"barrel{k}", [((bx - 0.5, by - 0.5, 0), (bx + 0.5, by + 0.5, 1.0), 0), ((bx - 0.52, by - 0.52, 0.15), (bx + 0.52, by + 0.52, 0.22), 1),
                                ((bx - 0.52, by - 0.52, 0.78), (bx + 0.52, by + 0.52, 0.85), 1), ((bx + 0.5, by - 0.05, 0.3), (bx + 0.65, by + 0.05, 0.4), 2)],
                 [mat_flat("barrelw", C(130, 84, 46)), IRONB, BRASS])
    mesh_obj("barrel_top", [((-7.9, -1.5, 1.0), (-7.1, -0.7, 1.9), 0), ((-7.92, -1.52, 1.15), (-7.08, -0.68, 1.22), 1), ((-7.92, -1.52, 1.68), (-7.08, -0.68, 1.75), 1)],
             [mat_flat("barrelw", C(130, 84, 46)), IRONB])
    # chandeliers + lights (warm, faces lit from the front)
    for x in (-4.5, 0.0, 4.5):
        chandelier(x, 0.6, 4.0)
    point((0, -3.5, 3.2), 900, (1.0, 0.76, 0.5), 2.5)
    point((-5, -2.0, 2.6), 300, (1.0, 0.7, 0.45), 1.5); point((5, -2.0, 2.6), 300, (1.0, 0.7, 0.45), 1.5)
    point((0, 4.5, 3.8), 260, (1.0, 0.8, 0.55), 2.0)
    for x in (-6.5, 0.0, 6.5):     # light the beamed ceiling so the top of the frame is not black
        point((x, -2.0, 4.7), 180, (1.0, 0.72, 0.45), 1.5)
    mesh_obj("fh_rug", [((-6.5, -4.6, 0.0), (6.5, 0.4, 0.03))], RUG)
    mesh_obj("fh_rug2", [((-6.2, -4.3, 0.03), (6.2, 0.1, 0.04))], mat_tex("rugin", 8, 8, None, 0.05, lambda x, y: C(40, 60, 110) if (x + y) % 4 else C(230, 190, 70)))

def hall_table(seated=True, chars=None, xs=None, y=2.75):
    """the long table + the bench behind it; seats the given character makers along it facing -Y (the camera)"""
    feast_table(-6.0, 6.0, 1.0, 2.2)
    mesh_obj("fh_bench", [((-6.2, 2.5, 0.42), (6.2, 3.05, 0.52)), ((-6.0, 2.6, 0), (-5.8, 2.95, 0.42)), ((5.8, 2.6, 0), (6.0, 2.95, 0.42)), ((-0.1, 2.6, 0), (0.1, 2.95, 0.42)),
                          ((-6.2, 3.0, 0.52), (6.2, 3.12, 1.25))], WOOD)
    out = []
    for fn, x in zip(chars or [], xs or []):
        c = fn(); place(c, (x, y), (x, -10))
        if seated:
            sit(c, 0.52)
        idle(c, 1, N); out.append(c)
    return out

def dog(name, x, y, rz=0.0, lying=True):
    r = root_at(name, (x, y, 0), rz)
    m = mat_tex("dogfur", 8, 8, None, 0.1, lambda u, v: C(150, 110, 70) if (u + v) % 4 else C(110, 80, 50))
    if lying:
        mesh_obj(name + "_b", [((-0.25, -0.45, 0), (0.25, 0.45, 0.3)), ((-0.18, -0.75, 0.05), (0.18, -0.42, 0.33)), ((-0.08, -0.95, 0.05), (0.08, -0.75, 0.18)),
                               ((-0.2, -0.6, 0.3), (-0.12, -0.5, 0.42)), ((0.12, -0.6, 0.3), (0.2, -0.5, 0.42)), ((-0.04, 0.45, 0.05), (0.04, 0.85, 0.12))], m, r)
        mesh_obj(name + "_eye", [((-0.12, -0.76, 0.22), (-0.06, -0.74, 0.27)), ((0.06, -0.76, 0.22), (0.12, -0.74, 0.27))], BLACK, r)
    return r

# ===================================================================== the manor (dworek) outside
def manor(ox=0.0, oy=0.0, lit=True):
    """big white Sarmatian manor: portico with four columns and a pediment, a broken shingle roof, two alkierz towers,
       green shutters, chimneys. Front faces -Y, front wall at y = oy."""
    W, D, Hh = 26.0, 11.0, 4.6
    mesh_obj("mn_plinth", [{"lo": (ox - W / 2 - 0.2, oy - 0.2, 0), "hi": (ox + W / 2 + 0.2, oy + D + 0.2, 0.6), "tile": 1}], STONE)
    mesh_obj("mn_walls", [{"lo": (ox - W / 2, oy, 0.6), "hi": (ox + W / 2, oy + D, Hh), "tile": 1}], WHITEWALL)
    roof = []
    for i in range(9):                    # broken (mansard) roof: steep lower part, flatter upper part
        dz = 0.55 if i < 5 else 0.4; z = Hh + (0.55 * min(i, 5) + 0.4 * max(0, i - 5))
        ins = 0.32 * min(i, 5) + 0.75 * max(0, i - 5)
        roof.append({"lo": (ox - W / 2 - 0.6 + ins * 0.6, oy - 0.6 + ins, z), "hi": (ox + W / 2 + 0.6 - ins * 0.6, oy + D + 0.6 - ins, z + dz), "tile": 1})
    mesh_obj("mn_roof", roof, SHINGLE)
    mesh_obj("mn_chim", [((ox + x - 0.5, oy + 5.0, Hh + 3.0), (ox + x + 0.5, oy + 6.0, Hh + 5.2)) for x in (-6, 6)] +
             [((ox + x - 0.6, oy + 4.9, Hh + 5.2), (ox + x + 0.6, oy + 6.1, Hh + 5.4)) for x in (-6, 6)], mat_tex("brick", 8, 8, None, 0.1, lambda u, v: C(150, 60, 40) if (u + 4 * (v // 2 % 2)) % 8 else C(200, 190, 170)))
    # alkierz towers on the corners
    for sx in (-1, 1):
        ax = ox + sx * (W / 2 + 1.6)
        mesh_obj(f"mn_alk{sx}", [{"lo": (ax - 2.6, oy - 1.0, 0), "hi": (ax + 2.6, oy + 5.2, Hh + 1.0), "tile": 1}], WHITEWALL)
        mesh_obj(f"mn_alkroof{sx}", [{"lo": (ax - 3.0 + k * 0.42, oy - 1.4 + k * 0.5, Hh + 1.0 + k * 0.6), "hi": (ax + 3.0 - k * 0.42, oy + 5.6 - k * 0.5, Hh + 1.6 + k * 0.6), "tile": 1}
                                     for k in range(7)], SHINGLE)
        mesh_obj(f"mn_alkspire{sx}", [((ax - 0.08, oy + 2.0, Hh + 5.2), (ax + 0.08, oy + 2.2, Hh + 6.6)), ((ax - 0.25, oy + 1.95, Hh + 6.2), (ax + 0.25, oy + 2.25, Hh + 6.5))], GOLD)
    # portico: steps, four columns, entablature, pediment with the coat of arms
    mesh_obj("mn_steps", [((ox - 4.2 - k * 0.3, oy - 4.2 - k * 0.35, 0), (ox + 4.2 + k * 0.3, oy, 0.6 - k * 0.2)) for k in range(3)], STONEW)
    mesh_obj("mn_cols", [((ox + x - 0.28, oy - 3.6, 0.6), (ox + x + 0.28, oy - 3.04, 5.0)) for x in (-3.2, -1.1, 1.1, 3.2)] +
             [((ox + x - 0.38, oy - 3.7, 4.9), (ox + x + 0.38, oy - 2.94, 5.15)) for x in (-3.2, -1.1, 1.1, 3.2)], mat_flat("colw2", C(246, 244, 236)))
    mesh_obj("mn_entab", [{"lo": (ox - 4.2, oy - 4.0, 5.15), "hi": (ox + 4.2, oy, 5.7), "tile": 1}], WHITEWALL)
    mesh_obj("mn_ped", [{"lo": (ox - 4.2 + k * 0.62, oy - 4.0, 5.7 + k * 0.34), "hi": (ox + 4.2 - k * 0.62, oy - 3.6, 6.04 + k * 0.34), "tile": 1} for k in range(6)], WHITEWALL)
    mesh_obj("mn_pedroof", [{"lo": (ox - 4.5 + k * 0.62, oy - 4.3, 5.9 + k * 0.34), "hi": (ox + 4.5 - k * 0.62, oy + 0.2, 6.1 + k * 0.34), "tile": 1} for k in range(7)], SHINGLE)
    framed_picture("mn_herb", eagle_img(), ox, oy - 4.05, 6.05, 0.9, 0.9, frame=GOLD)
    mesh_obj("mn_door", [((ox - 0.9, oy - 0.05, 0.6), (ox + 0.9, oy + 0.02, 3.4), 0), ((ox - 1.05, oy - 0.1, 3.4), (ox + 1.05, oy, 3.6), 1)],
             [mat_flat("doorw2", C(90, 56, 30)), mat_flat("colw2", C(246, 244, 236))])
    wm = mat_emit("mn_winlit", (1.0, 0.72, 0.38), 3.0) if lit else GLASS_DARK
    shut = mat_flat("shut2", C(40, 90, 60))
    for wx in [x for x in np.arange(-11.5, 11.6, 2.3) if abs(x) > 3.0]:
        mesh_obj(f"mn_w{wx:.1f}", [((ox + wx - 0.5, oy - 0.05, 1.6), (ox + wx + 0.5, oy + 0.01, 3.6))], wm)
        mesh_obj(f"mn_wf{wx:.1f}", [((ox + wx - 0.58, oy - 0.1, 1.5), (ox + wx + 0.58, oy - 0.04, 1.6)), ((ox + wx - 0.05, oy - 0.09, 1.6), (ox + wx + 0.05, oy - 0.05, 3.6)),
                                   ((ox + wx - 0.5, oy - 0.09, 2.55), (ox + wx + 0.5, oy - 0.05, 2.65))], mat_flat("colw2", C(246, 244, 236)))
        mesh_obj(f"mn_s{wx:.1f}", [((ox + wx - 0.9, oy - 0.08, 1.6), (ox + wx - 0.55, oy - 0.03, 3.6)), ((ox + wx + 0.55, oy - 0.08, 1.6), (ox + wx + 0.9, oy - 0.03, 3.6))], shut)
    for sx in (-1, 1):
        for wy in (0.6, 3.2):
            ax = ox + sx * (W / 2 + 1.6)
            mesh_obj(f"mn_aw{sx}{wy}", [((ax - 0.5, oy - 1.05, 1.8 + 0.0 * wy), (ax + 0.5, oy - 0.99, 3.8))], wm) if wy == 0.6 else None
        mesh_obj(f"mn_roofwin{sx}", [((ox + sx * 7 - 0.45, oy + 1.6, Hh + 1.4), (ox + sx * 7 + 0.45, oy + 1.75, Hh + 2.3))], wm)
    if lit:
        for x in (-8, -3.5, 3.5, 8):
            point((ox + x, oy - 1.6, 2.6), 160, (1.0, 0.7, 0.4), 0.8)
        for x in (-3.0, 3.0):    # lanterns at the steps
            mesh_obj(f"mn_lant{x}", [((ox + x - 0.12, oy - 4.0, 0.6), (ox + x + 0.12, oy - 3.76, 1.6), 0), ((ox + x - 0.2, oy - 4.08, 1.6), (ox + x + 0.2, oy - 3.68, 2.1), 1)],
                     [IRONB, mat_emit("lantern", (1.0, 0.75, 0.4), 5)])
            point((ox + x, oy - 4.4, 2.0), 90, (1.0, 0.7, 0.4), 0.3)

def manor_grounds(ox=0.0, oy=0.0, mode="dusk", lit=True, extras=True):
    light_preset(mode)
    ground("mg_grass", GRASS, 160, ox, oy, -0.01)
    manor(ox, oy, lit)
    gravel = mat_tex("gravel", 16, 16, None, 0.12, lambda x, y: random.choice([C(190, 180, 160), C(160, 150, 130), C(210, 200, 180)]))
    mesh_obj("mg_drive", [{"lo": (ox - 2.4, oy - 70, 0.0), "hi": (ox + 2.4, oy - 4.0, 0.03), "tile": 1},
                          {"lo": (ox - 11, oy - 16, 0.0), "hi": (ox + 11, oy - 4.0, 0.03), "tile": 1}], gravel)
    # round flower bed with a linden in the middle of the yard
    mesh_obj("mg_bed", [((ox - 3.0 + k * 0.4, oy - 13.0 + k * 0.4, 0), (ox + 3.0 - k * 0.4, oy - 7.0 - k * 0.4, 0.15 + k * 0.05)) for k in range(3)], GRASS)
    flowers(60, (ox - 2.6, ox + 2.6, oy - 12.6, oy - 7.4), 0.25)
    leafy_tree("mg_linden", ox, oy - 10, h=8.5, seed=7)
    # linden alley along the drive
    for i, y in enumerate(np.arange(oy - 20, oy - 70, -6.5)):
        for sx in (-1, 1):
            leafy_tree(f"mg_al{i}{sx}", ox + sx * 4.6, y, h=random.uniform(8, 10), seed=10 + i * 2 + (sx > 0))
    # fence + gate pillars
    mesh_obj("mg_gate", [((ox + sx * 3.0 - 0.45, oy - 44.45, 0), (ox + sx * 3.0 + 0.45, oy - 43.55, 3.0)) for sx in (-1, 1)] +
             [((ox + sx * 3.0 - 0.55, oy - 44.55, 3.0), (ox + sx * 3.0 + 0.55, oy - 43.45, 3.25)) for sx in (-1, 1)], WHITEWALL)
    mesh_obj("mg_fence", [((ox + x - 0.08, oy - 44.1, 0), (ox + x + 0.08, oy - 43.9, 1.5)) for x in list(np.arange(-40, -3.4, 2.0)) + list(np.arange(3.6, 40, 2.0))] +
             [((ox - 40, oy - 44.06, 0.6), (ox - 3.4, oy - 43.94, 0.72)), ((ox + 3.4, oy - 44.06, 0.6), (ox + 40, oy - 43.94, 0.72)),
              ((ox - 40, oy - 44.06, 1.15), (ox - 3.4, oy - 43.94, 1.27)), ((ox + 3.4, oy - 44.06, 1.15), (ox + 40, oy - 43.94, 1.27))], WOOD)
    if extras:
        # barn + stable on the right, a granary and a well on the left, haystacks, a pond with reeds
        mesh_obj("mg_barn", [{"lo": (ox + 22, oy - 22, 0), "hi": (ox + 34, oy - 12, 4.5), "tile": 1}], PLANK)
        mesh_obj("mg_barnroof", [{"lo": (ox + 21.6 + k * 0.05, oy - 22.4 + k * 0.7, 4.5 + k * 0.55), "hi": (ox + 34.4 - k * 0.05, oy - 11.6 - k * 0.7, 5.05 + k * 0.55), "tile": 1} for k in range(7)], THATCH)
        mesh_obj("mg_barndoor", [((ox + 21.95, oy - 19, 0), (ox + 22.0, oy - 15, 3.4))], mat_flat("bdoor", C(110, 70, 40)))
        mesh_obj("mg_gran", [{"lo": (ox - 30, oy - 20, 0), "hi": (ox - 22, oy - 13, 3.6), "tile": 1}], LOG)
        mesh_obj("mg_granroof", [{"lo": (ox - 30.4 + k * 0.3, oy - 20.4 + k * 0.45, 3.6 + k * 0.45), "hi": (ox - 21.6 - k * 0.3, oy - 12.6 - k * 0.45, 4.05 + k * 0.45), "tile": 1} for k in range(6)], SHINGLE)
        well_sweep(ox - 21, oy - 12, "mg_well")
        mesh_obj("mg_hay", [((ox + hx - 1.3, oy + hy - 1.3, k * 0.6), (ox + hx + 1.3 - k * 0.28, oy + hy + 1.3 - k * 0.28, 0.6 + k * 0.6)) for hx, hy in ((28, -28), (31, -30), (-26, -27)) for k in range(4)], HAY)
        mesh_obj("mg_pond", [((ox - 30, oy - 40, 0.0), (ox - 18, oy - 31, 0.02))], WATER)
        mesh_obj("mg_reeds", [((ox - 30 + random.uniform(0, 12) - 0.04, oy - 40 + random.choice([0.2, 8.8]) - 0.04, 0), (ox - 30 + random.uniform(0, 12) + 0.04, oy - 40 + random.choice([0.2, 8.8]) + 0.04, random.uniform(0.6, 1.2))) for _ in range(40)],
                 mat_flat("reed", C(110, 130, 60)))
        # a carriage (kareta) with two horses waiting by the steps
        r = root_at("kareta", (ox + 8.5, oy - 8.5, 0), 0.0)
        mesh_obj("kar_body", [((-1.0, -1.4, 0.8), (1.0, 1.4, 2.5)), ((-1.1, -1.5, 2.5), (1.1, 1.5, 2.7))], mat_flat("karc", C(40, 30, 50)), r)
        mesh_obj("kar_trim", [((-1.02, -1.42, 1.5), (1.02, 1.42, 1.6)), ((-1.02, -0.3, 1.6), (1.02, 0.3, 2.3))], GOLD, r)
        mesh_obj("kar_wh", [((sx * 1.05 - 0.08, wy - 0.55, 0.0), (sx * 1.05 + 0.08, wy + 0.55, 1.1)) for sx in (-1, 1) for wy in (-1.0, 1.0)], mat_flat("karwh", C(150, 40, 30)), r)
        for k, hx in enumerate((-0.55, 0.55)):
            h = horse(f"kh{k}", (ox + 8.5 + hx, oy - 13.2, 0), 0.0)
        ring_trees(ox, oy + 20, 34, 80, 220, keep_out=lambda x, y: y < oy - 2 and abs(x - ox) < 40)
        forest([(int(ox + random.uniform(-90, 90)), int(oy + random.uniform(-110, -60)), random.randint(5, 8)) for _ in range(70)])
        if lit:   # chimney smoke
            for x in (-6, 6):
                smoke_column(f"mg_smoke{x}", ox + x, oy + 5.5, 4.6 + 5.6, every=14, size=0.8, rise=7, life=70)

def porch_morning():
    """front porch of the manor in the morning: bench, small table with a jug, cups and a jar of pickles"""
    manor_grounds(0, 0, mode="dawn", lit=False)
    sun(2.2, (1.0, 0.85, 0.65), 18, -150)
    mesh_obj("pm_bench", [((-2.2, -2.4, 0.95), (2.2, -1.8, 1.07)), ((-2.2, -1.85, 1.07), (2.2, -1.72, 1.75)),
                          ((-2.1, -2.35, 0.6), (-1.95, -1.85, 0.95)), ((1.95, -2.35, 0.6), (2.1, -1.85, 0.95))], WOOD)
    mesh_obj("pm_table", [((-0.55, -3.6, 1.3), (0.55, -2.9, 1.38)), ((-0.08, -3.32, 0.6), (0.08, -3.18, 1.3)), ((-0.35, -3.45, 0.6), (0.35, -3.05, 0.66))], WOOD)
    mesh_obj("pm_jug", [((-0.38, -3.35, 1.38), (-0.16, -3.13, 1.7)), ((-0.34, -3.31, 1.7), (-0.2, -3.17, 1.8)), ((-0.16, -3.27, 1.45), (-0.1, -3.21, 1.65))], mat_flat("jugc", C(150, 100, 60)))
    mesh_obj("pm_jar", [((0.12, -3.38, 1.38), (0.36, -3.14, 1.72), 0), ((0.1, -3.4, 1.72), (0.38, -3.12, 1.78), 1)] +
             [((0.15 + 0.06 * k, -3.33, 1.42), (0.2 + 0.06 * k, -3.2, 1.66), 2) for k in range(3)],
             [mat_emit("jarglass", (0.75, 0.85, 0.75), 0.4, alpha=0.5), mat_flat("jarlid", C(200, 180, 60)), mat_flat("pickle", C(70, 120, 40))])
    mesh_obj("pm_cups", [((x - 0.06, -3.05, 1.38), (x + 0.06, -2.93, 1.52)) for x in (-0.05, 0.3)], PLATE)
    point((0, -6.0, 3.0), 380, (1.0, 0.85, 0.7), 2.5)
    point((0, -3.5, 4.8), 150, (1.0, 0.9, 0.8), 2.0)

# ===================================================================== Krasicki's library (Lidzbark castle)
def library():
    W, D, H = 12.0, 9.0, 5.0
    light_preset("interior")
    stone = mat_tex("libstone", 16, 16, None, 0.06, lambda x, y: C(150, 140, 120) if y % 8 == 0 or (x + 8 * (y // 8 % 2)) % 16 == 0 else C(196, 186, 164))
    mesh_obj("lb_floor", [{"lo": (-W / 2, -D / 2 - 4, -0.3), "hi": (W / 2, D / 2, 0), "tile": 1}], mat_tex("libfloor", 8, 8, None, 0.05, lambda x, y: C(170, 40, 40) if (x // 4 + y // 4) % 2 else C(230, 220, 200)))
    mesh_obj("lb_walls", [{"lo": (-W / 2, D / 2, 0), "hi": (W / 2, D / 2 + 0.3, H), "tile": 1}, {"lo": (-W / 2 - 0.3, -D / 2 - 4, 0), "hi": (-W / 2, D / 2, H), "tile": 1},
                          {"lo": (W / 2, -D / 2 - 4, 0), "hi": (W / 2 + 0.3, D / 2, H), "tile": 1}], stone)
    mesh_obj("lb_vault", [{"lo": (-W / 2 - 0.3, -D / 2 - 4, H + k * 0.2), "hi": (W / 2 + 0.3, D / 2 + 0.3, H + 0.2 + k * 0.2), "tile": 1} for k in range(2)], stone)
    mesh_obj("lb_ribs", [((-W / 2, y - 0.15, H - 0.3), (W / 2, y + 0.15, H)) for y in (-3, 0, 3)], mat_flat("rib", C(120, 70, 50)))
    for x in (-4.2, -1.4, 1.4, 4.2):
        bookshelf(x, D / 2 - 0.55, 2.6)
    mesh_obj("lb_shelftop", [((-5.6, D / 2 - 0.6, 3.2), (5.6, D / 2, 3.35))], WOOD)
    framed_picture("lb_pope", ancestor_img(3), 0, D / 2 - 0.1, 3.5, 1.0, 1.2)
    # gothic window on the left wall with daylight
    mesh_obj("lb_win", [((-W / 2 + 0.02, -1.8, 1.4), (-W / 2 + 0.06, 0.2, 3.9))], mat_emit("libday", (0.85, 0.9, 1.0), 2.0))
    mesh_obj("lb_winlead", [((-W / 2 + 0.06, y - 0.025, 1.4), (-W / 2 + 0.1, y + 0.025, 3.9)) for y in (-1.3, -0.8, -0.3)] +
             [((-W / 2 + 0.06, -1.8, z), (-W / 2 + 0.1, 0.2, z + 0.05)) for z in (2.0, 2.6, 3.2)], mat_flat("lead", C(40, 36, 34)))
    area((-W / 2 + 0.8, -0.8, 2.6), (2.0, 0.0, 1.0), 900, (0.9, 0.95, 1.0), 2.0) if "area" in globals() else point((-4.5, -0.8, 2.8), 500, (0.9, 0.95, 1.0), 2.0)
    # desk with papers, quill and inkwell, candles, a globe, an armchair
    mesh_obj("lb_desk", [((-1.5, 0.6, 0.85), (1.5, 1.7, 0.97), 0), ((-1.4, 0.7, 0), (-0.9, 1.6, 0.85), 0), ((0.9, 0.7, 0), (1.4, 1.6, 0.85), 0),
                         ((-1.52, 0.58, 0.97), (1.52, 1.72, 0.99), 1)], [WOOD, mat_flat("deskfelt", C(40, 90, 60))])
    mesh_obj("lb_papers", [((-0.9 + 0.32 * k, 0.75, 0.99 + 0.01 * k), (-0.6 + 0.32 * k, 1.15, 1.0 + 0.01 * k)) for k in range(4)] +
             [((0.6, 1.0, 0.99), (1.2, 1.5, 1.3))], PAPER)
    mesh_obj("lb_ink", [((0.2, 1.3, 0.99), (0.34, 1.44, 1.1), 0), ((0.25, 1.35, 1.1), (0.29, 1.39, 1.5), 1)], [BLACK, WHITE])
    text3d("lb_satyry", "SATYRY", (0.0, 0.62, 1.03), 0.09, mat_flat("satink", C(150, 20, 30)), rot=(math.pi / 2 - 1.2, 0, 0))
    candle_lit("lb_c1", -1.2, 1.4, 0.99, 50); candle_lit("lb_c2", 1.25, 0.8, 0.99, 50)
    gx, gy = 3.4, 1.8
    mesh_obj("lb_globe", [((gx - 0.08, gy - 0.08, 0), (gx + 0.08, gy + 0.08, 0.9), 0), ((gx - 0.3, gy - 0.3, 0), (gx + 0.3, gy + 0.3, 0.06), 0),
                          ((gx - 0.4, gy - 0.4, 0.9), (gx + 0.4, gy + 0.4, 1.7), 1), ((gx - 0.45, gy - 0.04, 0.85), (gx + 0.45, gy + 0.04, 1.75), 0)],
             [BRASS, mat_tex("globe", 8, 8, None, 0.05, lambda x, y: C(60, 110, 60) if random.random() < 0.4 else C(70, 110, 180))])
    chair("lb_chair", 0.0, 2.3, math.pi)
    mesh_obj("lb_rug", [((-2.6, -2.4, 0), (2.6, 2.8, 0.03))], RUG)
    mesh_obj("lb_crucifix", [((-W / 2 + 0.1, 2.6, 2.4), (-W / 2 + 0.16, 2.72, 3.4)), ((-W / 2 + 0.1, 2.36, 3.0), (-W / 2 + 0.16, 2.96, 3.1))], GOLD)
    point((0, -3.0, 3.0), 520, (1.0, 0.82, 0.6), 2.0)
    point((0, 3.4, 3.8), 200, (1.0, 0.8, 0.55), 1.5)

# ===================================================================== holograms
def holo_panel(name, loc, cam_xy, f_in, s=0.6, col=(1.0, 0.85, 0.5), f_out=None):
    r = holo_root(name, loc, face_rz(loc, cam_xy), f_in, s, f_out)
    mesh_obj(name + "_frame", [((-1.6, -0.02, -0.2), (1.6, 0.02, -0.12)), ((-1.6, -0.02, 2.9), (1.6, 0.02, 2.98)), ((-1.6, -0.02, -0.2), (-1.52, 0.02, 2.98)),
                               ((1.52, -0.02, -0.2), (1.6, 0.02, 2.98))], mat_emit(name + "_fr", col, 2.5), r)
    mesh_obj(name + "_bg", [((-1.52, 0.05, -0.12), (1.52, 0.06, 2.9))], mat_emit(name + "_bgm", (0.12, 0.08, 0.05), 1.0, alpha=0.6), r)
    return r

PL_SHAPE = ["......XXXX......", "...XXXXXXXXXXX..", "..XXXXXXXXXXXXXX", ".XXXXXXXXXXXXXXX", "XXXXXXXXXXXXXXXX", ".XXXXXXXXXXXXXXX",
            "..XXXXXXXXXXXXX.", "...XXXXXXXXXXX..", "....XXXXXXXXX...", ".....XXXXXX....."]
def rp_map(name, r, z0=0.3, w=2.6, col=(0.9, 0.3, 0.3)):
    """pixel map of the Commonwealth (Rzeczpospolita) on a holo panel"""
    cs = w / 16; m = mat_emit(name + "_m", col, 2.2); bx = []
    for j, row in enumerate(PL_SHAPE):
        for i, ch in enumerate(row):
            if ch == "X":
                bx.append(((-w / 2 + i * cs, -0.06, z0 + (len(PL_SHAPE) - 1 - j) * cs), (-w / 2 + (i + 1) * cs - 0.01, -0.04, z0 + (len(PL_SHAPE) - j) * cs - 0.01)))
    return mesh_obj(name, bx, m, r)

def arrow_grow(name, r, p0, p1, f0, col=(1.0, 0.25, 0.2), n=7):
    m = mat_emit(name + "_m", col, 4)
    for k in range(n):
        t = k / (n - 1)
        x, z = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
        sz = 0.07 if k < n - 1 else 0.15
        d = mesh_obj(f"{name}{k}", [((-sz, -0.1, -sz), (sz, -0.08, sz))], m, r, (x, 0, z))
        pop(d, f0 + k * 2)
