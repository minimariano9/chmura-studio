"""'Pijaństwo' w Minecrafcie - Chmura Studio (13 shots, edge-tts voice, Dec 2026).
  blender --background --python pij_shots.py -- --shot 3 --frame 40     (one frame, half res -> renders/preview)
  blender --background --python pij_shots.py -- --shot 3 --probe        (build only)
  blender --background --python pij_shots.py -- --shot 3 [--frames 1-60] (whole shot, JPG frames -> renders/shot_03)
DIRECTION RULES: move() faces the travel direction, place()/face() face who they look at; characters face -Y at rz=0."""
import os, sys
_FILM = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(_FILM, "..", "kit"))
exec(open(os.path.join(_FILM, "pij_lib.py"), encoding="utf-8").read())

import json as _json
_WJ = _json.load(open(os.path.join(_FILM, "audio", "words.json"), encoding="utf-8"))
SH = TL["shots"][SHOT - 1]
def WF(k):          # first frame of word k (0-based) of this shot's line
    ws = _WJ.get(str(SHOT))
    if not ws:
        return PF(0)
    return max(1, round((ws[min(k, len(ws) - 1)][1] - SH["start"]) * FPS) + 1)

def wfr(k):         # word k as a cut fraction of the shot (cuts() reads ints as phrase indexes)
    return (WF(k) - 1) / N

def cuts_l(segs):
    """like cuts() but every segment may carry its own lens: (k, cam0, aim0, cam1, aim1[, lens])"""
    cuts([s[:5] for s in segs])
    for i, s in enumerate(segs):
        lens = s[5] if len(s) > 5 else 24
        fs = 1 if i == 0 else CF(s[0]) - 4
        fe = (CF(segs[i + 1][0]) - 5) if i + 1 < len(segs) else N
        cam_data.lens = lens
        cam_data.keyframe_insert("lens", frame=fs); cam_data.keyframe_insert("lens", frame=fe)

HALL_X = [-5.4, -3.9, -2.4, -0.9, 0.9, 2.4, 3.9, 5.4]
def hall_cast(skip=()):
    """the eight nobles at the table: Szl0, Jan, Szl1, Sarmata, Szlachcic, Wojciech, Szl2, Szl3"""
    makers = [lambda: szl(0, drunk=True), lambda: jan(drunk=True), lambda: szl(1, drunk=True), lambda: sarmata(drunk=True),
              lambda: szlachcic(drunk=True), lambda: wojciech(drunk=True), lambda: szl(2, drunk=True), lambda: szl(3, drunk=True)]
    keep = [(m, x) for i, (m, x) in enumerate(zip(makers, HALL_X)) if i not in skip]
    cs = hall_table(True, [m for m, _ in keep], [x for _, x in keep])
    return {c.name: c for c in cs}

# ===================================================================== shots
def shot1():   # title over the manor at dusk
    manor_grounds(0, 0, mode="dusk", lit=True)
    sky3([(0.0, (1.0, 0.55, 0.3)), (0.45, (0.55, 0.38, 0.55)), (1.0, (0.1, 0.12, 0.3))], 1.0)
    title_text("t_title", "PIJAŃSTWO", (0, -10, 15.4), 4.0, (1.0, 0.78, 0.12), 4, (0, -70), extrude=0.25, emit=0.9)
    title_text("t_sub", "Krasicki w Minecrafcie", (0, -10, 11.8), 1.3, (0.35, 1.0, 0.35), WF(2), (0, -70), extrude=0.1, emit=0.9)
    for i, (x0, nm) in enumerate(((-1.2, wojciech), (1.2, jan))):
        c = nm(); c.root.location = (x0, -40, 0)
        move(c, [(1, (x0, -40)), (N, (x0, -26))], period=14)
    cuts_l([(0, (0, -64, 25), (0, -4, 7.0), (0, -50, 20), (0, -4, 6.0), 24)])

