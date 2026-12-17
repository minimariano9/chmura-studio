"""'Dżuma - ważne detale na kartkówkę' - same Oran world and cast as dzuma_shots.py / dzuma2_shots.py.
  & "E:\\blender.exe" --background --python dzuma3_shots.py -- --shot 3 --frame 40     (one frame, half res)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at,
arm_fwd() raises arms towards the face direction, move_horse() turns horses to where they go.
"""
import os
_d = open(os.path.join(KIT, "dzuma2", "dzuma2_shots.py"), encoding="utf-8").read()
exec(_d[:_d.rindex("# ===================================================================== shots")])

# ===================================================================== coloured name tags
TAG_COL = {"Grand": (0.55, 0.85, 1.0), "Cottard": (1.0, 0.3, 0.3), "Rambert": (1.0, 0.75, 0.25), "Paneloux": (0.82, 0.6, 1.0),
           "Rieux": (0.4, 1.0, 0.5), "Tarrou": (0.3, 0.95, 0.95), "Amazonka": (1.0, 0.55, 0.85)}
def name_tag(text, parent, z):
    global TAG_BG
    if TAG_BG is None:
        TAG_BG = mat_emit("tag_bg", (0, 0, 0), 1, alpha=0.55)
    cu = bpy.data.curves.new("tag_" + text, "FONT"); cu.body = text; cu.font = FONT
    cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.size = 0.22
    ob = link(bpy.data.objects.new("tag_" + text, cu))
    ob.data.materials.append(mat_emit("tagc_" + text, TAG_COL.get(text, (1, 1, 1)), 1.5))
    ob.parent = parent; ob.location = (0, 0, z)
    bpy.context.view_layer.update()
    w = ob.dimensions.x + 0.14
    mesh_obj("tagbg_" + text, [((-w / 2, -0.15, -0.03), (w / 2, 0.15, -0.02))], TAG_BG, ob)
    TAGS.append(ob)
    return ob

# ===================================================================== new bits
GRAVEL_P = mat_tex("gravelp", 16, 16, None, 0.15, lambda x, y: C(214, 200, 170) if random.random() > 0.25 else C(180, 166, 140))
OUTFITS["riding"] = dict(main=C(30, 50, 40), sleeve=C(30, 50, 40), pants=C(30, 50, 40), boots=C(20, 20, 20))

def amazonka(pos=(0, 0, 0)):
    c = make_char("Amazonka", "riding", pos, 0, hair=C(150, 90, 40), eye=C(60, 110, 80), long_hair=True, tag="Amazonka", tag_z=3.0)
    long_skirt(c, C(30, 50, 40))
    mesh_obj("Amazonka_hat", [((-0.3, -0.3, 0.48), (0.3, 0.3, 0.53), 0), ((-0.2, -0.2, 0.5), (0.2, 0.2, 0.85), 0), ((-0.21, -0.21, 0.56), (0.21, 0.21, 0.63), 1)],
             [BLACK, mat_flat("hatband", C(200, 60, 90))], c.head)
    return c

def park(ox=0, oy=0):
    """Bois de Boulogne in May: a gravel alley between flowers and trees"""
    light_preset("dawn")
    ground("pk_grass", GRASS, 120, ox, oy, -0.01)
    mesh_obj("pk_path", [{"lo": (ox - 50, oy - 1.6, -0.009), "hi": (ox + 50, oy + 1.6, 0.0), "tile": 1}], GRAVEL_P)
    flowers(160, (ox - 30, ox + 30, oy + 1.8, oy + 5))
    flowers(120, (ox - 30, ox + 30, oy - 5, oy - 1.8))
    forest([(x, oy + 7 + (x % 3), random.randint(5, 7)) for x in range(int(ox) - 34, int(ox) + 35, 4)] +
           [(x, oy - 9 - (x % 2), random.randint(5, 7)) for x in range(int(ox) - 32, int(ox) + 35, 5)])