def shot2():   # a hung-over sarmata tells a friend about yesterday's party
    porch_morning()
    s = sarmata(sleepy=True); place(s, (-0.6, -2.1), (0.7, -4.6)); sit(s, 0.47, 0.6); idle(s, 1, N, amp=0.03)
    z = szlachcic(); place(z, (0.7, -2.1), (-0.6, -2.4)); sit(z, 0.47, 0.6); idle(z, 1, N)
    stars2(s, 1, N, z=2.3); hand_to_head(s, 2); sway2(s, 1, N, amp=0.05, period=40)
    nod_talk(s, WF(2), N, speed=8); gesture(s, WF(3), N, arm="R", speed=10, lo=0.6, hi=1.2)
    r = memory_frame("m2", (0.05, -1.6, 2.75), face_rz((0.05, -1.6), (0, -6)), WF(4) - 4, 0.42)
    mesh_obj("m2_tbl", [((-1.2, -0.1, 0.3), (1.2, 0.3, 0.6))], mat_emit("m2t", (0.95, 0.9, 0.8), 1.2), r)
    for k, (lx, mk) in enumerate(((-0.9, lambda: szl(5)), (0.0, lambda: wojciech()), (0.9, lambda: jan()))):
        m = mk(); mini(m, r, lx, lz=0.6, s=0.5); goblet2(m); cheer(m, WF(4) + k * 3, N)
    cuts_l([(0, (-15, -31, 7.5), (0, -2, 3.2), (-12, -27, 6.4), (0, -2, 3.0), 26),
            (0.3, (0.05, -5.7, 2.45), (0.05, -2.0, 2.45), (0.05, -5.2, 2.4), (0.05, -2.0, 2.45), 26)])

def shot3():   # dinner is served
    cs = hall_cast(); feast_hall()
    dog("dog3", 3.2, -2.6, 0.4)
    for i, x0 in enumerate((8.2, 9.2)):
        sv = servant(i); sv.root.location = (x0, -2.2 - i * 0.9, 0)
        mesh_obj(f"platter{i}", [((-0.4, -0.6, -0.72), (0.4, -0.1, -0.66), 0), ((-0.25, -0.5, -0.66), (0.25, -0.2, -0.42), 1)],
                 [GOLD, ROAST if i == 0 else BREAD], sv.armR)
        arm_fwd(sv.armR, [(1, 1.3)]); arm_fwd(sv.armL, [(1, 1.3)])
        move(sv, [(1, (x0, -2.2 - i * 0.9)), (N - 6, (3.2 - i * 2.2, 0.3 - i * 0.2))], period=14)
    for c in cs.values():
        cheer(c, WF(3) + random.randint(0, 6), N, speed=7)
    cuts_l([(0, (-6.4, -8.6, 3.6), (0.8, 1.8, 1.5), (-5.6, -7.8, 3.4), (0.8, 1.8, 1.5), 22)])

def shot4():   # they get drunk fast, almost unconscious
    cs = hall_cast(); feast_hall()
    for c in cs.values():
        goblet2(c); drink_loop(c, 4 + random.randint(0, 10), N, every=20); sway2(c, 10, N, amp=0.1 + random.uniform(0, 0.08), period=random.choice([20, 24, 28]))
    s1 = cs["Szl1"]; fd = WF(6)
    kx(s1.root, fd - 2, 0.0); kx(s1.root, fd + 8, 0.55); kx(s1.head, fd + 8, 0.6)
    zzz("z4", (-2.2, 2.2, 2.4), fd + 12, N, (0, -6.5))
    s3 = cs["Szl3"]; kx(s3.root, fd + 4, 0.0); kx(s3.root, fd + 14, -1.3); klz(s3.root, fd + 14, 0.25)
    cuts_l([(0, (0.75, -0.9, 2.75), (0.75, 2.6, 1.45), (0.75, -0.6, 2.7), (0.75, 2.6, 1.45), 26),
            (wfr(6), (0.0, -6.2, 4.2), (0.0, 2.2, 1.2), (0.0, -5.6, 4.0), (0.0, 2.2, 1.2), 22)])

def shot5():   # drunk, they start debating politics
    cs = hall_cast(skip=(1,)); feast_hall()
    j = jan(drunk=True); place(j, (-2.75, 0.2), (-1.5, 1.2)); idle(j, 1, N); sway2(j, 1, N, amp=0.06, period=30)
    r = holo_panel("h5", (-1.5, 1.3, 2.05), (-1.5, -4.0), WF(7) - 6, 0.48)
    rp_map("h5_map", r, 0.35)
    ui_text("h5_t", "RZECZPOSPOLITA", 0, 2.35, 0.26, mat_emit("h5tm", (1.0, 0.9, 0.6), 3), r)
    point_at(j, WF(7) - 2, (-1.5, 1.3))
    for k, nm in enumerate(("Szl1", "Sarmata", "Szlachcic", "Szl0")):
        c = cs[nm]; nod_talk(c, WF(2) + k * 4, N, speed=7)
        gesture(c, WF(3) + k * 5, N, arm="R" if k % 2 else "L", speed=9, lo=0.8, hi=1.6)
    say_q("q5a", cs["Sarmata"], WF(5), (-1.5, -4.0), txt="!", col=(1.0, 0.4, 0.3), z=2.65, size=0.4)
    say_q("q5b", cs["Szl1"], WF(6), (-1.5, -4.0), txt="?", z=2.65, size=0.4)
    nod_talk(j, 4, N, speed=6)
    cuts_l([(0, (-1.5, -3.3, 2.15), (-1.5, 2.4, 1.95), (-1.5, -2.9, 2.15), (-1.5, 2.4, 2.0), 24)])

def shot6():   # the state of the country and future conquests
    cs = hall_cast(skip=(1, 5)); feast_hall()
    j = jan(drunk=True); place(j, (-3.9, 0.3), (-1.5, 1.2)); idle(j, 1, N)
    w = wojciech(drunk=True); place(w, (1.3, 0.2), (-1.5, -4)); idle(w, 1, N)
    r = holo_panel("h6", (-1.5, 1.3, 2.05), (-1.5, -4.0), 1, 0.48)
    rp_map("h6_map", r, 0.35)
    ui_text("h6_t", "KRAJ", -0.9, 2.35, 0.26, mat_emit("h6tm", (1.0, 0.9, 0.6), 3), r)
    hm = mat_emit("h6heart", (1.0, 0.2, 0.3), 4); hd = mat_emit("h6dead", (0.2, 0.2, 0.22), 1)
    for k in range(3):
        h = mesh_obj(f"h6h{k}", [((-0.12, -0.1, -0.1), (0.12, -0.08, 0.1)), ((-0.06, -0.1, -0.16), (0.06, -0.08, -0.1))], hm, r, (0.1 + k * 0.38, 0, 2.38))
        d = mesh_obj(f"h6d{k}", [((-0.12, -0.11, -0.1), (0.12, -0.09, 0.1)), ((-0.06, -0.11, -0.16), (0.06, -0.09, -0.1))], hd, r, (0.1 + k * 0.38, 0, 2.38))
        hide(d, [(1, True)] + ([(WF(2) + 6 + k * 5, False)] if k > 0 else []))
    fp = WF(5)
    arrow_grow("h6a", r, (0.4, 1.2), (1.45, 1.6), fp - 2)
    arrow_grow("h6b", r, (0.0, 0.6), (0.6, -0.1), fp + 2)
    arrow_grow("h6c", r, (-0.5, 1.5), (-1.4, 2.0), fp + 6)
    title_text("t6", "PODBOJE!", (-0.3, 0.4, 3.75), 0.5, (1.0, 0.3, 0.25), fp + 2, (0.2, -5.2))
    sabre_in_hand(w); arm_fwd(w.armR, [(fp - 4, 0.3), (fp + 2, 2.9)])
    exclaim(w, fp + 2, "!", (1, 0.3, 0.3), z=3.5)
    s = cs["Sarmata"]; goblet2(s); arm_fwd(s.armR, [(fp + 4, 0.3), (fp + 10, 2.7)])
    for c in cs.values():
        if c is not s:
            cheer(c, fp + 6 + random.randint(0, 6), N, speed=8)
    cuts_l([(0, (-1.5, -1.6, 2.75), (-1.5, 1.3, 2.75), (-1.5, -1.3, 2.75), (-1.5, 1.3, 2.75), 24),
            (0.58, (0.0, -5.4, 2.5), (-0.4, 1.6, 2.3), (0.2, -5.0, 2.5), (-0.4, 1.6, 2.3), 24)])