def chart(x, y, z, f0, n=6):
    """statistics board: bars grow one after another"""
    mesh_obj("board", [((x - 1.6, y, z), (x + 1.6, y + 0.08, z + 2.0))], mat_flat("boardc", C(40, 60, 50)))
    text3d("boardt", "STATYSTYKI", (x, y - 0.02, z + 1.75), 0.2, mat_flat("chalk", C(240, 240, 230)))
    cols = [mat_flat(f"bar{i}", c) for i, c in enumerate([C(240, 80, 70), C(250, 200, 70)])]
    for i in range(n):
        h = 0.25 + 0.22 * i + random.uniform(-0.05, 0.08)
        b = mesh_obj(f"bar{i}", [((-0.16, -0.06, 0), (0.16, 0.0, h))], cols[i % 2], None, (x - 1.25 + i * 0.5, y, z + 0.2))
        b.scale = (1, 1, 0.01); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=f0 + i * 6)
        b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=f0 + i * 6 + 8)

def write_loop(c, f0, f1):
    f, s = f0, 1
    while f < f1:
        arm_fwd(c.armR, [(f, 1.0 + 0.1 * s)]); f += 5; s = -s

# ===================================================================== shots
def shot1():   # title: the cast of the quiz
    oran_street()
    cast = [grand(), cottard(), rambert(), paneloux()]
    for i, c in enumerate(cast):
        x = -2.4 + i * 1.6
        place(c, (x, 1.2), (x * 0.4, -10)); idle(c, 1, N)
    wave(cast[2], 12, N)
    cam([(1, (0.0, -6.0, 1.9), (0, 1.2, 1.15)), (N, (0.0, -5.2, 1.9), (0, 1.2, 1.15))])

def shot2():   # 1. Grand's book told the story of an Amazon (a horsewoman)
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK)
    desk(0, 1.4, papers=None)
    g = grand(); place(g, (0, 2.6), (0, -10)); seated(g); idle(g, 1, N)
    mesh_obj("papers", [((-0.5 + 0.2 * i, 1.1 + 0.05 * (i % 2), 0.96 + 0.01 * i), (-0.2 + 0.2 * i, 1.5 + 0.05 * (i % 2), 0.97 + 0.01 * i)) for i in range(5)], PAPER)
    write_loop(g, 4, N)
    float_text("zdanie", "...wytworna amazonka...", (0, 0.9, 2.65), 0.17, (1, 1, 1), PF(1))
    # B: the vision - the elegant horsewoman on a sorrel mare in the flowery alleys
    ox = 200
    park(ox, 0)
    cut = round(N * 0.48)
    a = amazonka(); h = horse("klacz", (0, 0, 0)); ride(a, h)
    move_horse(h, [(cut - 4, (ox - 6, 0)), (N + 10, (ox + 6, 0))], period=12)
    arm_fwd(a.armL, [(1, 0.9)]); arm_fwd(a.armR, [(1, 0.9)])
    float_text("amaz", "AMAZONKA", (ox + 2.0, 0, 5.0), 0.6, (1, 0.55, 0.85), PF(2))
    cuts([(0, (0.4, -1.4, 2.0), (0, 2.0, 1.7), (0.3, -1.0, 2.0), (0, 2.0, 1.6)),
          (0.48, (ox - 1.5, -8.5, 2.2), (ox - 2.0, 0, 2.4), (ox + 3.0, -8.5, 2.2), (ox + 3.0, 0, 2.6))])

def shot3():   # 2. Cottard offered Rambert a way out of Oran
    city_gate(0, 0, mode="dusk")
    c = cottard(); ra = rambert()
    place(c, (-0.9, -7.0), (0.9, -7.2)); place(ra, (0.9, -7.2), (-0.9, -7.0))
    idle(c, 1, N); idle(ra, 1, N)
    nod_talk(c, PF(1), N, speed=6)
    point_at(c, PF(1) + 10, (0, 0))                        # "through there..."
    face(c, PF(1) + 40, (0.9, -7.2), turn=4)
    arm_fwd(c.armR, [(PF(1) + 40, 1.55), (PF(1) + 46, 0)])
    gold_bag("bribe", c.armL, (0, -0.1, -0.85)).rotation_euler.x = math.pi
    arm_fwd(c.armL, [(PF(1) + 44, 0), (PF(1) + 50, 1.3)])
    thought(ra, PF(1) + 30, "heart", z=3.4)
    kx(ra.head, PF(1) + 20, 0); kx(ra.head, PF(1) + 26, 0.15)
    cuts([(0, (1.8, -11.5, 2.1), (-0.2, -6.6, 2.2), (1.6, -11.0, 2.1), (-0.2, -6.6, 2.3)),
          (0.55, (-3.2, -9.6, 2.0), (0.4, -6.4, 2.2), (-3.0, -9.2, 2.0), (0.4, -6.4, 2.3))])