FIGHT = {"Wojciech": (1.35, -1.0), "Jan": (-1.35, -1.0), "Sarmata": (0.0, -0.3)}
def fighters():
    w = wojciech(drunk=True); j = jan(drunk=True); s = sarmata(drunk=True)
    for c in (w, j, s):
        c.root.location.x, c.root.location.y = FIGHT[c.name]
    return w, j, s

def shot7():   # suddenly Wojciech, Jan and one of the sarmatians...
    cs = hall_cast(skip=(1, 3, 5)); feast_hall()
    w, j, s = fighters()
    place(w, FIGHT["Wojciech"], (0.6, -6)); place(j, FIGHT["Jan"], (-0.6, -6)); place(s, FIGHT["Sarmata"], (0, -6))
    for c in (w, j, s):
        idle(c, 1, N); sway2(c, 1, N, amp=0.05, period=30)
    for c, k in ((w, 1), (j, 2), (s, 4)):
        f = WF(k)
        arm_fwd(c.armR, [(f - 2, 0.0), (f + 4, 2.9), (f + 14, 2.9), (f + 20, 0.6)])
        exclaim(c, f + 2, "!", (1, 0.3, 0.3), z=3.55)
    for c in cs.values():
        face(c, WF(4), (0, -0.6), turn=6)
    cuts_l([(0, (1.35, -3.8, 2.6), (1.35, -1.0, 2.55), (1.35, -3.5, 2.6), (1.35, -1.0, 2.55), 26),
            (wfr(2), (-1.35, -3.8, 2.6), (-1.35, -1.0, 2.55), (-1.35, -3.5, 2.6), (-1.35, -1.0, 2.55), 26),
            (wfr(4), (0.0, -3.1, 2.6), (0.0, -0.3, 2.55), (0.0, -2.8, 2.6), (0.0, -0.3, 2.55), 26)])

def shot8():   # ... got into a fight over their views on the king
    cs = hall_cast(skip=(1, 3, 5)); feast_hall()
    w, j, s = fighters()
    place(w, FIGHT["Wojciech"], FIGHT["Jan"]); place(j, FIGHT["Jan"], FIGHT["Wojciech"]); place(s, FIGHT["Sarmata"], (0, -6))
    f0 = WF(0)
    punches(w, f0, N, 6); punches(j, f0 + 3, N, 6)
    f = f0 + 2; k = 0
    while f < N - 6:
        face(s, f, FIGHT["Jan"] if k % 2 else FIGHT["Wojciech"], turn=3); arm_fwd(s.armR if k % 2 else s.armL, [(f + 3, 0.4), (f + 6, 1.6), (f + 9, 0.4)])
        f += 12; k += 1
    for k, ff in enumerate(range(f0 + 4, N - 4, 9)):
        hit_fx(f"hit8_{k}", (random.uniform(-0.7, 0.7), random.uniform(-1.1, -0.5), random.uniform(1.5, 2.2)), ff, n=8, energy=400)
    puff("dust8", (0, -0.7, 0.15), WF(3), n=5, size=0.28, rise=0.4, life=30)
    stool = mesh_obj("stool8", [((-0.3, -0.3, 0), (0.3, 0.3, 0.1)), ((-0.28, -0.28, -0.45), (-0.18, -0.18, 0)), ((0.18, 0.18, -0.45), (0.28, 0.28, 0)),
                                ((-0.28, 0.18, -0.45), (-0.18, 0.28, 0)), ((0.18, -0.28, -0.45), (0.28, -0.18, 0))], WOOD, None, (3.2, -1.6, 0.45))
    fs = WF(4)
    locs(stool, [(fs, (3.2, -1.6, 0.45)), (fs + 10, (0.8, -1.4, 3.0)), (fs + 22, (-3.4, -2.6, 0.45))]); rotx(stool, [(fs, 0), (fs + 22, 9.4)])
    gob = mesh_obj("gob8", [((-0.1, -0.1, 0), (0.1, 0.1, 0.2))], GOLD, None, (-0.9, 1.4, 0.9))
    locs(gob, [(WF(2), (-0.9, 1.4, 0.9)), (WF(2) + 12, (-2.0, -0.4, 2.6)), (WF(2) + 24, (-3.0, -2.0, 0.05))]); rotz(gob, [(WF(2), 0), (WF(2) + 24, 8)])
    kr = WF(8)
    king = bpy.data.objects.get("king")
    if king:
        ky(king, kr - 2, 0.0); ky(king, kr + 4, 0.22); ky(king, kr + 10, -0.12); ky(king, kr + 16, 0.06)
    crown = holo_root("crown8", (0.0, -0.6, 3.5), face_rz((0, -0.6), (0, -7)), kr - 2, 0.5)
    mesh_obj("crown8_m", [((-0.6, -0.05, 0), (0.6, 0.05, 0.3))] + [((x - 0.1, -0.05, 0.3), (x + 0.1, 0.05, 0.6)) for x in (-0.5, 0, 0.5)],
             mat_emit("crownm", (1.0, 0.8, 0.25), 4), crown)
    title_text("t8a", "ZA KRÓLEM!", (-1.3, -1.0, 3.85), 0.28, (0.85, 0.55, 1.0), kr, (0, -7))
    title_text("t8b", "PRZECIW!", (1.3, -1.0, 3.85), 0.28, (0.45, 1.0, 0.45), kr + 4, (0, -7))
    for c in cs.values():
        cheer(c, f0 + random.randint(4, 14), N, speed=6)
    cuts_l([(0, (0.0, -6.8, 2.5), (0.0, 0.2, 1.9), (0.0, -6.2, 2.4), (0.0, 0.2, 1.9), 24),
            (0.55, (1.5, -6.4, 2.2), (0.0, -0.6, 2.6), (1.2, -6.0, 2.2), (0.0, -0.6, 2.6), 22)])