def shot4():   # 3. during the epidemic Grand was the secretary / statistician
    room(0, 0, 10, 8, 4.0, WHITEWASH, PLANK)
    desk(0, 1.4, papers="RAPORT")
    chart(0, 3.8, 1.4, PF(1))
    g = grand(); place(g, (0, 2.3), (0, -10)); seated(g); idle(g, 1, N)
    write_loop(g, 4, N)
    t = tarrou(); place(t, (1.9, 1.6), (0, 2.3)); idle(t, 1, N)
    nod_talk(t, PF(1) + 10, N)
    mesh_obj("ledger", [((-0.5, 0.9, 0.96), (0.1, 1.5, 1.02))], mat_flat("ledgerc", C(90, 40, 40)))
    cam([(1, (0.3, -2.4, 2.1), (0, 2.4, 2.0)), (N, (0.2, -1.8, 2.1), (0, 2.4, 2.0))])

def shot5():   # 4. Paneloux died soon after his second sermon (about change), of an unknown illness
    church(0, 0)
    pa = paneloux(); place(pa, (3.8, 3.2), (0, -3)); pa.root.location.z = 1.1; idle(pa, 1, PF(2))
    arm_fwd(pa.armR, [(10, 0), (18, 1.2)]); hand_on_heart(pa, PF(1) + 30)
    nod_talk(pa, 14, PF(2), speed=9)
    for i, x in enumerate((-3.0, -1.4, 1.6, 3.2)):
        c = townsfolk(40 + i); place(c, (x, -1.8 + (i % 2) * 1.2 + 0.2), (3.8, 3.2)); seated(c); idle(c, 1, N)
    float_text("kaz", "KAZANIE II", (3.5, 2.4, 4.75), 0.32, (0.85, 0.75, 1.0), PF(1))
    float_text("przem", "PRZEMIANA", (3.5, 2.4, 4.25), 0.28, (1, 0.85, 0.3), PF(1) + 50)
    # B: sick in bed, nobody knows with what; then he fades away (gently)
    ox = 80
    beds = ward(ox, 0); fx, fy = beds[1]
    p2 = paneloux(); p2.root.name = "PanelouxB"; patient_in_bed(p2, fx, fy); p2.root.location.z = 0.72
    hide(p2.tag, [(1, True)])
    r = rieux(); place(r, (fx + 1.0, fy - 0.4), (fx, fy)); idle(r, 1, N)
    exclaim(r, PF(2) + 12, "?", (1, 0.85, 0.3), z=3.2)
    kx(r.head, PF(2) + 6, 0); kx(r.head, PF(2) + 12, 0.35)
    gh = paneloux(); gh.root.name = "PanelouxG"; place(gh, (fx, fy + 0.2), (fx, -10)); mx = ghost_all(gh, (0.85, 0.9, 1.0), 0.5)
    hide(gh.tag, [(1, True)])
    fade(mx, [(1, 0.0), (PF(3) + 6, 0.0), (PF(3) + 22, 0.55), (N - 6, 0.0)])
    klz(gh.root, PF(3) + 6, 0.9); klz(gh.root, N, 3.2)
    cuts([(0, (1.6, -2.0, 2.6), (3.6, 3.0, 2.5), (2.0, -1.2, 2.7), (3.7, 3.0, 2.6)),
          (2, (fx + 0.4, fy - 3.4, 3.6), (fx, fy + 0.3, 1.1), (fx + 0.3, fy - 3.4, 3.8), (fx, fy + 0.3, 2.0))])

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