def shot9():   # having heard his friend's memories, the sarmata tries to moralise
    porch_morning()
    s = sarmata(sleepy=True); place(s, (-0.6, -2.1), (0.7, -4.6)); sit(s, 0.47, 0.6); idle(s, 1, N, amp=0.03)
    z = szlachcic(); place(z, (0.7, -2.1), (-0.6, -2.4)); sit(z, 0.47, 0.6); idle(z, 1, N)
    stars2(s, 1, N, z=2.3)
    fm = WF(4)
    arm_fwd(s.armR, [(fm - 4, 0.2), (fm + 4, 2.95)]); nod_talk(s, fm, N, speed=7)
    r = holo_panel("h9", (-0.2, -1.5, 2.75), (0, -6), WF(5) - 4, 0.38, col=(1.0, 0.4, 0.35))
    mesh_obj("h9_gob", [((-0.3, -0.06, 0.6), (0.3, -0.04, 0.7)), ((-0.08, -0.06, 0.7), (0.08, -0.04, 1.3)), ((-0.5, -0.06, 1.3), (0.5, -0.04, 1.42)),
                        ((-0.5, -0.06, 1.42), (-0.38, -0.04, 2.2)), ((0.38, -0.06, 1.42), (0.5, -0.04, 2.2)), ((-0.5, -0.06, 1.42), (0.5, -0.04, 2.0))],
             mat_emit("h9gm", (1.0, 0.85, 0.3), 3), r)
    xm = mat_emit("h9x", (1.0, 0.15, 0.15), 5)
    for k in range(9):
        t = k / 8
        mesh_obj(f"h9x1_{k}", [((-0.1, -0.09, -0.1), (0.1, -0.07, 0.1))], xm, r, (-1.0 + 2.0 * t, 0, 0.3 + 2.2 * t))
        mesh_obj(f"h9x2_{k}", [((-0.1, -0.09, -0.1), (0.1, -0.07, 0.1))], xm, r, (1.0 - 2.0 * t, 0, 0.3 + 2.2 * t))
    ui_text("h9_t", "NIE PIJ!", 0, 2.45, 0.32, mat_emit("h9tm", (1.0, 1.0, 1.0), 3), r)
    kz(z.head, WF(2), 0.0); kz(z.head, WF(3), 0.25)          # the friend looks away, bored
    cuts_l([(0, (0.05, -5.7, 2.45), (0.05, -2.0, 2.5), (0.05, -5.3, 2.45), (0.05, -2.0, 2.5), 26),
            (0.5, (-0.4, -4.6, 2.5), (-0.45, -2.0, 2.6), (-0.4, -4.4, 2.5), (-0.45, -2.0, 2.6), 26)])

def shot10():  # ... to which the other nobleman says he must have a drink
    porch_morning()
    jug = bpy.data.objects.get("pm_jug")
    s = sarmata(sleepy=True); place(s, (-0.6, -2.1), (0.7, -2.4)); sit(s, 0.47, 0.6); idle(s, 1, N, amp=0.03)
    z = szlachcic(); place(z, (0.7, -2.1), (-0.6, -2.4)); sit(z, 0.47, 0.6); idle(z, 1, WF(6) - 14, period=24)
    stars2(s, 1, N, z=2.3)
    arm_fwd(s.armR, [(1, 2.95), (8, 2.95), (16, 0.3)])
    nod_talk(z, WF(4), WF(8), speed=6)
    fg = WF(6)
    face(z, fg - 8, (-0.27, -3.24), turn=4)
    jh = jug_in_hand(z); hide(jh, [(1, True), (fg, False)])
    if jug:
        hide(jug, [(1, False), (fg, True)])
    arm_fwd(z.armR, [(fg - 6, 0.2), (fg, 1.2)])
    face(z, fg + 6, (0.7, -6), turn=4)
    dr = WF(8)
    arm_fwd(z.armR, [(dr - 2, 1.2), (dr + 6, 1.85), (N - 4, 1.95)]); ky(z.armR, dr - 2, 0.0); ky(z.armR, dr + 6, -0.5); ky(z.armR, N, -0.5)
    kx(z.head, dr + 4, 0); kx(z.head, dr + 9, -0.38)
    face(s, WF(6), (0.7, -2.1), turn=4)
    exclaim(s, dr + 8, "?!", (1, 0.85, 0.3), z=3.4)
    hand_to_head(s, dr + 14, arm="R")
    cuts_l([(0, (0.05, -5.7, 2.45), (0.05, -2.0, 2.45), (0.05, -5.4, 2.45), (0.05, -2.0, 2.45), 26),
            (wfr(6), (0.2, -5.0, 2.55), (0.35, -2.1, 2.65), (0.2, -4.85, 2.55), (0.35, -2.1, 2.65), 30)])

def shot11():  # Krasicki mocks Sarmatian customs
    library()
    k = krasicki2(); place(k, (0, 2.3), (0, -10)); sit(k, 0.5); idle(k, 1, N, amp=0.03)
    q = mesh_obj("quill11", [((-0.015, -0.015, -0.3), (0.015, 0.015, 0.3)), ((-0.05, -0.01, 0.0), (0.05, 0.01, 0.3))], WHITE, k.armR, (0, -0.14, -0.66))
    q.rotation_euler.x = 0.4
    f, sg = 1, 1
    while f < WF(1):
        arm_fwd(k.armR, [(f, 1.0 + 0.12 * sg)]); f += 5; sg = -sg
    laugh(k, WF(1) + 2, N)
    r = memory_frame("m11", (-1.25, 1.0, 2.2), face_rz((-1.25, 1.0), (0, -4)), WF(2) - 2, 0.34)
    m = sarmata(name="SarmataM"); mini(m, r, 0.0, lz=0.0, s=0.55); goblet2(m); drink_loop(m, WF(2), N, every=16); sway2(m, WF(2), N, amp=0.12, period=16)
    title_text("t11", "SATYRA", (-1.25, 0.9, 3.5), 0.3, (1.0, 0.85, 0.3), WF(2), (0, -6))
    cuts_l([(0, (-3.0, -7.4, 3.4), (0.0, 1.8, 1.6), (-2.2, -6.6, 3.1), (0.0, 1.8, 1.7), 24),
            (0.42, (-0.5, -3.3, 2.3), (-0.5, 1.8, 2.3), (-0.5, -3.0, 2.3), (-0.5, 1.8, 2.35), 26)])

def shot12():  # comedy and caricature of the Polish nobleman
    feast_hall()
    feast_table(-6.0, 6.0, 1.0, 2.2)
    s = sarmata(drunk=True); place(s, (0.0, -0.8), (0, -6)); idle(s, 1, N); goblet2(s); arm_fwd(s.armR, [(1, 1.2)])
    pedestal((0.0, -0.8, 0), WF(0), energy=1500, height=6.0, r=1.2, world_to=0.3)
    point((0.0, -3.2, 2.6), 260, (1.0, 0.85, 0.7), 0.8)
    fr = mesh_obj("frame12", [((-1.9, 0, 0.1), (1.9, 0.15, 0.35)), ((-1.9, 0, 4.2), (1.9, 0.15, 4.45)), ((-1.9, 0, 0.1), (-1.65, 0.15, 4.45)), ((1.65, 0, 0.1), (1.9, 0.15, 4.45))],
                  GOLD, None, (0, -0.25, 0))
    pop(fr, WF(5) - 2)
    title_text("t12a", "KOMIZM", (0.0, -1.2, 4.75), 0.42, (1.0, 1.0, 0.4), WF(3), (0, -6), WF(5))
    title_text("t12b", "KARYKATURA", (0.0, -1.2, 4.75), 0.42, (1.0, 0.45, 0.3), WF(5), (0, -6))
    g = WF(5)
    for ob, sc in ((s.head, (1.8, 1.8, 1.8)), (s.body, (1.45, 1.6, 1.0))):
        ob.scale = (1, 1, 1); ob.keyframe_insert("scale", frame=1); ob.keyframe_insert("scale", frame=g)
        ob.scale = sc; ob.keyframe_insert("scale", frame=g + 8)
    nose = mesh_obj("nose12", [((-0.07, -0.33, 0.14), (0.07, -0.25, 0.28))], mat_flat("rednose", C(230, 40, 40), emit=0.4), s.head)
    pop(nose, g + 4)
    laugh_c = [szl(k) for k in range(2)]
    for k, c in enumerate(laugh_c):
        place(c, (-2.6 + 5.2 * k, -0.4), (0, -0.8)); idle(c, 1, N); point_at(c, WF(6) + k * 4, (0, -0.8)); laugh(c, WF(6) + 6, N)
    drink2(s, WF(7), dur=12)
    cuts_l([(0, (0.0, -6.2, 2.6), (0.0, -0.8, 2.35), (0.0, -5.6, 2.6), (0.0, -0.8, 2.45), 26)])

def shot13():  # ... who only wants to drink and quarrel
    cs = hall_cast(); feast_hall()
    s = cs["Sarmata"]; w = cs["Wojciech"]; goblet2(s); goblet2(w)
    for c in cs.values():
        if c not in (s, w):
            goblet2(c); drink_loop(c, 6 + random.randint(0, 12), N, every=22); sway2(c, 1, N, amp=0.1, period=26)
    drink2(s, WF(6) - 4, dur=14)
    title_text("t13a", "PIĆ", (-0.9, 2.2, 3.05), 0.36, (1.0, 0.85, 0.3), WF(7), (0, -5))
    fq = WF(10)
    stand_up(s, fq - 6, fq); stand_up(w, fq - 2, fq + 4)
    face(s, fq, (2.4, 2.75), turn=4); face(w, fq + 2, (-0.9, 2.75), turn=4)
    arm_fwd(s.armL, [(fq, 0.2), (fq + 5, 2.9)]); arm_fwd(w.armL, [(fq + 4, 0.2), (fq + 9, 2.9)])
    exclaim(s, fq + 2, "!!", (1, 0.3, 0.3), z=3.5); exclaim(w, fq + 6, "!", (1, 0.3, 0.3), z=3.5)
    title_text("t13b", "KŁÓTNIA", (0.8, 2.2, 3.75), 0.36, (1.0, 0.35, 0.3), fq + 4, (0, -5))
    cuts_l([(0, (-0.9, -0.6, 2.7), (-0.9, 2.7, 1.55), (-0.9, -0.4, 2.65), (-0.9, 2.7, 1.55), 26),
            (wfr(10), (0.6, -3.2, 3.0), (0.6, 2.4, 1.9), (0.6, -7.8, 4.4), (0.6, 2.4, 1.5), 24)])

# ===================================================================== run
globals()[f"shot{SHOT}"]()
ped_face_lights()
finish_tags()
if "--exec" in argv:      # debugging hook: run a script against the built shot
    exec(open(arg("--exec"), encoding="utf-8").read())
if "--probe" in argv:
    scn.frame_set(ONE_FRAME or 1)
    print("PROBE cam", tuple(round(v, 2) for v in CAM.matrix_world.translation), "N", N, "objects", len(bpy.data.objects))
    raise SystemExit
if "--samples" in argv:     # cloud speed knobs (keeps the look): fewer AA samples, no soft shadows
    for a_, v_ in (("taa_render_samples", arg("--samples", 12, int)), ("use_soft_shadows", False), ("shadow_ray_count", 1), ("shadow_step_count", 4)):
        try:
            setattr(scn.eevee, a_, v_)
        except (AttributeError, TypeError):
            pass
if "--percent" in argv:
    scn.render.resolution_percentage = arg("--percent", 100, int)
if PREVIEW or ONE_FRAME:
    f = ONE_FRAME or 1
    scn.frame_set(f)
    os.makedirs(os.path.join(HERE, "renders", "preview"), exist_ok=True)
    scn.render.filepath = os.path.join(HERE, "renders", "preview", f"shot_{SHOT:02d}_f{f:03d}.png")
    bpy.ops.render.render(write_still=True)
else:
    rng = arg("--frames", None)
    if rng:
        a_, b_ = rng.split("-"); scn.frame_start, scn.frame_end = int(a_), min(N, int(b_))
    outdir = os.path.join(HERE, "renders", f"shot_{SHOT:02d}")
    os.makedirs(outdir, exist_ok=True)
    im = scn.render.image_settings
    im.file_format = "JPEG"; im.quality = 92
    scn.render.filepath = os.path.join(outdir, "f_")
    bpy.ops.render.render(animation=True)
print(f"SHOT_DONE {SHOT} frames={N}")
