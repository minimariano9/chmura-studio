"""La La Land kit, part 3: the sets."""

# ===================================================================== 1) the overlook bench (after the party) - magic hour
def overlook(lamp=True, fill=1.0, wide=False):
    magic_hour(1.0)
    rim = sun(1.1, (1.0, 0.55, 0.62), 3, 180, angle=2)
    F = area((0.5, -9.5, 4.5), (0, 1.5, 1.1), 380 * fill, (0.62, 0.62, 1.0), 9, name="ovfill")
    mesh_obj("ov_ground", [{"lo": (-17, -16, -0.5), "hi": (17, 4.2, 0.0), "tile": 3}], DIRT_D)
    mesh_obj("ov_edge", [{"lo": (-17, 3.4, -0.4), "hi": (17, 4.4, 0.18), "tile": 2}], DRYG)
    mesh_obj("ov_drop", [{"lo": (-40, 4.2, -8), "hi": (40, 9, -1.4), "tile": 3}, {"lo": (-70, 9, -24), "hi": (70, 20, -6.5), "tile": 4},
                         {"lo": (-120, 20, -70), "hi": (120, 46, -19), "tile": 6}], DRYG)
    mesh_obj("ov_hill", [{"lo": (-40, -16, -0.5), "hi": (-17, 6, 3.2), "tile": 4}, {"lo": (-70, -16, -0.5), "hi": (-30, 34, 9.0), "tile": 5},
                         {"lo": (-140, -16, -0.5), "hi": (-55, 60, 22), "tile": 8}, {"lo": (17, -16, -0.8), "hi": (60, 4.2, -0.2), "tile": 4}], DRYG)
    shrubs("ov_fg", (-9, 9, -16, -9.5), n=22, z=0.0, s=(0.3, 0.9), mat=mat_flat("ovfg", C(30, 28, 34)), seed=17)
    mesh_obj("ov_fgt", [((x - 0.03, y - 0.03, 0), (x + 0.03, y + 0.03, random.uniform(0.3, 0.9))) for x, y in [(random.uniform(-9, 9), random.uniform(-16, -7)) for _ in range(140)]], mat_flat("ovfgt", C(150, 120, 90)))
    shrubs("ov_sh", (-17, 17, 3.7, 4.6), n=26, z=0.0, s=(0.25, 0.6), mat=mat_flat("ovsh", C(40, 46, 36)))
    shrubs("ov_sh2", (-40, -18, -14, 5), n=40, z=3.0, s=(0.5, 1.2), mat=mat_flat("ovsh2", C(36, 40, 34)), seed=8)
    tall_dry = [((x - 0.03, y - 0.03, 0), (x + 0.03, y + 0.03, random.uniform(0.3, 0.7))) for x, y in
                [(random.uniform(-16, 16), random.uniform(3.0, 4.3)) for _ in range(160)]]
    mesh_obj("ov_tufts", tall_dry, DRYG)
    # concrete bench + two wooden stumps (posts) + the lamp
    mesh_obj("ov_bench", [((-1.75, 1.08, 0.4), (1.75, 1.66, 0.5)), ((-1.62, 1.14, 0), (-1.24, 1.6, 0.4)), ((1.24, 1.14, 0), (1.62, 1.6, 0.4))], CONCRETE)
    mesh_obj("ov_posts", [((-5.0, 1.3, 0), (-4.35, 1.95, 1.35)), ((4.6, 1.55, 0), (5.25, 2.2, 1.15))], STUMP)
    L, gl = vintage_lamp("ov_lamp", 3.3, 3.0, 3.7, 240 if lamp else 0)
    bare_tree("ov_bare", -8.6, 3.0, 7.5, seed=4); bare_tree("ov_bare2", -12.5, 1.4, 5.5, seed=9)
    leafy_tree("ov_tree", 10.8, 3.6, 8.0, seed=5, leaf=mat_flat("ovleaf", C(28, 40, 32)), spread=1.5, clumps=20)
    valley_lights("ov_city", -3000, 3000, 160, 4200, -70, n=22000, grid=40)
    ridge("ov_mtn1", 4300, -7000, 7000, -72, 90, 210, C(58, 42, 84), emit=0.35, seed=3, step=60)
    ridge("ov_mtn2", 5600, -9000, 9000, -72, 200, 380, C(104, 74, 128), emit=0.5, seed=8, step=80)
    haze_band("ov_haze", 400, 4000, -7000, 7000, -75, 40, (0.6, 0.34, 0.5), n=6, a0=0.02)
    return dict(lamp=L, fill=F, rim=rim)

OV_BENCH_Z = 0.5          # seat top
OV_SEATS = (-0.75, 1.32), (0.78, 1.32)

# ===================================================================== 2) Griffith Observatory (night / golden afternoon)
def _dome(name, cx, cy, z0, R, mat):
    b = []; n = 10
    for k in range(n):
        za, zb = z0 + R * math.sin(k / n * math.pi / 2), z0 + R * math.sin((k + 1) / n * math.pi / 2)
        b += disc(cx, cy, R * math.cos(k / n * math.pi / 2), za, zb, step=R / 11)
    return mesh_obj(name, b, mat)

def observatory(mode="night", car_at=None):
    night_ = mode == "night"
    acc = Acc(); W = OBS_W
    acc.box(W, (-10, -7, 0), (10, 7, 10.5), tile=4)
    acc.box(W, (-3.8, -9.2, 0), (3.8, -7, 10.2), tile=4)
    acc.box(W, (-4.2, -9.6, 9.6), (4.2, -6.8, 10.8), tile=4)
    acc.box(W, (-34, -5.5, 0), (-10, 4.5, 8.2), tile=4); acc.box(W, (10, -5.5, 0), (34, 4.5, 8.2), tile=4)
    acc.box(W, (-34.4, -5.9, 8.0), (-10, 4.9, 8.7), tile=4); acc.box(W, (10, -5.9, 8.0), (34.4, 4.9, 8.7), tile=4)
    acc.box(W, (-10.4, -7.4, 10.2), (10.4, 7.4, 10.9), tile=4)
    for sx in (-1, 1):
        for a, b in disc(sx * 38.0, -0.5, 5.4, 0, 11.6, step=0.6):
            acc.box(W, a, b, tile=4)
        for a, b in disc(sx * 38.0, -0.5, 5.8, 11.3, 11.9, step=0.6):
            acc.box(W, a, b, tile=4)
    for a, b in disc(0, 0, 8.2, 10.5, 13.2, step=0.6):
        acc.box(W, a, b, tile=4)
    for a, b in disc(0, 0, 8.6, 12.9, 13.5, step=0.6):
        acc.box(W, a, b, tile=4)
    acc.box(WALK, (-50, -16, -0.6), (50, 14, 0.0), tile=2)
    for i in range(4):
        acc.box(WALK, (-5 + i * 0.1, -10.6 - i * 0.5, -0.6), (5 - i * 0.1, -9.2 - i * 0.5, 0.0 - i * 0.12), tile=2)
    acc.flush("obs")
    _dome("obs_dome", 0, 0, 13.4, 8.0, DOME); _dome("obs_domeL", -38, -0.5, 11.8, 5.2, DOME); _dome("obs_domeR", 38, -0.5, 11.8, 5.2, DOME)
    mesh_obj("obs_lantern", [((-0.6, -0.6, 21.2), (0.6, 0.6, 22.2)), ((-0.15, -0.15, 22.2), (0.15, 0.15, 23.0))], DOME)
    xs = list(np.arange(-31.5, -11.5, 2.6)) + list(np.arange(12.5, 32.5, 2.6))
    mesh_obj("obs_slits", [((x - 0.4, -5.6, 1.2), (x + 0.4, -5.52, 6.8)) for x in xs], SLIT_W if night_ else GLASS_DARK)
    mesh_obj("obs_slitgrid", [((x - 0.42, -5.64, z), (x + 0.42, -5.6, z + 0.07)) for x in xs for z in np.arange(1.8, 6.8, 0.6)], mat_flat("obsgrid", C(120, 110, 90)))
    mesh_obj("obs_fins", [((x - 0.14, -5.95, 0.4), (x + 0.14, -5.5, 7.9)) for x in [v - 1.3 for v in xs] + [-10.9, 10.9, 33.6, -33.6]], W)
    door = mat_layers("obsdoor", 8, 16, lambda x, y: C(60, 50, 30) if x % 4 == 0 or y % 4 == 0 else C(140, 110, 60),
                      (lambda x, y: (0, 0, 0) if x % 4 == 0 or y % 4 == 0 else (1.0, 0.72, 0.38)) if night_ else None, emit=3.5)
    mesh_obj("obs_door", [((-1.8, -9.3, 0), (1.8, -9.2, 5.4))], door)
    mesh_obj("obs_doorframe", [((-2.1, -9.4, 0), (-1.8, -9.2, 5.7)), ((1.8, -9.4, 0), (2.1, -9.2, 5.7)), ((-2.1, -9.4, 5.4), (2.1, -9.2, 5.8))], mat_flat("obsframe", C(60, 56, 50)))
    t = text3d("obs_txt", "GRIFFITH  OBSERVATORY", (0, -9.68, 8.4), 0.55, mat_flat("obstxt", C(70, 70, 70)), rot=(math.pi / 2, 0, 0))
    mesh_obj("obs_lawn", [{"lo": (-70, -80, -0.75), "hi": (70, -16, -0.15), "tile": 3}], LAWN)
    mesh_obj("obs_path", [{"lo": (-3.2, -80, -0.75), "hi": (3.2, -16, -0.1), "tile": 2}, {"lo": (-70, -33, -0.75), "hi": (70, -29, -0.1), "tile": 2}], WALK)
    mesh_obj("obs_hedges", [((sx * 4.5 - 1.2, -26, -0.2), (sx * 4.5 + 1.2, -17, 0.7)) for sx in (-1, 1)] +
             [((sx * 18 - 6, -27, -0.2), (sx * 18 + 6, -18, 0.6)) for sx in (-1, 1)], mat_flat("hedge", C(40, 70, 40)))
    cypress("obs_cyp1", -6.0, -10.8, 9.5); cypress("obs_cyp2", 6.0, -10.8, 9.5)
    lamps = []
    for sx in (-1, 1):
        for y in (-20, -34, -48):
            L, gl = vintage_lamp(f"obs_l{sx}{-y}", sx * 4.6, y, 3.6, 140 if night_ else 0, (0.95, 0.95, 1.0))
            lamps.append(L)
    for i in range(8):
        pine(f"obs_pine{i}", -60 + i * 3 + random.uniform(-2, 2), 12 + random.uniform(0, 14), random.uniform(10, 15), seed=40 + i)
        pine(f"obs_pineR{i}", 48 + i * 3 + random.uniform(-2, 2), 10 + random.uniform(0, 14), random.uniform(10, 15), seed=60 + i)
    mesh_obj("obs_hillback", [{"lo": (-200, 14, -2), "hi": (200, 140, 14), "tile": 8}], DRYG)
    if night_:
        blue_hour(0.95)
        sun(0.25, (0.55, 0.65, 1.0), 40, 160)
        for sx in (-1, 0, 1):
            spot((sx * 16, -34, 0.6), (sx * 14, -4, 7), 9000, (0.82, 0.88, 1.0), 40, 0.5, 0.3, True, name=f"obs_up{sx}")
        spot((0, -26, 0.5), (0, -8, 16), 7000, (0.85, 0.9, 1.0), 30, 0.5, 0.3, True, name="obs_upc")
    else:
        golden(1.0)
        sun(3.6, (1.0, 0.86, 0.66), 18, -125)
    if car_at:
        convertible("obs_car", car_at[0], car_at[1], car_at[2], lights=False)
    return lamps

def griffith_hill():
    """the hillside below the observatory with the wooden park bench (after the audition)"""
    # the observatory lawn stops at the brow of the hill (it used to run flat to the horizon and hide the city)
    for ob in [o for o in bpy.data.objects if o.name.split(".")[0] in ("obs_lawn", "obs_path", "obs_hedges") or o.name.startswith(("obs_l-148", "obs_l148"))]:
        bpy.data.objects.remove(ob, do_unlink=True)
    mesh_obj("obs_lawn", [{"lo": (-70, -34, -0.75), "hi": (70, -16, -0.15), "tile": 3}], LAWN)
    mesh_obj("obs_path", [{"lo": (-3.2, -34, -0.75), "hi": (3.2, -16, -0.1), "tile": 2}, {"lo": (-70, -33, -0.75), "hi": (-30, -29, -0.1), "tile": 2},
                          {"lo": (-12, -33, -0.75), "hi": (70, -29, -0.1), "tile": 2}], WALK)
    mesh_obj("obs_hedges", [((sx * 4.5 - 1.2, -26, -0.2), (sx * 4.5 + 1.2, -17, 0.7)) for sx in (-1, 1)] +
             [((12, -27, -0.2), (24, -18, 0.6))], mat_flat("hedge", C(40, 70, 40)))
    # the hillside falls away in rough terraces to the basin 60 m below
    steps = []
    for k in range(12):
        y1 = -34 - k * 9; z1 = -0.6 - (k + 1) ** 1.35 * 2.3
        steps.append({"lo": (-160, y1 - 9.5, z1 - 6), "hi": (120, y1, z1), "tile": 5})
    mesh_obj("gh_hillside", steps, DRYG)
    for k in range(12):
        y1 = -34 - k * 9; z1 = -0.6 - (k + 1) ** 1.35 * 2.3
        shrubs(f"gh_slsh{k}", (-120, 90, y1 - 8.5, y1 - 0.5), n=18, z=z1, s=(0.6, 2.0), mat=mat_flat("ghsl", C(74, 86, 50)), seed=26 + k)
    for i in range(10):
        y = -40 - i * 9; z = -0.6 - (i + 1) ** 1.35 * 2.3
        pine(f"gh_slp{i}", -80 + i * 17 + random.uniform(-4, 4), y - 3, random.uniform(9, 14), z0=z, seed=90 + i)
    mesh_obj("gh_knoll", [{"lo": (-30, -32, -0.6), "hi": (-12, -16, 0.0), "tile": 3}], DIRT_D)
    r = root_at("gh_bench", (-21.0, -24.0, 0.0), -0.5)
    mesh_obj("gh_bw", [((-1.1, -0.25, 0.45), (1.1, 0.25, 0.52)), ((-1.1, 0.22, 0.55), (1.1, 0.3, 0.68)), ((-1.1, 0.22, 0.75), (1.1, 0.3, 0.88)),
                       ((-1.1, 0.22, 0.95), (1.1, 0.3, 1.06))], mat_flat("benchg", C(64, 74, 54)), r)
    mesh_obj("gh_bl", [((-1.0, -0.25, 0), (-0.86, 0.3, 1.1)), ((0.86, -0.25, 0), (1.0, 0.3, 1.1))], mat_flat("benchl", C(44, 44, 46)), r)
    leafy_tree("gh_oak", -33, -22, 8.5, seed=21, spread=1.4, clumps=22)
    pine("gh_pine1", -6, -24, 15, seed=22); pine("gh_pine2", 4, -30, 12, seed=23)
    # Los Angeles spread out in the basin below: endless low blocks, a downtown cluster of towers, golden haze
    _pre = set(bpy.data.objects.keys())
    la_city("gh_city", -1300, 700, -1700, -150, step=40, seed=8, mode="day", tall=0.03, palm_p=0.25, downtown=(-330, -760, 150))
    for _o in bpy.data.objects:
        if _o.name not in _pre and _o.parent is None:
            _o.location.z -= 68
    mesh_obj("gh_basin", [{"lo": (-3000, -3500, -69), "hi": (3000, -140, -68.2), "tile": 8}], mat_flat("ghbasin", C(150, 140, 120)))
    haze_band("gh_haze", -300, -1600, -3000, 3000, -70, 120, (1.0, 0.82, 0.62), n=7, a0=0.035)
    ridge("gh_mtn1", -2100, -4000, 4000, -70, 120, 260, C(150, 120, 120), emit=0.35, seed=5, step=80)
    ridge("gh_mtn2", -2900, -5000, 5000, -70, 260, 480, C(170, 150, 160), emit=0.45, seed=6, step=100)
    shrubs("gh_sh2", (-29, -12, -32, -27), n=12, z=0.0, s=(0.3, 0.7), mat=mat_flat("ghsh2", C(90, 100, 60)), seed=25)
    return r

# seats in the bench's own frame (rz -0.5): +-0.45 along the seat, 0.12 in front of its centre line
GH_SEATS = tuple((-21.0 + lx * math.cos(-0.5) - (-0.12) * math.sin(-0.5), -24.0 + lx * math.sin(-0.5) + (-0.12) * math.cos(-0.5)) for lx in (-0.45, 0.45))

# ===================================================================== 3) planetarium + the dance among the stars
def planetarium():
    dark_room(0.12, (0.02, 0.03, 0.08))
    mesh_obj("pl_floor", [{"lo": (-16, -16, -0.3), "hi": (16, 16, 0.0), "tile": 2}], mat_flat("plcarpet", C(30, 34, 60)))
    wall = []
    for k in range(64):
        a0 = k / 64 * 2 * math.pi
        x, y = 13.5 * math.cos(a0), 13.5 * math.sin(a0)
        wall.append(((x - 0.75, y - 0.75, 0), (x + 0.75, y + 0.75, 3.0)))
    mesh_obj("pl_wall", wall, mat_flat("plwall", C(40, 36, 44)))
    mesh_obj("pl_trim", [((13.3 * math.cos(k / 64 * 6.283) - 0.7, 13.3 * math.sin(k / 64 * 6.283) - 0.7, 2.9), (13.3 * math.cos(k / 64 * 6.283) + 0.7, 13.3 * math.sin(k / 64 * 6.283) + 0.7, 3.05)) for k in range(64)],
             mat_emit("pltrim", (1.0, 0.7, 0.35), 2.5))
    seats = []; backs = []
    for ring in range(4):
        rr = 5.0 + ring * 1.9
        n = int(2 * math.pi * rr / 0.9)
        for k in range(n):
            a = k / n * 2 * math.pi
            if abs(math.sin(a)) < 0.12 and math.cos(a) < 0:
                continue
            x, y = rr * math.cos(a), rr * math.sin(a)
            seats.append(((x - 0.3, y - 0.3, 0.4), (x + 0.3, y + 0.3, 0.5)))
            bx, by = (rr + 0.3) * math.cos(a), (rr + 0.3) * math.sin(a)
            backs.append(((bx - 0.28, by - 0.28, 0.5), (bx + 0.28, by + 0.28, 1.05)))
    mesh_obj("pl_seats", seats + backs, VELVET_R)
    # the star projector (dumbbell)
    mesh_obj("pl_proj", [((-0.3, -0.3, 0), (0.3, 0.3, 2.2)), ((-0.6, -0.6, 0), (0.6, 0.6, 0.4))], mat_r("projm", C(60, 62, 70), 0.3))
    for sx in (-1, 1):
        _dome(f"pl_ball{sx}", sx * 1.0, 0, 2.2, 0.75, mat_r("projball", C(40, 42, 50), 0.3)).rotation_euler.y = 0
    mesh_obj("pl_projl", [((sx * 1.0 + 0.7 * math.cos(a) - 0.04, 0.7 * math.sin(a) - 0.04, 2.5 + 0.3 * math.cos(a * 3)), (sx * 1.0 + 0.7 * math.cos(a) + 0.04, 0.7 * math.sin(a) + 0.04, 2.58 + 0.3 * math.cos(a * 3)))
                          for sx in (-1, 1) for a in np.linspace(0, 6.2, 14)], STARF)
    st = star_field_dome("pl_stars", (0, 0, 2.0), 12.8, n=2600, zmin=0.08, seed=3)
    # nebulae: soft clusters of faint pixel blocks hugging the dome (a single flat slab read as a floating glass sheet)
    neb = [mat_emit(f"plneb{i}", c, 0.9, alpha=0.05) for i, c in enumerate([(0.5, 0.3, 1.0), (0.2, 0.5, 1.0), (1.0, 0.4, 0.8)])]
    rn = random.Random(44)
    for i, m in enumerate(neb):
        try:
            m.surface_render_method = "BLENDED"
        except (AttributeError, TypeError):
            pass
        a0 = i * 2.1 + 0.4; bl = []
        for _ in range(46):
            a = a0 + rn.gauss(0, 0.22); el = 0.75 + rn.gauss(0, 0.12)
            R = 12.2; cx, cy, cz = R * math.cos(el) * math.cos(a), R * math.cos(el) * math.sin(a), 2.0 + R * math.sin(el)
            s = rn.uniform(0.35, 0.9)
            bl.append(((cx - s, cy - s, cz - s * 0.6), (cx + s, cy + s, cz + s * 0.6)))
        o = mesh_obj(f"pl_neb{i}", bl, m); o.visible_shadow = False
    point((0, 0, 9), 120, (0.4, 0.5, 1.0), 3.0).data.use_shadow = False
    return st

def star_space(floor_z=0.0):
    """open space full of stars, cloud floor under the dancers (planetarium dream)"""
    sky3([(0.0, (0.06, 0.1, 0.3)), (0.2, (0.02, 0.03, 0.12)), (0.5, (0.0, 0.0, 0.03))], 1.0)
    st = star_field_dome("sp_stars", (0, 0, -20), 60, n=4200, zmin=-0.2, seed=7)
    cloud_bank("sp_cl1", 0, 2, floor_z - 0.2, 14, 10, n=60, seed=5)
    cloud_bank("sp_cl2", 0, 18, floor_z - 1.5, 30, 10, n=40, seed=6)
    cloud_bank("sp_cl3", 0, -8, floor_z - 0.6, 10, 3, n=20, seed=7, mats=(CLOUD_B2, CLOUD_B2))
    area((0, -6, 6), (0, 2, 1.2), 900, (0.5, 0.62, 1.0), 6, name="spkey")
    area((0, 8, 4), (0, 0, 1.2), 500, (0.7, 0.5, 1.0), 5, name="sprim")
    return st

# ===================================================================== 4) Lipton's - the Christmas restaurant
def lipton(xmas=True, piano_at=(3.6, 5.2, math.pi / 2)):
    dark_room(0.35, (0.1, 0.06, 0.04))
    WALLR = mat_tex("liptonwall", 8, 8, None, 0.04, lambda x, y: C(200, 160, 80) if (x % 4 == 1 and y % 4 == 1) else C(110, 26, 32))
    mesh_obj("lp_floor", [{"lo": (-10, -8, -0.2), "hi": (10, 10, 0.0), "tile": 1.5}], PARQ)
    mesh_obj("lp_walls", [{"lo": (-10, 9.8, 0), "hi": (10, 10.2, 4.4), "tile": 1.5}, {"lo": (-10.2, -8, 0), "hi": (-9.8, 10, 4.4), "tile": 1.5},
                          {"lo": (9.8, -8, 0), "hi": (10.2, 10, 4.4), "tile": 1.5}], WALLR)
    mesh_obj("lp_wains", [{"lo": (-9.8, 9.6, 0), "hi": (9.8, 9.8, 1.2), "tile": 1}, {"lo": (-9.8, -8, 0), "hi": (-9.6, 9.8, 1.2), "tile": 1},
                          {"lo": (9.6, -8, 0), "hi": (9.8, 9.8, 1.2), "tile": 1}], WOOD_W)
    mesh_obj("lp_ceil", [((-10.2, -8, 4.4), (10.2, 10.2, 4.6))] + [((-10, y - 0.15, 4.1), (10, y + 0.15, 4.4)) for y in range(-7, 10, 3)], mat_flat("lpceil", C(50, 30, 22)))
    # front wall with windows and the door, a night street outside
    fw = [((-10, -8.2, 0), (-7.6, -7.8, 4.4)), ((-5.2, -8.2, 0), (-3.6, -7.8, 4.4)), ((3.6, -8.2, 0), (5.2, -7.8, 4.4)), ((8.0, -8.2, 0), (10, -7.8, 4.4)),
          ((-10, -8.2, 3.1), (10, -7.8, 4.4)), ((-3.6, -8.2, 0), (3.6, -7.8, 1.0)), ((5.2, -8.2, 0), (8.0, -7.8, 1.0))]
    mesh_obj("lp_front", [{"lo": a, "hi": b, "tile": 1.5} for a, b in fw], WALLR)
    mesh_obj("lp_glass", [((-3.6, -8.05, 1.0), (3.6, -7.95, 3.1)), ((5.2, -8.05, 1.0), (8.0, -7.95, 3.1))], mat_emit("lpglass", (0.1, 0.14, 0.3), 0.5, alpha=0.35))
    mesh_obj("lp_door", [((-7.6, -8.1, 0), (-5.2, -7.9, 3.0))], mat_flat("lpdoor", C(70, 40, 26)))
    LPN = mat_emit("lpname", (1.0, 0.75, 0.4), 3)
    text3d("lp_name", "LIPTON'S", (0.0, -7.7, 3.6), 0.42, LPN, rot=(math.pi / 2, 0, math.pi))
    mesh_obj("lp_out", [((-30, -24, -1), (30, -23.8, 14))], mat_emit("lpout", (0.04, 0.06, 0.16), 1.0))
    palms("lp_outpalm", [(-8, -18), (6, -20), (16, -17)], (8, 12), seed=3)
    for i, (x, m) in enumerate(((-12, NEON_PK), (2, NEON_BL), (12, NEON_RD))):
        mesh_obj(f"lp_outneon{i}", [((x - 1.2, -22, 4), (x + 1.2, -21.9, 4.4))], m)
    # booths along the left wall
    for i, y in enumerate((-5.0, -1.8, 1.4, 4.6)):
        mesh_obj(f"lp_booth{i}", [((-9.6, y - 1.3, 0), (-7.2, y - 0.8, 0.5)), ((-9.6, y - 1.3, 0.5), (-7.2, y - 1.1, 1.4)),
                                 ((-9.6, y + 0.8, 0), (-7.2, y + 1.3, 0.5)), ((-9.6, y + 1.1, 0.5), (-7.2, y + 1.3, 1.4))], RED_LEATH)
        candle_table(f"lp_bt{i}", -8.4, y, 0.55, 0.75)
    for i, (x, y) in enumerate(((-4.0, -4.6), (-1.4, -3.2), (-4.2, -0.6), (-1.0, 0.6), (-4.0, 3.4), (0.9, -3.6), (6.4, 0.2), (6.8, -3.2))):
        candle_table(f"lp_t{i}", x, y, 0.5, 0.75, light=i < 5)
        chair(f"lp_c{i}a", x - 0.75, y, math.pi / 2); chair(f"lp_c{i}b", x + 0.75, y, -math.pi / 2)
    # bar (right front)
    mesh_obj("lp_bar", [((6.0, -7.4, 0), (9.6, -6.4, 1.1)), ((5.9, -7.5, 1.1), (9.7, -6.3, 1.18))], WOOD_W)
    mesh_obj("lp_shelf", [((9.5, -7.6, 1.5), (9.8, -2.0, 1.56)), ((9.5, -7.6, 2.2), (9.8, -2.0, 2.26))], WOOD_W)
    mesh_obj("lp_bottles", [((9.55, y - 0.05, z), (9.7, y + 0.05, z + 0.32)) for y in np.arange(-7.4, -2.2, 0.3) for z in (1.56, 2.26)],
             [mat_r("bottle", C(80, 140, 70), 0.1)])
    # Christmas
    if xmas:
        xmas_tree("lp_tree", 7.8, 8.0, 0.0, h=3.6)
        for i, (p0, p1) in enumerate((((-9.7, 9.6, 3.9), (9.7, 9.6, 3.9)), ((-9.6, -7.7, 3.9), (-9.6, 9.6, 3.9)), ((9.6, -7.7, 3.9), (9.6, 9.6, 3.9)))):
            garland(f"lp_gar{i}", p0, p1, sag=0.25, n=60, size=0.05)
            garland(f"lp_garG{i}", p0, p1, sag=0.35, n=30, mat=mat_flat("garg", C(40, 90, 50)), size=0.12)
        for i, x in enumerate((-6, -2, 2, 6)):
            mesh_obj(f"lp_wreath{i}", [((x - 0.4 + 0.1 * k, 9.55, 2.3 + (0.35 if k in (0, 7) else 0)), (x - 0.3 + 0.1 * k, 9.6, 2.42 + (0.35 if k in (0, 7) else 0))) for k in range(8)] +
                     [((x - 0.45, 9.55, 2.4), (x - 0.35, 9.6, 2.9)), ((x + 0.35, 9.55, 2.4), (x + 0.45, 9.6, 2.9)), ((x - 0.35, 9.55, 2.85), (x + 0.35, 9.6, 2.95))],
                     mat_flat("wreathg", C(40, 100, 50)))
            mesh_obj(f"lp_bow{i}", [((x - 0.12, 9.5, 2.3), (x + 0.12, 9.55, 2.45))], REDCLOTH)
    lamps = []
    for i, (x, y) in enumerate(((-5, -4), (-1, -1), (-5, 3), (2, 2), (6, -2), (3, 7))):
        mesh_obj(f"lp_pend{i}", [((x - 0.02, y - 0.02, 3.3), (x + 0.02, y + 0.02, 4.1)), ((x - 0.3, y - 0.3, 3.15), (x + 0.3, y + 0.3, 3.35))], mat_flat("pend", C(40, 30, 20)))
        mesh_obj(f"lp_pbulb{i}", [((x - 0.15, y - 0.15, 3.05), (x + 0.15, y + 0.15, 3.15))], WARM_BULB)
        L = point((x, y, 2.9), 160, (1.0, 0.68, 0.4), 0.4); lamps.append(L)
    area((0, -6, 4.2), (0, 2, 1), 500, (1.0, 0.75, 0.55), 6, name="lpfill")
    px, py, prz = piano_at
    grand_piano("lp_piano", px, py, 0.0, prz)
    return dict(lamps=lamps, piano=(px, py, prz), mats=[WARM_BULB, XMAS, LPN] + XMAS_C)

# ===================================================================== 5) LA streets at night (palms, neon, low buildings)
def la_street(night=True, x0=-70, x1=70, marquee=None, seed=4, cars=True, sky_fn=None):
    if night:
        (sky_fn or blue_hour)(0.55)
        sun(0.2, (0.55, 0.65, 1.0), 35, 150)
    else:
        la_day(1.0); sun(3.8, (1.0, 0.95, 0.86), 50, -40)
    mesh_obj("st_road", [{"lo": (x0, -6, -0.4), "hi": (x1, 6, 0.0), "tile": 3}], ASPH)
    mesh_obj("st_lanes", [((x, -0.1, 0.0), (x + 3, 0.1, 0.012)) for x in np.arange(x0, x1, 6)], LANE)
    mesh_obj("st_walk", [{"lo": (x0, 6, -0.4), "hi": (x1, 10, 0.15), "tile": 1}, {"lo": (x0, -10, -0.4), "hi": (x1, -6, 0.15), "tile": 1}], WALK)
    rnd = random.Random(seed); acc = Acc(); signs = []
    for side in (1, -1):
        x = x0
        while x < x1:
            w = rnd.choice([8, 10, 12, 14]); h = rnd.choice([5, 6, 8, 10, 13])
            y0 = 10 if side > 0 else -10 - 10
            acc.box(rnd.choice(FAC_NIGHT if night else FAC_DAY), (x + 0.2, y0, 0), (x + w - 0.2, y0 + 10, h), tile=24)
            acc.box(ROOF_F, (x + 0.3, y0 + 0.3, h), (x + w - 0.3, y0 + 9.7, h + 0.6))
            sh = SHOPS[rnd.randrange(4)]
            fy = 10 if side > 0 else -10
            acc.box(sh, (x + 0.6, fy - 0.1 * side if side > 0 else fy - 0.02, 0.15), (x + w - 0.6, fy + 0.02 if side > 0 else fy + 0.1, 3.2), tile=6)
            if night and rnd.random() < 0.6:
                signs.append((x + w / 2, fy - 0.25 * side, rnd.uniform(3.8, min(h - 0.6, 5.5)), rnd.choice([NEON_PK, NEON_BL, NEON_TQ, NEON_YL, NEON_RD]),
                              rnd.choice(["BAR", "DINER", "MOTEL", "JAZZ", "CAFE", "TACOS", "VINYL", "OPEN"])))
            x += w
    acc.flush("st_b")
    for i, (sx, sy, sz, m, txt) in enumerate(signs):
        neon_sign(f"st_neon{i}", txt, (sx, sy, sz), 0.7, m, 0.0 if sy > 0 else math.pi)
    P = [(x, 7.6) for x in np.arange(x0 + 4, x1, 13)] + [(x + 6, -7.6) for x in np.arange(x0 + 4, x1, 13)]
    palms("st_palms", P, (11, 16), seed)
    lamps = []
    for i, x in enumerate(np.arange(x0 + 8, x1, 22)):
        lamps.append(street_lamp(x, 7.2, (0, -1), 7.0, True, 380 if night else 0, f"st_lamp{i}", cone=night, light=night))
        lamps.append(street_lamp(x + 11, -7.2, (0, 1), 7.0, True, 380 if night else 0, f"st_lampS{i}", cone=night, light=night))
    if cars:
        for i, x in enumerate(np.arange(x0 + 6, x1, 17)):
            la_car(f"st_park{i}", x, 4.6, math.pi / 2, lit=False)
            la_car(f"st_parkS{i}", x + 8, -4.6, -math.pi / 2, lit=False)
    if marquee:
        mq = marquee
        mesh_obj("st_mq", [((mq[0] - 5, 9.2, 3.4), (mq[0] + 5, 11, 4.6))], mat_flat("mq", C(30, 30, 34)))
        bulbs = [((mq[0] + dx - 0.06, 9.12, 3.4 + dz - 0.06), (mq[0] + dx + 0.06, 9.2, 3.4 + dz + 0.06)) for dx in np.arange(-4.9, 5.0, 0.35) for dz in (0.0, 1.2)]
        mesh_obj("st_mqb", bulbs, WARM_BULB)
        text3d("st_mqt", mq[1], (mq[0], 9.1, 4.0), 0.45, mat_emit("mqt", (1, 0.9, 0.7), 3), rot=(math.pi / 2, 0, 0))
    return lamps

# ===================================================================== 6) the coffee shop on the studio lot
def studio_lot_bg(y=16, sun_=True):
    acc = Acc()
    for i, x in enumerate((-30, -6, 18)):
        acc.box(mat_flat("stage", C(222, 206, 172)), (x, y, 0), (x + 22, y + 20, 13), tile=6)
        acc.box(mat_flat("stageroof", C(170, 160, 140)), (x - 0.3, y - 0.3, 13), (x + 22.3, y + 20.3, 13.6))
    acc.flush("lot_bg")
    for i, x in enumerate((-30, -6, 18)):
        text3d(f"lot_no{i}", f"STAGE {i + 4}", (x + 11, y - 0.05, 10.5), 1.2, mat_flat("stagetxt", C(60, 50, 40)), rot=(math.pi / 2, 0, 0))
    wt = (6, y + 30)
    mesh_obj("lot_tower", [((wt[0] + sx * 3 - 0.2, wt[1] + sy * 3 - 0.2, 0), (wt[0] + sx * 3 + 0.2, wt[1] + sy * 3 + 0.2, 22)) for sx in (-1, 1) for sy in (-1, 1)] +
             [((wt[0] - 4.2, wt[1] - 4.2, 22), (wt[0] + 4.2, wt[1] + 4.2, 29)), ((wt[0] - 3, wt[1] - 3, 29), (wt[0] + 3, wt[1] + 3, 31))],
             mat_flat("watert", C(190, 196, 204)))
    text3d("lot_twt", "STUDIO", (wt[0], wt[1] - 4.25, 25.5), 1.6, mat_flat("wttxt", C(40, 70, 140)), rot=(math.pi / 2, 0, 0))
    palms("lot_palms", [(-16, y - 4), (-2, y - 5), (14, y - 4), (30, y - 5)], (10, 14), 7)
    mesh_obj("lot_ground", [{"lo": (-80, y - 12, -0.3), "hi": (80, y + 80, 0.0), "tile": 4}], ASPH)

def cafe():
    la_day(1.0); sun(3.2, (1.0, 0.95, 0.85), 40, -150)
    mesh_obj("cf_floor", [{"lo": (-6, -6, -0.2), "hi": (6, 5, 0.0), "tile": 1.0}], CHECK)
    mesh_obj("cf_wallL", [{"lo": (-6.2, -6, 0), "hi": (-6.0, 5, 3.6), "tile": 2}], STUCCO_P[0])
    back = [((-6, 4.8, 0), (-1.5, 5.0, 3.6)), ((3.5, 4.8, 0), (6, 5.0, 3.6)), ((-1.5, 4.8, 0), (3.5, 5.0, 0.9)), ((-1.5, 4.8, 2.8), (3.5, 5.0, 3.6))]
    mesh_obj("cf_back", [{"lo": a, "hi": b, "tile": 2} for a, b in back], STUCCO_P[0])
    mesh_obj("cf_win", [((-1.5, 4.85, 0.9), (3.5, 4.95, 2.8))], mat_emit("cfwin", (0.85, 0.9, 1.0), 0.5, alpha=0.15))
    mesh_obj("cf_winf", [((-1.55, 4.75, 0.85), (3.55, 4.82, 0.95)), ((-1.55, 4.75, 2.75), (3.55, 4.82, 2.85)), ((0.95, 4.75, 0.9), (1.05, 4.82, 2.8))], WHITE_W)
    mesh_obj("cf_ceil", [((-6.2, -6, 3.6), (6.2, 5.2, 3.8))], WHITE_W)
    mesh_obj("cf_counter", [((-4.5, 0.6, 0), (3.0, 1.4, 1.0)), ((-4.6, 0.5, 1.0), (3.1, 1.5, 1.08))], [WOOD_W])
    mesh_obj("cf_counterf", [((-4.5, 0.58, 0.1), (3.0, 0.6, 0.9))], mat_tex("cftile", 8, 8, None, 0.03, lambda x, y: C(40, 100, 110) if (x + y) % 2 else C(230, 230, 220)))
    mesh_obj("cf_case", [((-3.9, 0.7, 1.08), (-1.9, 1.4, 1.6))], mat_emit("cfcase", (0.9, 0.95, 1.0), 0.6, alpha=0.2))
    mesh_obj("cf_cakes", [((-3.7 + i * 0.4, 0.9, 1.12), (-3.45 + i * 0.4, 1.2, 1.3)) for i in range(5)],
             [mat_flat("cake", C(220, 150, 120))])
    mesh_obj("cf_back_c", [((-4.5, 3.3, 0), (3.0, 4.0, 0.95)), ((-4.6, 3.2, 0.95), (3.1, 4.1, 1.02))], WOOD_W)
    mesh_obj("cf_esp", [((-1.2, 3.4, 1.02), (0.4, 3.95, 1.6)), ((-1.0, 3.3, 1.1), (0.2, 3.4, 1.2))], CHROME)
    mesh_obj("cf_espd", [((-1.25, 3.38, 1.55), (0.45, 3.42, 1.62))], mat_flat("espred", C(180, 30, 30)))
    for i in range(6):
        coffee_cup(f"cf_cup{i}", None, (1.0 + (i % 3) * 0.2, 3.5 + (i // 3) * 0.2, 1.02))
    mesh_obj("cf_menu", [((-4.2, 4.7, 1.7), (-0.5, 4.78, 3.2))], mat_flat("menub", C(30, 34, 32)))
    for i, line in enumerate(["KAWA", "LATTE", "ESPRESSO"]):
        text3d(f"cf_menut{i}", line, (-2.35, 4.66, 2.9 - i * 0.45), 0.28, mat_flat("chalk", C(236, 236, 226), emit=0.3), rot=(math.pi / 2, 0, 0))
    for i, (y, col) in enumerate(((-4.5, C(200, 50, 50)), (-2.0, C(50, 90, 170)), (0.5, C(230, 180, 50)))):
        mesh_obj(f"cf_poster{i}", [((-5.98, y, 1.4), (-5.94, y + 1.6, 3.0))], mat_tex(f"cfp{i}", 8, 12, None, 0.0,
                 (lambda cc: lambda x, yy: C(20, 20, 24) if yy in (0, 11) or x in (0, 7) else (cc if yy < 7 else C(240, 230, 210)))(col)))
    for i, (x, y) in enumerate(((-3.5, -3.0), (0.5, -3.6), (3.6, -1.8))):
        candle_table(f"cf_t{i}", x, y, 0.45, 0.75, cloth=False, candle=False)
        chair(f"cf_ch{i}a", x - 0.7, y, math.pi / 2, CHROME); chair(f"cf_ch{i}b", x + 0.7, y, -math.pi / 2, CHROME)
    mesh_obj("cf_door", [((5.95, -2.2, 0), (6.05, 0.2, 2.8))], mat_emit("cfdoor", (0.9, 0.95, 1.0), 0.6, alpha=0.25))
    mesh_obj("cf_wallR", [{"lo": (6.0, -6, 0), "hi": (6.2, -2.2, 3.6), "tile": 2}, {"lo": (6.0, 0.2, 0), "hi": (6.2, 5, 3.6), "tile": 2},
                          {"lo": (6.0, -2.2, 2.8), "hi": (6.2, 0.2, 3.6), "tile": 2}], STUCCO_P[0])
    for i, x in enumerate((-3, 0, 3)):
        mesh_obj(f"cf_pend{i}", [((x - 0.25, 0.75, 2.9), (x + 0.25, 1.25, 3.05)), ((x - 0.02, 0.98, 3.05), (x + 0.02, 1.02, 3.6))], mat_flat("cfpend", C(30, 80, 80)))
        point((x, 1.0, 2.7), 90, (1.0, 0.85, 0.65), 0.3)
    area((0, -5, 3.4), (0, 1, 1.2), 600, (1.0, 0.96, 0.9), 6, name="cffill")
    studio_lot_bg(16)

CAFE_BARISTA = (-1.0, 2.3)

# ===================================================================== 7) the studio backlot
def backlot():
    la_day(1.0); sun(4.0, (1.0, 0.94, 0.84), 46, -50)
    mesh_obj("bl_road", [{"lo": (-8, -60, -0.3), "hi": (8, 80, 0.0), "tile": 3}], ASPH)
    mesh_obj("bl_walk", [{"lo": (-11, -60, -0.3), "hi": (-8, 80, 0.12), "tile": 1}, {"lo": (8, -60, -0.3), "hi": (11, 80, 0.12), "tile": 1}], WALK)
    rnd = random.Random(12)
    styles = [(C(150, 70, 50), C(230, 220, 200), 9), (C(220, 200, 150), C(120, 80, 50), 6), (C(196, 196, 186), C(80, 80, 90), 11),
              (C(120, 140, 170), C(240, 240, 240), 8), (C(170, 120, 80), C(60, 40, 30), 5)]
    k = 0
    for side in (-1, 1):
        y = -50
        while y < 70:
            w = rnd.choice([8, 10, 12]); wall, trim, h = rnd.choice(styles)
            fx = side * 11.0
            fac = facade_lit(f"blf{k}", wall, trim, lit_p=0.0, cool_p=0.0, seed=k + 3, emit=0.0)
            mesh_obj(f"bl_fac{k}", [{"lo": (fx - 0.15 if side < 0 else fx, y, 0), "hi": (fx if side < 0 else fx + 0.15, y + w - 0.3, h), "tile": 24}], fac)
            braces = [((fx + side * 0.2 + side * d - 0.06, y + w / 2 - 0.06, 0), (fx + side * 0.2 + side * d + 0.06, y + w / 2 + 0.06, h * (1 - d / 4))) for d in (0.5, 1.5, 2.5)]
            braces += [((fx + side * 0.1 - 0.05 if side < 0 else fx + 0.1, y + 0.4, 0), (fx + side * 3.2 if side > 0 else fx - 0.1, y + 0.5, 0.15))]
            mesh_obj(f"bl_br{k}", braces, WOOD)
            mesh_obj(f"bl_cor{k}", [((fx - 0.4 if side < 0 else fx, y, h - 0.4), (fx if side < 0 else fx + 0.4, y + w - 0.3, h))], mat_flat(f"blt{k}", trim))
            y += w; k += 1
    studio_lot_bg(84)
    # film set: lights, camera, chairs
    for i, (x, y) in enumerate(((-5.5, 22), (5.0, 26), (-4.0, 30))):
        mesh_obj(f"bl_light{i}", [((x - 0.03, y - 0.03, 0), (x + 0.03, y + 0.03, 2.6)), ((x - 0.4, y - 0.4, 0), (x + 0.4, y + 0.4, 0.05)),
                                  ((x - 0.35, y - 0.25, 2.5), (x + 0.35, y + 0.25, 3.0))], mat_flat("filmlight", C(30, 30, 30)))
        mesh_obj(f"bl_lightf{i}", [((x - 0.3, y - 0.27, 2.55), (x + 0.3, y - 0.25, 2.95))], mat_emit("filmlf", (1.0, 0.95, 0.85), 6))
    cr = root_at("bl_cam", (2.0, 18, 0))
    mesh_obj("bl_camb", [((-0.05, -0.05, 0), (0.05, 0.05, 1.4)), ((-0.6, -0.6, 0), (0.6, 0.6, 0.06)), ((-0.25, -0.5, 1.4), (0.25, 0.3, 1.8)),
                         ((-0.18, -0.75, 1.5), (0.18, -0.5, 1.72)), ((-0.25, 0.3, 1.6), (0.25, 0.32, 2.0)), ((-0.15, 0.32, 1.75), (0.15, 0.35, 1.85))], BLACKP, cr)
    for i, x in enumerate((4.5, 5.5)):
        mesh_obj(f"bl_dchair{i}", [((x - 0.3, 14, 0), (x + 0.3, 14.5, 0.45)), ((x - 0.3, 14.45, 0.45), (x + 0.3, 14.5, 1.0)),
                                   ((x - 0.3, 14, 0.45), (x + 0.3, 14.45, 0.5))], [mat_flat("dchair", C(40, 40, 40))])
        mesh_obj(f"bl_dchairc{i}", [((x - 0.28, 14.5, 0.6), (x + 0.28, 14.52, 0.95))], mat_flat("dchairc", C(40, 60, 140)))
    gc = root_at("bl_cart", (-6.5, 6, 0), 0.1)
    mesh_obj("bl_cartb", [((-0.7, -1.2, 0.3), (0.7, 1.2, 0.7)), ((-0.65, -0.3, 0.7), (0.65, 0.1, 1.1)), ((-0.7, -1.3, 2.0), (0.7, 1.2, 2.1)),
                          ((-0.65, -1.2, 0.7), (-0.6, -1.15, 2.0)), ((0.6, -1.2, 0.7), (0.65, -1.15, 2.0)), ((-0.65, 1.1, 0.7), (-0.6, 1.15, 2.0)), ((0.6, 1.1, 0.7), (0.65, 1.15, 2.0))], WHITE_W, gc)
    mesh_obj("bl_cartw", [((sx - 0.1, wy - 0.25, 0), (sx + 0.1, wy + 0.25, 0.5)) for sx in (-0.65, 0.65) for wy in (-0.8, 0.8)], BLACK, gc)

# ===================================================================== 8) the pool party (80s cover band)
def party():
    magic_hour(0.45)
    sun(0.25, (0.7, 0.5, 1.0), 30, 160)
    mesh_obj("pt_deck", [{"lo": (-20, -14, -0.3), "hi": (20, 10, 0.0), "tile": 1.2}], WALK)
    mesh_obj("pt_lawn", [{"lo": (-60, -60, -0.35), "hi": (60, 40, -0.05), "tile": 3}], LAWN)
    mesh_obj("pt_pool", [((-6, -6, -1.2), (6, 2, -0.15))], POOLW)
    mesh_obj("pt_coping", [((-6.4, -6.4, -0.2), (6.4, -6.0, 0.06)), ((-6.4, 2.0, -0.2), (6.4, 2.4, 0.06)), ((-6.4, -6.0, -0.2), (-6.0, 2.0, 0.06)),
                           ((6.0, -6.0, -0.2), (6.4, 2.0, 0.06))], WHITE_W)
    # the water: rippled turquoise surface just below the coping, lit from below
    POOLS = mat_tex("poolsurf", 24, 16, None, 0.04, lambda x, y: random.choice([C(60, 200, 230), C(80, 215, 240), C(40, 170, 215)]) if (x + 2 * y) % 7 else C(170, 240, 255), emit=0.9)
    wv = mesh_obj("pt_water", [((-6.3, -6.0, -0.32), (6.05, 2.0, -0.26))], POOLS)
    lin_keys(True)
    wv.keyframe_insert("location", frame=1); wv.location.x += 0.25; wv.keyframe_insert("location", frame=200); wv.location.x -= 0.25
    lin_keys(False)
    PL = point((0, -2, -0.5), 600, (0.2, 0.9, 1.0), 4.0); PL.data.use_shadow = False
    house = [((-16, 6, 0), (8, 18, 3.6)), ((-12, 8, 3.6), (4, 18, 7.0)), ((-16.3, 5.7, 3.4), (8.3, 18.3, 3.8)), ((-12.3, 7.7, 6.9), (4.3, 18.3, 7.3))]
    mesh_obj("pt_house", [{"lo": a, "hi": b, "tile": 3} for a, b in house], STUCCO_W)
    mesh_obj("pt_glass", [((-15, 5.95, 0.2), (7, 6.0, 3.3)), ((-11, 7.95, 3.9), (3, 8.0, 6.7))], mat_emit("ptglass", (1.0, 0.78, 0.5), 2.4))
    mesh_obj("pt_mull", [((x - 0.06, 5.9, 0.2), (x + 0.06, 5.95, 3.3)) for x in np.arange(-15, 7.1, 2.2)] + [((x - 0.06, 7.9, 3.9), (x + 0.06, 7.95, 6.7)) for x in np.arange(-11, 3.1, 2.0)], BLACKP)
    cols = [mat_emit(f"ptbulb{i}", c, 9) for i, c in enumerate([(1, 0.3, 0.4), (0.3, 1, 0.5), (0.3, 0.6, 1), (1, 0.85, 0.3), (1, 0.4, 1)])]
    for i, (p0, p1) in enumerate((((-12, -10, 4.0), (12, 4, 4.2)), ((12, -10, 4.0), (-12, 4, 4.2)), ((-12, -10, 4.0), (12, -10, 4.0)), ((-12, 4, 4.0), (12, 4, 4.0)))):
        string_lights(f"pt_sl{i}", p0, p1, 0.8, 40, cols)
    for i, (x, y) in enumerate(((-12, -10), (12, -10), (-12, 4), (12, 4))):
        mesh_obj(f"pt_pole{i}", [((x - 0.06, y - 0.06, 0), (x + 0.06, y + 0.06, 4.2))], BLACKP)
    palms("pt_palms", [(-18, -4), (-17, 8), (16, -8), (18, 6), (-24, 14), (24, 16)], (9, 13), 4)
    # little stage with the band
    # raised wooden band stage (the old flat dark slab read as a drained pool)
    mesh_obj("pt_stage", [{"lo": (7.5, -12, 0), "hi": (14, -6.5, 0.4), "tile": 1}],
             mat_tex("ptstage", 16, 8, None, 0.05, lambda x, y: C(96, 62, 38) if y % 2 == 0 else C(150, 104, 64)))
    mesh_obj("pt_stagef", [((7.45, -12.05, 0.05), (14.05, -11.95, 0.36)), ((7.45, -6.55, 0.05), (14.05, -6.45, 0.36)),
                           ((7.45, -12.05, 0.05), (7.55, -6.45, 0.36)), ((13.95, -12.05, 0.05), (14.05, -6.45, 0.36))], mat_flat("ptstagefr", C(60, 36, 24)))
    mesh_obj("pt_stagel", [((7.4, -12.1, 0.4), (14.1, -12.0, 0.44)), ((7.4, -6.5, 0.4), (14.1, -6.4, 0.44)),
                           ((7.4, -12.1, 0.4), (7.5, -6.4, 0.44)), ((14.0, -12.1, 0.4), (14.1, -6.4, 0.44))], mat_emit("ptstagel", (1.0, 0.75, 0.4), 3))
    mesh_obj("pt_steps", [((6.7, -10.2, 0), (7.5, -8.6, 0.14)), ((7.0, -10.2, 0.14), (7.5, -8.6, 0.28))], mat_flat("ptstep", C(110, 72, 44)))
    drum_kit("pt_drums", 12.6, -7.4, 0.0)
    for i, (x, y, c) in enumerate(((8.5, -7.0, (1, 0.2, 0.6)), (13.5, -11.5, (0.2, 0.6, 1)), (10.5, -6.6, (0.4, 1, 0.6)))):
        spot((x, y, 4.2), (10.5, -9.5, 0.6), 1800, c, 40, 0.4, 0.2, False, name=f"ptspot{i}")
    for i in range(6):
        candle_table(f"pt_tb{i}", random.choice([-16, -14, 15]), -12 + i * 3.5, 0.4, 0.9, cloth=False, light=False)
    area((0, -16, 6), (0, -2, 1), 400, (0.7, 0.6, 1.0), 10, name="ptfill")
    return PL

# ===================================================================== 9) the jazz club (Sebastian takes Mia; later SEB'S)
def jazz_club(sign=None, piano_at=(1.6, 6.0, 0.55), audience=True):
    dark_room(0.12, (0.04, 0.03, 0.05))
    mesh_obj("jz_floor", [{"lo": (-11, -8, -0.2), "hi": (11, 11, 0.0), "tile": 1.2}], PARQ)
    mesh_obj("jz_stage", [{"lo": (-9, 3.5, 0), "hi": (9, 11, 0.4), "tile": 1.2}], mat_flat("jzstage", C(40, 28, 22)))
    curt_r = [((x - 0.25, 10.4 + 0.15 * (int(x * 2) % 2), 0.4), (x + 0.25, 10.8, 5.6)) for x in np.arange(-8.8, -0.2, 0.5)]
    curt_b = [((x - 0.25, 10.4 + 0.15 * (int(x * 2) % 2), 0.4), (x + 0.25, 10.8, 5.6)) for x in np.arange(0.2, 8.9, 0.5)]
    mesh_obj("jz_curtR", curt_r, VELVET_R); mesh_obj("jz_curtB", curt_b, VELVET_B)
    mesh_obj("jz_walls", [{"lo": (-11.2, -8, 0), "hi": (-11, 11, 6), "tile": 2}, {"lo": (11, -8, 0), "hi": (11.2, 11, 6), "tile": 2},
                          {"lo": (-11, 10.8, 0), "hi": (11, 11, 6), "tile": 2}, {"lo": (-11, -8.2, 0), "hi": (11, -8, 6), "tile": 2}], BRICK)
    mesh_obj("jz_ceil", [((-11.2, -8.2, 6), (11.2, 11.2, 6.2))], BLACKP)
    for i, x in enumerate(np.arange(-7, 7.1, 3.5)):
        mesh_obj(f"jz_can{i}", [((x - 0.25, 4.0, 5.6), (x + 0.25, 4.5, 6.0))], BLACKP)
        mesh_obj(f"jz_canl{i}", [((x - 0.2, 3.98, 5.62), (x + 0.2, 4.02, 5.98))], mat_emit("jzteal", (0.3, 0.9, 1.0), 6))
    spot((-4, 2.5, 5.6), (-4, 10.6, 2.5), 2600, (1.0, 0.25, 0.35), 45, 0.5, 0.3, False, name="jzred")
    spot((4, 2.5, 5.6), (4, 10.6, 2.5), 2600, (0.2, 0.35, 1.0), 45, 0.5, 0.3, False, name="jzblue")
    px, py, prz = piano_at
    grand_piano("jz_piano", px, py, 0.4, prz)
    double_bass("jz_bass", -1.6, 8.2, 0.3)
    drum_kit("jz_drums", -5.6, 8.6, 0.2)
    mic_stand("jz_mic1", -3.6, 6.0, 0.4); mic_stand("jz_mic2", 5.8, 6.4, 0.4)
    if audience:
        mesh_obj("jz_banq", [((-10.8, -7.8, 0), (10.8, -6.6, 0.5)), ((-10.8, -8.0, 0.5), (10.8, -7.6, 1.5)),
                             ((-10.8, -7.8, 0), (-9.6, 2.5, 0.5)), ((-11.0, -7.8, 0.5), (-10.6, 2.5, 1.5))], TUFT)
        for i, (x, y) in enumerate(((-6, -4.5), (-2.5, -3.8), (1.2, -4.6), (4.8, -3.6), (8.0, -4.8), (-8.2, -1.2), (-4.2, -0.6), (6.4, -0.8), (2.6, -1.4))):
            candle_table(f"jz_t{i}", x, y, 0.38, 0.72, cloth=False, light=i % 2 == 0)
    ch = root_at("jz_chand", (8.4, -2.0, 4.6))
    for k in range(4):
        rr = 0.9 - k * 0.18
        mesh_obj(f"jz_chr{k}", [((rr * math.cos(a) - 0.04, rr * math.sin(a) - 0.04, -k * 0.25), (rr * math.cos(a) + 0.04, rr * math.sin(a) + 0.04, -k * 0.25 + 0.3))
                               for a in np.linspace(0, 6.2, 18)], mat_emit("chandw", (1.0, 0.8, 0.55), 5), ch)
    point((8.4, -2.0, 4.0), 220, (1.0, 0.75, 0.45), 0.5)
    if sign:
        neon_sign("jz_sign", sign, (0, 10.3, 5.0), 0.8, NEON_YL, 0.0, plate=False)
        note_obj("jz_signnote", (2.6, 10.3, 4.85), NEON_YL, None, 1.6)
    area((0, -5, 5.5), (0, 4, 1), 260, (0.7, 0.6, 0.8), 8, name="jzfill")
    return (px, py, prz)

# ===================================================================== 10) the old cinema (Rialto-style)
SCREEN_IMG = None
def cinema(film=True):
    global SCREEN_IMG
    dark_room(0.08, (0.04, 0.02, 0.02))
    mesh_obj("cn_floor", [{"lo": (-10, -14, -0.2), "hi": (10, 12, 0.0), "tile": 1.5}], mat_flat("cncarpet", C(90, 20, 28)))
    walls = mat_tex("cnwall", 8, 8, None, 0.03, lambda x, y: C(150, 110, 60) if x == 0 else C(90, 34, 36))
    mesh_obj("cn_walls", [{"lo": (-10.2, -14, 0), "hi": (-10, 12, 8), "tile": 2}, {"lo": (10, -14, 0), "hi": (10.2, 12, 8), "tile": 2},
                          {"lo": (-10, 12, 0), "hi": (10, 12.2, 8), "tile": 2}, {"lo": (-10, -14.2, 0), "hi": (10, -14, 8), "tile": 2}], walls)
    mesh_obj("cn_ceil", [((-10.2, -14.2, 8), (10.2, 12.2, 8.3))], mat_flat("cnceil", C(60, 30, 26)))
    mesh_obj("cn_prosc", [((-7.4, 11.6, 0.8), (-6.6, 12.0, 7.4)), ((6.6, 11.6, 0.8), (7.4, 12.0, 7.4)), ((-7.4, 11.6, 6.8), (7.4, 12.0, 7.6))], GOLDF)
    mesh_obj("cn_curt", [((x - 0.2, 11.7 + 0.1 * (k % 2), 0.8), (x + 0.2, 11.9, 6.8)) for k, x in enumerate(list(np.arange(-6.5, -5.2, 0.35)) + list(np.arange(5.4, 6.6, 0.35)))], VELVET_R)
    mesh_obj("cn_stage", [((-7.4, 10.4, 0), (7.4, 12, 0.8))], mat_flat("cnstage", C(60, 30, 24)))
    if film:
        def px(x, y):
            if y > 11:
                return C(70, 70, 76)
            if y > 6:
                return C(150, 150, 156) if (x - 16) ** 2 + (y - 9) ** 2 > 3 else C(230, 230, 230)
            if 9 <= x <= 22 and 3 <= y <= 5:
                return C(30, 30, 34)
            return C(90, 90, 94)
        SCREEN_IMG = mat_layers("cnscreen", 32, 14, px, lambda x, y: px(x, y), emit=1.8)
        scr = SCREEN_IMG
    else:
        scr = SCREEN_W
    S = mesh_obj("cn_screen", [((-5.2, 11.55, 1.6), (5.2, 11.6, 6.4))], scr)
    seats, backs, arms = [], [], []
    for row in range(10):
        y = 6.5 - row * 1.6; z = row * 0.12
        for x in list(np.arange(-8.4, -1.3, 0.7)) + list(np.arange(1.4, 8.5, 0.7)):
            seats.append(((x - 0.28, y - 0.3, z + 0.38), (x + 0.28, y + 0.2, z + 0.48)))
            backs.append(((x - 0.28, y + 0.2, z + 0.38), (x + 0.28, y + 0.32, z + 1.05)))
        mesh_obj(f"cn_riser{row}", [((-9.8, y - 0.8, -0.2), (9.8, y + 0.8, z))], mat_flat("cncarpet", C(90, 20, 28)))
    mesh_obj("cn_seats", seats + backs, VELVET_R)
    mesh_obj("cn_booth", [((-1.2, -14.05, 5.6), (1.2, -13.95, 6.6))], mat_emit("cnbooth", (1.0, 0.9, 0.7), 4))
    beam = light_shaft("cn_beam", (0, -13.9, 6.1), (0, 11.5, 4.0), 5.4, (0.85, 0.88, 1.0), 0.012, layers=2, r_start=0.3)
    for i, y in enumerate((-10, -4, 2, 8)):
        for sx in (-1, 1):
            mesh_obj(f"cn_sconce{i}{sx}", [((sx * 9.95 - 0.1, y - 0.2, 3.6), (sx * 9.95 + 0.1, y + 0.2, 4.2))], WARM_BULB)
    sc = [point((sx * 9.3, y, 3.9), 25, (1.0, 0.7, 0.4), 0.3) for y in (-10, -4, 2, 8) for sx in (-1, 1)]
    SL = area((0, 9, 4), (0, -6, 1.5), 700, (0.75, 0.8, 1.0), 6, name="cnscreenlight")
    return dict(screen=S, beam=beam, sconces=sc, screen_light=SL)

def film_burn(f0, center=(0.6, 11.5, 4.2), grow=24):
    """the film melts: an orange ring eats the picture from the middle"""
    ring = mesh_obj("burn_ring", disc(0, 0, 1.0, -0.02, 0.0, 0.08), mat_emit("burnr", (1.0, 0.5, 0.1), 9), None, center)
    hole = mesh_obj("burn_hole", disc(0, 0, 0.82, -0.04, -0.02, 0.08), mat_flat("burnh", C(250, 246, 236), emit=2.5), None, center)
    for ob, k in ((ring, 1.0), (hole, 1.0)):
        ob.rotation_euler.x = math.pi / 2
        ob.scale = (0, 0, 0); ob.keyframe_insert("scale", frame=1); ob.keyframe_insert("scale", frame=f0)
        ob.scale = (0.3, 0.3, 0.3); ob.keyframe_insert("scale", frame=f0 + 6)
        ob.scale = (5.5, 5.5, 5.5); ob.keyframe_insert("scale", frame=f0 + grow)
    sparks("burnsp", None, center, f0, f0 + grow, every=1, spread=1.2)

# ===================================================================== 11) the dinner with Greg
def _table_setting(name, places, z):
    """plates, cutlery, wine glasses (stem + bowl with wine), water tumblers at (x, y, side) places"""
    plates, cut, stems, wine_r, wine_w, bowls, water = [], [], [], [], [], [], []
    for i, (x, y, sd) in enumerate(places):
        plates.append(((x - 0.18, y - 0.18, z), (x + 0.18, y + 0.18, z + 0.02)))
        cut += [((x - 0.26, y - 0.14, z), (x - 0.23, y + 0.14, z + 0.012)), ((x + 0.23, y - 0.14, z), (x + 0.26, y + 0.14, z + 0.012))]
        gx, gy = x + 0.3, y - sd * 0.2
        stems.append(((gx - 0.012, gy - 0.012, z), (gx + 0.012, gy + 0.012, z + 0.13)))
        stems.append(((gx - 0.045, gy - 0.045, z), (gx + 0.045, gy + 0.045, z + 0.01)))
        bowls.append(((gx - 0.06, gy - 0.06, z + 0.13), (gx + 0.06, gy + 0.06, z + 0.27)))
        (wine_r if i % 3 != 1 else wine_w).append(((gx - 0.052, gy - 0.052, z + 0.135), (gx + 0.052, gy + 0.052, z + 0.19)))
        water.append(((gx + 0.12, gy + sd * 0.12 - 0.04, z), (gx + 0.2, gy + sd * 0.12 + 0.04, z + 0.13)))
    mesh_obj(name + "_pl", plates, WHITE_W)
    mesh_obj(name + "_cut", cut, CHROME)
    mesh_obj(name + "_stem", stems, GLASS_T)
    mesh_obj(name + "_bowl", bowls, GLASS_T)
    mesh_obj(name + "_wr", wine_r, WINE_R)
    if wine_w:
        mesh_obj(name + "_ww", wine_w, WINE_W)
    mesh_obj(name + "_wat", water, GLASS_T)

GLASS_T = mat_emit("glass_t", (0.85, 0.9, 0.95), 0.25, alpha=0.3)
WINE_R = mat_flat("wine_r", C(90, 10, 24), emit=0.15)
WINE_W = mat_flat("wine_w", C(230, 210, 140), emit=0.3)

def dinner_room():
    """an upscale steakhouse: walnut panelling, white linen, pools of warm light on every table, the room sinks into brown dark"""
    dark_room(0.06, (0.05, 0.03, 0.02))
    WALNUT = mat_tex("walnut", 8, 16, None, 0.06, lambda x, y: C(34, 20, 13) if x % 4 == 0 else random.choice([C(70, 42, 26), C(62, 37, 22), C(78, 47, 29)]))
    WAIN = mat_tex("wainsc", 8, 8, None, 0.04, lambda x, y: C(30, 18, 12) if (x % 4 == 0 or y % 4 == 0) else C(58, 34, 22))
    mesh_obj("dn_floor", [{"lo": (-10, -8, -0.2), "hi": (10, 10, 0.0), "tile": 1.4}],
             mat_tex("dncarpet", 8, 8, None, 0.04, lambda x, y: C(52, 24, 20) if (x + y) % 4 else C(70, 40, 26)))
    walls = [{"lo": (-10, 9.8, 1.0), "hi": (10, 10, 4.4), "tile": 2}, {"lo": (-10.2, -8, 1.0), "hi": (-10, 10, 4.4), "tile": 2},
             {"lo": (10, -8, 1.0), "hi": (10.2, 10, 4.4), "tile": 2}, {"lo": (-10, -8.2, 1.0), "hi": (10, -8, 4.4), "tile": 2}]
    mesh_obj("dn_walls", walls, WALNUT)
    mesh_obj("dn_wain", [{"lo": (-10, 9.8, 0), "hi": (10, 10, 1.0), "tile": 1}, {"lo": (-10.2, -8, 0), "hi": (-10, 10, 1.0), "tile": 1},
                         {"lo": (10, -8, 0), "hi": (10.2, 10, 1.0), "tile": 1}, {"lo": (-10, -8.2, 0), "hi": (10, -8, 1.0), "tile": 1}], WAIN)
    trim = mat_flat("dntrim", C(26, 15, 10))
    mesh_obj("dn_rail", [((-10, 9.72, 0.95), (10, 9.8, 1.06)), ((-9.92, -8, 0.95), (-9.84, 10, 1.06)), ((9.84, -8, 0.95), (9.92, 10, 1.06)),
                         ((-10, 9.7, 4.2), (10, 9.8, 4.4)), ((-9.95, -8, 4.2), (-9.85, 10, 4.4)), ((9.85, -8, 4.2), (9.95, 10, 4.4))], trim)
    mesh_obj("dn_ceil", [((-10.2, -8.2, 4.4), (10.2, 10.2, 4.6))], mat_flat("dnceil", C(30, 20, 14)))
    # framed dark paintings + brass sconces along the walls
    art = [mat_tex(f"dnart{i}", 8, 6, None, 0.08, (lambda c: lambda x, y: C(*c) if 0 < x < 7 and 0 < y < 5 else C(150, 120, 60))(c))
           for i, c in enumerate([(60, 40, 34), (40, 46, 44), (70, 52, 36)])]
    for i, x in enumerate((-6.5, -1.5, 3.5, 8.0)):
        mesh_obj(f"dn_art{i}", [((x - 0.9, 9.74, 1.8), (x + 0.9, 9.8, 3.1))], art[i % 3])
    for i, y in enumerate((-4.0, 1.5, 6.5)):
        for sx in (-1, 1):
            mesh_obj(f"dn_art{i}{sx}", [((sx * 9.97 - 0.03, y - 0.9, 1.8), (sx * 9.97 + 0.03, y + 0.9, 3.1))], art[(i + 1) % 3])
    sconces = [(x, 9.72) for x in (-4.0, 1.0, 6.0)] + [(sx * 9.9, y) for y in (-1.2, 4.0) for sx in (-1, 1)]
    mesh_obj("dn_sconce", [((x - 0.1, y - 0.1, 2.3), (x + 0.1, y + 0.1, 2.6)) for x, y in sconces], WARM_BULB)
    for i, (x, y) in enumerate(sconces):
        point((x * 0.97, y * 0.97, 2.5), 18, (1.0, 0.6, 0.3), 0.15)
    # recessed downlights in the ceiling
    mesh_obj("dn_dl", [((x - 0.12, y - 0.12, 4.38), (x + 0.12, y + 0.12, 4.4)) for x in np.arange(-7.5, 7.6, 3.0) for y in np.arange(-5, 8.1, 3.25)], WARM_BULB)
    # the main table (Mia, Greg and his friends)
    mesh_obj("dn_table", [((-1.7, 0.95, 0.72), (1.7, 3.05, 0.78)), ((-1.7, 0.92, 0.4), (1.7, 0.95, 0.78)), ((-1.7, 3.05, 0.4), (1.7, 3.08, 0.78)),
                          ((-1.73, 0.92, 0.4), (-1.7, 3.08, 0.78)), ((1.7, 0.92, 0.4), (1.73, 3.08, 0.78)), ((-0.15, 1.85, 0), (0.15, 2.15, 0.72))], TABLECL)
    _table_setting("dn_set", [(x, y, sd) for x in (-1.0, 0.0, 1.0) for y, sd in ((1.3, 1), (2.7, -1))], 0.78)
    mesh_obj("dn_carafe", [((0.42, 1.92, 0.78), (0.58, 2.08, 1.08)), ((0.47, 1.97, 1.08), (0.53, 2.03, 1.2))], GLASS_T)
    mesh_obj("dn_carw", [((0.44, 1.94, 0.79), (0.56, 2.06, 0.95))], WINE_R)
    mesh_obj("dn_shrimp", [((-0.62, 1.94, 0.78), (-0.46, 2.1, 0.98))], GLASS_T)
    mesh_obj("dn_shrimpf", [((-0.6, 1.96, 0.92), (-0.48, 2.08, 1.03))], mat_flat("shrimp", C(240, 140, 100), emit=0.2))
    mesh_obj("dn_bread", [((-0.2, 1.95, 0.78), (0.05, 2.05, 0.86))], mat_flat("bread", C(190, 130, 70)))
    for i, x in enumerate((-0.95, 0.95)):
        mesh_obj(f"dn_cand{i}", [((x - 0.035, 1.97, 0.78), (x + 0.035, 2.03, 1.0))], WHITE_W)
        mesh_obj(f"dn_flame{i}", [((x - 0.02, 1.98, 1.0), (x + 0.02, 2.02, 1.07))], CANDLE_F)
    point((0, 2, 1.25), 35, (1, 0.6, 0.3), 0.2)
    spot((0.0, 2.0, 4.3), (0.0, 2.0, 0.8), 520, (1.0, 0.8, 0.58), 55, 0.6, 0.2, True, name="dn_main")
    # the other tables: white linen islands in the dark, each under its own downlight, with diners
    others = [(-6.2, -3.4), (6.6, -0.8), (-6.4, 2.6), (6.4, 3.2), (-4.6, 7.0), (4.6, 7.0), (0.0, 7.6)]
    k = 0
    for i, (x, y) in enumerate(others):
        mesh_obj(f"dn_t{i}", [((x - 0.8, y - 0.55, 0.72), (x + 0.8, y + 0.55, 0.78)), ((x - 0.8, y - 0.58, 0.42), (x + 0.8, y - 0.55, 0.78)),
                               ((x - 0.8, y + 0.55, 0.42), (x + 0.8, y + 0.58, 0.78)), ((x - 0.1, y - 0.1, 0), (x + 0.1, y + 0.1, 0.72))], TABLECL)
        _table_setting(f"dn_s{i}", [(x - 0.35, y - 0.3, 1), (x + 0.05, y + 0.3, -1)], 0.78)
        mesh_obj(f"dn_tc{i}", [((x - 0.03, y - 0.03, 0.78), (x + 0.03, y + 0.03, 0.92)), ((x - 0.018, y - 0.018, 0.92), (x + 0.018, y + 0.018, 0.97))], CANDLE_F)
        spot((x, y, 4.3), (x, y, 0.8), 260, (1.0, 0.78, 0.55), 50, 0.6, 0.2, False, name=f"dn_dl{i}")
        for sd in (-1, 1):
            chair(f"dn_ch{i}{sd}", x, y + sd * 0.95, 0.0 if sd > 0 else math.pi, m=mat_flat("dnleath", C(50, 28, 20)))
            if i < 6:
                c = extra(880 + k, ("diner1", "diner2", "diner3", "guest4", "guest5")[k % 5], (x, y + sd * 0.95, 0)); k += 1
                seat_char(c, x, y + sd * 0.95, 0.0 if sd > 0 else math.pi, 0.5)
                (laugh if k % 3 == 0 else nod_talk)(c, random.randint(1, 30), N)
    # bar along the back with backlit bottles
    mesh_obj("dn_bar", [((-9.8, 8.6, 0), (-6.4, 9.6, 1.1)), ((-9.9, 8.5, 1.1), (-6.3, 9.7, 1.18))], WALNUT)
    mesh_obj("dn_shelf", [((-9.8, 9.7, 1.6), (-6.4, 9.75, 2.9))], mat_emit("dnshelf", (1.0, 0.62, 0.3), 0.35))
    mesh_obj("dn_bottles", [((x - 0.05, 9.6, z), (x + 0.05, 9.7, z + 0.32)) for x in np.arange(-9.6, -6.5, 0.18) for z in (1.62, 2.22)],
             [mat_flat("btl1", C(40, 70, 40)), mat_flat("btl2", C(110, 60, 20)), mat_flat("btl3", C(30, 30, 40))])
    area((0, -6, 4.2), (0, 2, 1), 140, (1.0, 0.8, 0.6), 7, name="dnfill")

# ===================================================================== 12) Sebastian's flat (surprise dinner, the fight)
def apartment(night=True, green=False):
    dark_room(0.2, (0.06, 0.06, 0.1)) if night else la_day(0.6)
    if green:      # the surprise dinner / the fight: teal-green walls, sheer curtains over the window wall
        WALLA = mat_tex("aptwallg", 8, 8, None, 0.03, lambda x, y: C(40, 120, 100) if x % 4 else C(32, 104, 88))
    else:
        WALLA = mat_tex("aptwall", 8, 8, None, 0.03, lambda x, y: C(196, 170, 140) if x % 4 else C(180, 154, 124))
    mesh_obj("ap_floor", [{"lo": (-8, -6, -0.2), "hi": (8, 8, 0.0), "tile": 1.5}], PARQ)
    mesh_obj("ap_walls", [{"lo": (-8, 7.8, 0), "hi": (-2, 8, 3.4), "tile": 2}, {"lo": (2, 7.8, 0), "hi": (8, 8, 3.4), "tile": 2},
                          {"lo": (-2, 7.8, 0), "hi": (2, 8, 0.9), "tile": 2}, {"lo": (-2, 7.8, 2.7), "hi": (2, 8, 3.4), "tile": 2},
                          {"lo": (-8.2, -6, 0), "hi": (-8, 8, 3.4), "tile": 2}, {"lo": (8, -6, 0), "hi": (8.2, 8, 3.4), "tile": 2}], WALLA)
    mesh_obj("ap_ceil", [((-8.2, -6, 3.4), (8.2, 8.2, 3.6))], WHITE_W)
    mesh_obj("ap_view", [((-30, 30, -10), (30, 30.2, 20))], mat_emit("apview", (0.03, 0.04, 0.12) if night else (0.6, 0.75, 0.95), 1.0))
    if night:
        valley_lights("ap_city", -60, 60, 32, 200, -12, n=2500, grid=20)
    mesh_obj("ap_winf", [((-2.05, 7.75, 0.85), (2.05, 7.82, 0.95)), ((-2.05, 7.75, 2.65), (2.05, 7.82, 2.75)), ((-0.05, 7.75, 0.9), (0.05, 7.82, 2.7))], WHITE_W)
    mesh_obj("ap_table", [((-1.2, 0.6, 0.74), (1.2, 1.8, 0.8)), ((-1.1, 0.7, 0), (-0.98, 0.82, 0.74)), ((0.98, 0.7, 0), (1.1, 0.82, 0.74)),
                          ((-1.1, 1.58, 0), (-0.98, 1.7, 0.74)), ((0.98, 1.58, 0), (1.1, 1.7, 0.74))], WOOD_W)
    mesh_obj("ap_cloth", [((-1.0, 0.65, 0.8), (1.0, 1.75, 0.81))], TABLECL)
    mesh_obj("ap_plates", [((x - 0.22, 1.0, 0.81), (x + 0.22, 1.4, 0.83)) for x in (-0.6, 0.6)], WHITE_W)
    mesh_obj("ap_food", [((x - 0.12, 1.08, 0.83), (x + 0.12, 1.32, 0.88)) for x in (-0.6, 0.6)], mat_flat("food", C(170, 90, 50)))
    for i, x in enumerate((-0.15, 0.15)):
        mesh_obj(f"ap_cand{i}", [((x - 0.035, 1.17, 0.81), (x + 0.035, 1.23, 1.15))], WHITE_W)
        mesh_obj(f"ap_fl{i}", [((x - 0.02, 1.18, 1.15), (x + 0.02, 1.22, 1.22))], CANDLE_F)
    CL = point((0, 1.2, 1.45), 45, (1.0, 0.6, 0.3), 0.15)
    chair("ap_ch1", -1.6, 1.2, math.pi / 2); chair("ap_ch2", 1.6, 1.2, -math.pi / 2)
    upright_piano("ap_piano", -5.4, 7.1, 0.0, BLACKP)
    mesh_obj("ap_cab", [((4.0, 7.0, 0), (6.4, 7.7, 0.9))], WOOD_W)
    tt = root_at("ap_tt", (4.8, 7.35, 0.9))
    mesh_obj("ap_ttb", [((-0.35, -0.3, 0), (0.35, 0.3, 0.12))], mat_flat("ttb", C(40, 30, 24)), tt)
    rec = mesh_obj("ap_rec", [((-0.25, -0.25, 0.12), (0.25, 0.25, 0.14))], BLACKP, tt)
    mesh_obj("ap_label", [((-0.07, -0.07, 0.14), (0.07, 0.07, 0.145))], mat_flat("reclab", C(200, 40, 40)), rec)
    lin_keys(True); rotz(rec, [(1, 0), (600, 60)]); lin_keys(False)
    mesh_obj("ap_arm", [((0.22, 0.2, 0.14), (0.26, 0.24, 0.24)), ((0.0, 0.18, 0.22), (0.24, 0.22, 0.25))], CHROME, tt)
    mesh_obj("ap_records", [((5.6 + i * 0.07, 7.1, 0.9), (5.65 + i * 0.07, 7.6, 1.3)) for i in range(8)],
             [mat_flat("recsl", C(200, 60, 60)), mat_flat("recs2", C(40, 90, 170))])
    mesh_obj("ap_kitchen", [((-8, -2.0, 0), (-6.8, 5.0, 0.92)), ((-8.05, -2.05, 0.92), (-6.75, 5.05, 0.98)), ((-8, -2.0, 2.0), (-7.6, 5.0, 2.9))], WOOD_W)
    mesh_obj("ap_pot", [((-7.6, 1.6, 0.98), (-7.1, 2.1, 1.25))], CHROME)
    mesh_obj("ap_sofa", [((3.0, -3.8, 0), (7.0, -2.8, 0.45)), ((6.6, -3.8, 0), (7.0, 0.6, 0.9)), ((3.0, -3.8, 0.45), (7.0, -3.4, 0.95))], mat_flat("sofaa", C(60, 70, 90)))
    mesh_obj("ap_rug", [((-3, -2.5, 0.0), (3, 3.5, 0.02))], mat_tex("rug", 8, 8, None, 0.03, lambda x, y: C(150, 60, 40) if x in (0, 7) or y in (0, 7) else C(196, 140, 80)))
    mesh_obj("ap_poster", [((-7.98, 2.0, 1.4), (-7.95, 3.8, 2.8))], mat_tex("jazzposter", 8, 12, None, 0.0, lambda x, y: C(20, 20, 24) if x in (0, 7) or y in (0, 11) else (C(240, 200, 60) if y < 5 else C(40, 60, 140))))
    if green:
        CURT = mat_tex("aptcurt", 4, 16, None, 0.03, lambda x, y: C(70, 190, 170) if x % 2 else C(50, 160, 150), emit=0.25)
        mesh_obj("ap_curt", [((x - 0.2, 7.55 + 0.1 * (k % 2), 0.05), (x + 0.2, 7.72, 3.35)) for k, x in enumerate(np.arange(-7.8, 8.0, 0.4))], CURT)
        for sx in (-1, 1):
            mesh_obj(f"ap_curts{sx}", [((sx * 7.72 - 0.1, y - 0.2, 0.05), (sx * 7.85 + 0.1 * (k % 2), y + 0.2, 3.35)) for k, y in enumerate(np.arange(2.0, 7.6, 0.4))], CURT)
        spot((0.0, -4.0, 3.2), (0.0, 7.6, 1.6), 1800, (0.25, 1.0, 0.8), 80, 0.8, 0.3, False, name="ap_greenwash")
        area((0, 5.5, 3.3), (0, 7.7, 1.2), 200, (0.3, 1.0, 0.75), 6, name="ap_greentop")
    L1 = point((-4, 0, 2.8), 90 if night else 30, (1.0, 0.8, 0.6), 0.6)
    mesh_obj("ap_floorlamp", [((6.8, 6.6, 0), (6.9, 6.7, 1.7)), ((6.6, 6.4, 1.7), (7.1, 6.9, 2.0))], [mat_flat("flamp", C(220, 200, 160), emit=1.5)])
    L2 = point((6.85, 6.65, 1.6), 70, (1.0, 0.75, 0.5), 0.3)
    area((0, -5, 3.2), (0, 1.2, 1.2), 260, (0.9, 0.85, 1.0), 6, name="apfill")
    return dict(candle=CL, lamps=[L1, L2], record=rec)

# ===================================================================== 13) recording studio (Keith's offer, the contract)
def rec_studio():
    dark_room(0.2, (0.06, 0.05, 0.08))
    mesh_obj("rs_floor", [{"lo": (-7, -6, -0.2), "hi": (7, 8, 0.0), "tile": 1.4}], mat_flat("rscarpet", C(40, 40, 50)))
    panel = mat_tex("rspanel", 8, 8, None, 0.03, lambda x, y: C(60, 40, 34) if (x // 2 + y // 2) % 2 else C(80, 54, 44))
    mesh_obj("rs_walls", [{"lo": (-7.2, -6, 0), "hi": (-7, 8, 3.4), "tile": 2}, {"lo": (7, -6, 0), "hi": (7.2, 8, 3.4), "tile": 2},
                          {"lo": (-7, 7.8, 0), "hi": (-3, 8, 3.4), "tile": 2}, {"lo": (3, 7.8, 0), "hi": (7, 8, 3.4), "tile": 2},
                          {"lo": (-3, 7.8, 0), "hi": (3, 8, 1.0), "tile": 2}, {"lo": (-3, 7.8, 2.6), "hi": (3, 8, 3.4), "tile": 2}], panel)
    mesh_obj("rs_glass", [((-3, 7.88, 1.0), (3, 7.92, 2.6))], mat_emit("rsglass", (0.4, 0.55, 0.7), 0.4, alpha=0.2))
    mesh_obj("rs_live", [((-6, 8, -0.2), (6, 14, 0.0)), ((-6, 14, 0), (6, 14.2, 3.4))], mat_flat("rslive", C(70, 60, 56)))
    mic_stand("rs_mic", 0, 11, 0.0, 1.6); point((0, 11, 3), 120, (0.9, 0.8, 0.6), 0.5)
    mesh_obj("rs_console", [((-2.6, 4.5, 0), (2.6, 5.8, 0.8)), ((-2.7, 4.4, 0.8), (2.7, 5.9, 0.95))], mat_flat("console", C(36, 36, 40)))
    leds = [mat_emit(f"led{i}", c, 5) for i, c in enumerate([(1, 0.3, 0.2), (0.3, 1, 0.4), (1, 0.8, 0.2), (0.3, 0.6, 1)])]
    for i, m in enumerate(leds):
        mesh_obj(f"rs_led{i}", [((x - 0.03, y - 0.03, 0.95), (x + 0.03, y + 0.03, 0.99)) for x in np.arange(-2.5 + i * 0.06, 2.5, 0.26) for y in np.arange(4.55, 5.8, 0.24)], m)
    for i, x in enumerate((-2.2, 2.2)):
        mesh_obj(f"rs_spk{i}", [((x - 0.3, 5.4, 0.95), (x + 0.3, 5.8, 1.7))], BLACKP)
    mesh_obj("rs_sofa", [((-5.5, -2, 0), (-3.8, 3, 0.45)), ((-5.9, -2, 0), (-5.5, 3, 0.95))], mat_flat("rssofa", C(110, 40, 40)))
    mesh_obj("rs_gold", [((6.95, y - 0.4, 1.4), (7.0, y + 0.4, 2.2)) for y in (-3, -1, 1)], GOLDF)
    for i, (x, y) in enumerate(((-1.2, 3.2), (1.2, 3.2))):
        mesh_obj(f"rs_chair{i}", [((x - 0.3, y - 0.3, 0.42), (x + 0.3, y + 0.3, 0.52)), ((x - 0.05, y - 0.05, 0), (x + 0.05, y + 0.05, 0.42)),
                                  ((x - 0.3, y - 0.36, 0.52), (x + 0.3, y - 0.3, 1.1))], BLACKP)
    point((0, 2, 3.0), 160, (1.0, 0.8, 0.6), 0.8)
    area((0, -4, 3.2), (0, 3, 1.2), 300, (0.8, 0.8, 1.0), 6, name="rsfill")

# ===================================================================== 14) the big concert of Keith's band
def arena(f_strobe=1):
    dark_room(0.05, (0.02, 0.02, 0.04))
    mesh_obj("ar_floor", [{"lo": (-30, -30, -0.2), "hi": (30, 20, 0.0), "tile": 2}], mat_flat("arfloor", C(20, 20, 24)))
    mesh_obj("ar_stage", [((-14, 4, 0), (14, 14, 1.4))], BLACKP)
    led = mat_layers("arled", 32, 12, lambda x, y: C(10, 10, 14), lambda x, y: (0.9, 0.2, 0.6) if (x + y) % 6 < 2 else ((0.2, 0.4, 1.0) if (x - y) % 7 < 2 else (0.05, 0.02, 0.1)), emit=4)
    mesh_obj("ar_led", [((-12, 13.6, 1.4), (12, 13.8, 9.5))], led)
    text3d("ar_name", "KEITH BAND", (0, 13.5, 7.6), 1.5, mat_emit("arname", (1.0, 0.95, 0.9), 6), rot=(math.pi / 2, 0, 0))
    mesh_obj("ar_truss", [((-14, 3.6, 10), (14, 4.2, 10.6)), ((-14.3, 3.6, 0), (-13.7, 4.2, 10.6)), ((13.7, 3.6, 0), (14.3, 4.2, 10.6))], mat_flat("truss", C(160, 160, 170)))
    cols = [(1.0, 0.2, 0.6), (0.2, 0.5, 1.0), (0.6, 0.2, 1.0), (1.0, 0.6, 0.2)]
    shafts = []
    for i, x in enumerate(np.arange(-12, 12.1, 3.0)):
        c = cols[i % 4]
        sh = light_shaft(f"ar_beam{i}", (x, 3.9, 10), (x + random.uniform(-6, 6), -18, 0), 1.5, c, 0.014, layers=2, r_start=0.1)
        lin_keys(True)
        rotz(sh, [(1, 0), (120, random.uniform(-0.5, 0.5)), (240, 0)]); lin_keys(False)
        shafts.append(sh)
    for i, c in enumerate(cols):
        spot((-9 + i * 6, 2, 10), (-9 + i * 6, 9, 1.5), 5000, c, 35, 0.4, 0.2, False, name=f"arspot{i}")
    drum_kit("ar_drums", 0, 11.0, 0.0).location.z = 1.4
    mic_stand("ar_mic", 0, 6.2, 1.4)
    crowd = []
    for i in range(46):
        x, y = random.uniform(-13, 13), random.uniform(-14, 0.5)
        if abs(x - 1.0) < 1.6 and abs(y + 6) < 1.6:
            continue
        c = extra(700 + i, None, (x, y, 0)); place(c, (x, y), (0, 8)); crowd.append(c)
        f0 = random.randint(1, 8)
        for f in range(f0, 400, 12):
            klz(c.root, f, 0.0); klz(c.root, f + 6, 0.16)
        if random.random() < 0.5:
            arm_fwd(c.armR, [(1, 2.8)])
    return crowd

# ===================================================================== 15) photo studio (the band photo shoot)
def photo_studio():
    dark_room(0.3, (0.1, 0.1, 0.12))
    mesh_obj("ph_floor", [{"lo": (-10, -8, -0.2), "hi": (10, 10, 0.0), "tile": 2}], mat_flat("phfloor", C(60, 60, 66)))
    sw = [((-5, 3, 0.0), (5, 7, 0.02))] + [((-5, 7 + 0.25 * k, 0.25 * k * k * 0.12), (5, 7.25 + 0.25 * k, 0.25 * (k + 1) * (k + 1) * 0.12 + 0.02)) for k in range(6)] + [((-5, 8.5, 0), (5, 8.7, 6))]
    mesh_obj("ph_sweep", sw, mat_flat("sweep", C(242, 242, 240)))
    for i, (x, y) in enumerate(((-4.5, 1.0), (4.5, 1.0))):
        mesh_obj(f"ph_stand{i}", [((x - 0.03, y - 0.03, 0), (x + 0.03, y + 0.03, 2.4)), ((x - 0.5, y - 0.5, 0), (x + 0.5, y + 0.5, 0.04))], BLACKP)
        mesh_obj(f"ph_umb{i}", [((x - 0.8 + 0.1 * k, y - 0.4 - 0.05 * k, 2.2 + 0.08 * k), (x + 0.8 - 0.1 * k, y - 0.35 - 0.05 * k, 2.3 + 0.08 * k)) for k in range(6)], WHITE_W)
    mesh_obj("ph_clock", [((-7.0, 9.8, 3.0), (-6.0, 9.85, 4.0))], WHITE_W)
    mesh_obj("ph_clockf", [((-6.55, 9.75, 3.48), (-6.45, 9.78, 3.9)), ((-6.55, 9.75, 3.48), (-6.2, 9.78, 3.55))], BLACKP)
    mesh_obj("ph_wall", [((-10, 10, 0), (10, 10.2, 6))], mat_flat("phwall", C(70, 70, 76)))
    point((0, 2, 4), 300, (1, 1, 1), 1.0)
    area((0, -3, 3), (0, 6, 1.2), 500, (1, 1, 1), 5, name="phfill")

def flashes(frames, loc=(0, 1.5, 2.6), name="flash"):
    L = point(loc, 0, (1, 1, 1), 1.5); L.data.use_shadow = False
    keys = [(1, 0)]
    for f in frames:
        keys += [(f - 1, 0), (f, 9000), (f + 2, 0)]
    energy_keys(L, keys)
    return L

# ===================================================================== 16) the little theatre (Mia's one-woman play)
def theatre(empty=True):
    dark_room(0.1, (0.05, 0.04, 0.04))
    mesh_obj("th_floor", [{"lo": (-8, -10, -0.2), "hi": (8, 10, 0.0), "tile": 1.4}], mat_flat("thfloor", C(30, 26, 26)))
    mesh_obj("th_walls", [{"lo": (-8.2, -10, 0), "hi": (-8, 10, 6), "tile": 2}, {"lo": (8, -10, 0), "hi": (8.2, 10, 6), "tile": 2},
                          {"lo": (-8, 10, 0), "hi": (8, 10.2, 6), "tile": 2}, {"lo": (-8, -10.2, 0), "hi": (8, -10, 6), "tile": 2}], mat_flat("thwall", C(24, 22, 26)))
    mesh_obj("th_stage", [((-7, 4, 0), (7, 10, 0.8))], WOOD_W)
    mesh_obj("th_set", [((-1.4, 9.0, 0.8), (1.4, 9.2, 3.4)), ((-1.0, 8.95, 1.6), (1.0, 9.0, 3.0))], [mat_flat("thsetw", C(200, 180, 150))])
    mesh_obj("th_setwin", [((-0.95, 8.94, 1.65), (0.95, 8.96, 2.95))], mat_emit("thwin", (0.5, 0.65, 1.0), 1.5))
    chair("th_chair", 1.8, 7.0, 0.0)
    seats, backs = [], []
    for row in range(6):
        y = 1.5 - row * 1.5
        for x in np.arange(-6, 6.1, 0.8):
            seats.append(((x - 0.3, y - 0.3, 0.38), (x + 0.3, y + 0.2, 0.48))); backs.append(((x - 0.3, y + 0.2, 0.38), (x + 0.3, y + 0.32, 1.0)))
    mesh_obj("th_seats", seats + backs, mat_flat("thseat", C(70, 20, 30)))
    mesh_obj("th_banner", [((-3.5, 9.9, 4.2), (3.5, 9.95, 5.4))], mat_flat("thbanner", C(30, 30, 34)))
    text3d("th_title", "ŻEGNAJ, BOULDER CITY", (0, 9.88, 4.8), 0.42, mat_emit("thtitle", (1.0, 0.85, 0.6), 2.5), rot=(math.pi / 2, 0, 0))
    work = point((0, 2, 5.5), 300, (0.8, 0.85, 1.0), 2.0)
    spot((0, 1.0, 5.5), (0, 7.0, 0.8), 1600, (1.0, 0.85, 0.6), 40, 0.4, 0.2, True, "th_stagel")
    area((0, -9.0, 4.5), (0, 0, 0.5), 260, (0.8, 0.8, 1.0), 6, name="th_fill")
    return work

# ===================================================================== 17) Boulder City - her parents' house at night
def boulder_house():
    blue_hour(0.5); sun(0.25, (0.55, 0.65, 1.0), 35, 150)
    mesh_obj("bh_lawn", [{"lo": (-40, 2, -0.3), "hi": (40, 40, 0.0), "tile": 3}], LAWN)
    mesh_obj("bh_road", [{"lo": (-60, -8, -0.4), "hi": (60, 0, -0.05), "tile": 3}], ASPH)
    mesh_obj("bh_walk", [{"lo": (-60, 0, -0.3), "hi": (60, 2, 0.1), "tile": 1}, {"lo": (-1.0, 2, -0.3), "hi": (1.0, 9, 0.05), "tile": 1}], WALK)
    hm = mat_tex("bhwall", 8, 8, None, 0.03, lambda x, y: C(214, 196, 160) if y % 2 else C(196, 178, 144))
    mesh_obj("bh_house", [{"lo": (-7, 9, 0), "hi": (7, 18, 3.2), "tile": 2}], hm)
    rf = [((-7.6 + k * 0.6, 8.4 + k * 0.6, 3.2 + k * 0.4), (7.6 - k * 0.6, 18.6 - k * 0.6, 3.6 + k * 0.4)) for k in range(6)]
    mesh_obj("bh_roof", rf, mat_flat("bhroof", C(80, 60, 50)))
    mesh_obj("bh_win", [((x - 0.8, 8.95, 1.0), (x + 0.8, 9.0, 2.4)) for x in (-4.5, 4.5)], mat_emit("bhwin", (1.0, 0.75, 0.45), 2.5))
    mesh_obj("bh_door", [((-0.6, 8.95, 0), (0.6, 9.0, 2.3))], mat_flat("bhdoor", C(110, 50, 40)))
    mesh_obj("bh_porch", [((-2.5, 7.4, 0), (2.5, 9, 0.25)), ((-2.5, 7.4, 2.8), (2.5, 9, 3.0)), ((-2.4, 7.5, 0), (-2.2, 7.7, 2.8)), ((2.2, 7.5, 0), (2.4, 7.7, 2.8))], WHITE_W)
    mesh_obj("bh_pl", [((-0.15, 8.8, 2.5), (0.15, 8.95, 2.75))], WARM_BULB)
    PL = point((0, 8.2, 2.5), 120, (1.0, 0.7, 0.4), 0.3)
    mesh_obj("bh_fence", [((x - 0.05, 2.2, 0), (x + 0.05, 2.3, 0.9)) for x in np.arange(-14, 14, 0.4) if abs(x) > 1.2] +
             [((-14, 2.2, 0.5), (-1.2, 2.3, 0.6)), ((1.2, 2.2, 0.5), (14, 2.3, 0.6))], WHITE_W)
    mesh_obj("bh_mail", [((3.0, 1.0, 0), (3.08, 1.08, 1.0)), ((2.8, 0.9, 1.0), (3.3, 1.3, 1.3))], mat_flat("mailb", C(40, 60, 120)))
    leafy_tree("bh_tree", 10, 12, 7.0, seed=31)
    hm2 = mat_tex("bhwall2", 8, 8, None, 0.03, lambda x, y: C(186, 196, 206) if y % 2 else C(168, 178, 190))
    roofm = mat_flat("bhroof", C(80, 60, 50))
    winm = mat_emit("bhwin2", (1.0, 0.7, 0.4), 1.5)
    # a whole quiet street: neighbours on both sides, every house with a roof, lit windows, trees
    for i, x in enumerate((-48, -24, 24, 48)):
        m_ = hm if i % 2 else hm2
        mesh_obj(f"bh_nb{i}", [{"lo": (x - 7, 11, 0), "hi": (x + 7, 19, 3.0), "tile": 2}], m_)
        mesh_obj(f"bh_nbr{i}", [((x - 7.5 + k * 0.6, 10.5 + k * 0.6, 3.0 + k * 0.4), (x + 7.5 - k * 0.6, 19.5 - k * 0.6, 3.4 + k * 0.4)) for k in range(6)], roofm)
        mesh_obj(f"bh_nbw{i}", [((x + dx - 0.8, 10.95, 1.0), (x + dx + 0.8, 11.0, 2.2)) for dx in (-3.5, 3.5)], winm)
        mesh_obj(f"bh_nbd{i}", [((x - 0.5, 10.95, 0), (x + 0.5, 11.0, 2.1))], mat_flat("bhdoor2", C(60, 70, 90)))
        leafy_tree(f"bh_nt{i}", x + 9, 8 + (i % 2) * 3, 6.0 + i % 3, seed=40 + i)
    for i, x in enumerate((-36, -12, 12, 36)):          # the houses across the road (we see them in the background of reverse angles)
        mesh_obj(f"bh_sb{i}", [{"lo": (x - 7, -26, 0), "hi": (x + 7, -18, 3.0), "tile": 2}], hm2 if i % 2 else hm)
        mesh_obj(f"bh_sbr{i}", [((x - 7.5 + k * 0.6, -26.5 + k * 0.6, 3.0 + k * 0.4), (x + 7.5 - k * 0.6, -17.5 - k * 0.6, 3.4 + k * 0.4)) for k in range(6)], roofm)
        mesh_obj(f"bh_sbw{i}", [((x + dx - 0.8, -18.0, 1.0), (x + dx + 0.8, -17.95, 2.2)) for dx in (-3.5, 3.5)], winm)
        leafy_tree(f"bh_st{i}", x + 10, -14, 6.5, seed=50 + i)
    mesh_obj("bh_swalk", [{"lo": (-200, -10, -0.3), "hi": (200, -8, 0.1), "tile": 1}], WALK)
    mesh_obj("bh_slawn", [{"lo": (-200, -200, -0.3), "hi": (200, -10, 0.0), "tile": 3}], LAWN)
    mesh_obj("bh_road2", [{"lo": (-200, -8, -0.4), "hi": (-60, 0, -0.05), "tile": 3}, {"lo": (60, -8, -0.4), "hi": (200, 0, -0.05), "tile": 3}], ASPH)
    mesh_obj("bh_walk2", [{"lo": (-200, 0, -0.3), "hi": (-60, 2, 0.1), "tile": 1}, {"lo": (60, 0, -0.3), "hi": (200, 2, 0.1), "tile": 1}], WALK)
    mesh_obj("bh_nlawn", [{"lo": (-200, 2, -0.3), "hi": (-40, 300, 0.0), "tile": 4}, {"lo": (40, 2, -0.3), "hi": (200, 300, 0.0), "tile": 4},
                          {"lo": (-40, 40, -0.3), "hi": (40, 300, 0.0), "tile": 4}], LAWN)
    mesh_obj("bh_fence2", [((x - 0.05, 2.2, 0), (x + 0.05, 2.3, 0.9)) for x in list(np.arange(-56, -16, 0.4)) + list(np.arange(16, 56, 0.4))] +
             [((-56, 2.2, 0.5), (-16, 2.3, 0.6)), ((16, 2.2, 0.5), (56, 2.3, 0.6))], WHITE_W)
    for i in range(14):        # back-yard trees closing the gaps behind the houses
        leafy_tree(f"bh_bt{i}", -60 + i * 9.3 + random.uniform(-2, 2), 24 + random.uniform(0, 10), random.uniform(7, 10), seed=70 + i)
    ridge("bh_hills", 260, -900, 900, -2, 30, 70, C(40, 46, 80), emit=0.3, seed=12, step=40)
    ridge("bh_hills2", 420, -1200, 1200, -2, 70, 140, C(60, 64, 110), emit=0.4, seed=13, step=60)
    street_lamp(-12, 0.6, (0, -1), 6.0, True, 300, "bh_lamp", cone=False)
    street_lamp(30, 0.6, (0, -1), 6.0, True, 300, "bh_lamp2", cone=False)
    return PL

# ===================================================================== 18) the audition room
def audition_room():
    dark_room(0.4, (0.2, 0.2, 0.22))
    mesh_obj("au_floor", [{"lo": (-6, -6, -0.2), "hi": (6, 7, 0.0), "tile": 1.4}], PARQ)
    mesh_obj("au_walls", [{"lo": (-6.2, -6, 0), "hi": (-6, 7, 3.6), "tile": 2}, {"lo": (6, -6, 0), "hi": (6.2, 7, 3.6), "tile": 2},
                          {"lo": (-6, 6.8, 0), "hi": (6, 7, 3.6), "tile": 2}], WHITE_W)
    mesh_obj("au_win", [((-6.0, -2, 1.0), (-5.95, 2, 3.0))], mat_emit("auwin", (0.9, 0.95, 1.0), 2))
    mesh_obj("au_table", [((-2.2, -3.6, 0.72), (2.2, -2.6, 0.78)), ((-2.1, -3.5, 0), (-1.95, -3.35, 0.72)), ((1.95, -3.5, 0), (2.1, -3.35, 0.72))], WOOD_W)
    mesh_obj("au_stool", [((-0.3, 2.2, 0.62), (0.3, 2.8, 0.7)), ((-0.04, 2.46, 0), (0.04, 2.54, 0.62))], CHROME)
    mesh_obj("au_papers", [((x - 0.15, -3.3, 0.78), (x + 0.15, -2.9, 0.79)) for x in (-1.2, 0.0, 1.2)], PAPER)
    L1 = point((0, 0, 3.2), 220, (1, 0.97, 0.92), 1.5)
    A = area((-5.8, 0, 2.2), (0, 1, 1.2), 400, (0.9, 0.95, 1.0), 3, name="auwinl")
    return [L1, A]

# ===================================================================== 19) Paris
def paris(dusk=True, tower=(0, 140)):
    if dusk:
        sky3([(0.0, (1.0, 0.62, 0.45)), (0.06, (0.9, 0.55, 0.6)), (0.2, (0.42, 0.4, 0.7)), (0.5, (0.12, 0.16, 0.42))], 1.0)
        sun(1.2, (1.0, 0.6, 0.5), 5, 180)
    else:
        la_day(1.0); sun(3.5, (1.0, 0.95, 0.85), 35, -40)
    global SNOWROOF
    SNOWROOF = mat_flat("slater", C(70, 76, 88))
    tx, ty = tower
    iron = mat_flat("eiffel", C(110, 84, 66), emit=0.15)
    b = []
    for k in range(30):
        z = k * 2.4; t = k / 30
        spread = 26 * (1 - t) ** 1.8 + 1.0
        for sx in (-1, 1):
            for sy in (-1, 1):
                b.append(((tx + sx * spread - 1.0, ty + sy * spread - 1.0, z), (tx + sx * spread + 1.0, ty + sy * spread + 1.0, z + 2.6)))
        if k in (6, 13):
            w = spread + 1.5
            b.append(((tx - w, ty - w, z), (tx + w, ty + w, z + 1.2)))
        if k % 3 == 0:
            for sx in (-1, 1):
                b.append(((tx + sx * spread - 0.3, ty - spread, z), (tx + sx * spread + 0.3, ty + spread, z + 0.3)))
                b.append(((tx - spread, ty + sx * spread - 0.3, z), (tx + spread, ty + sx * spread + 0.3, z + 0.3)))
    b.append(((tx - 0.5, ty - 0.5, 72), (tx + 0.5, ty + 0.5, 82)))
    mesh_obj("eiffel", b, iron)
    if dusk:
        mesh_obj("eiffel_l", [((tx + sx * (26 * (1 - k / 30) ** 1.8 + 1.0) - 1.05, ty + sy * (26 * (1 - k / 30) ** 1.8 + 1.0) - 1.05, k * 2.4 + 1.2),
                               (tx + sx * (26 * (1 - k / 30) ** 1.8 + 1.0) + 1.05, ty + sy * (26 * (1 - k / 30) ** 1.8 + 1.0) + 1.05, k * 2.4 + 1.35))
                              for k in range(0, 30, 2) for sx in (-1, 1) for sy in (-1, 1)], mat_emit("eiffgold", (1.0, 0.75, 0.35), 6))
    mesh_obj("pa_ground", [{"lo": (-200, -40, -0.3), "hi": (200, 300, 0.0), "tile": 4}], WALK)
    mesh_obj("pa_seine", [((-200, 40, -0.6), (200, 62, -0.25))], SEA_N if dusk else WATER_R)
    for i, side in enumerate((1, -1)):
        street_row(f"pa_row{i}", -120, 120, 210 if side > 0 else 10, 0.0, (0, 0, 0), 14, 22, 10, seed=5 + i, shops=dusk)
    mesh_obj("pa_bridgel", [((-60 + x - 0.1, 40, 0), (-60 + x + 0.1, 62, 0.9)) for x in np.arange(0, 12, 4)], STONE)
    return iron

# ===================================================================== 20) home, a few years later
def family_home():
    la_day(0.8); sun(3.0, (1.0, 0.92, 0.82), 30, -140)
    mesh_obj("fh_floor", [{"lo": (-8, -6, -0.2), "hi": (8, 8, 0.0), "tile": 1.5}], PARQ)
    mesh_obj("fh_walls", [{"lo": (-8, 7.8, 0), "hi": (8, 8, 3.6), "tile": 2}, {"lo": (-8.2, -6, 0), "hi": (-8, 8, 3.6), "tile": 2},
                          {"lo": (8, -6, 0), "hi": (8.2, 8, 3.6), "tile": 2}], STUCCO_W)
    mesh_obj("fh_win", [((x - 1.2, 7.75, 0.6), (x + 1.2, 7.8, 3.0)) for x in (-4, 3)], mat_emit("fhwin", (0.9, 0.95, 1.0), 2.0))
    mesh_obj("fh_sofa", [((-3, 3.4, 0), (3, 4.6, 0.45)), ((-3, 4.2, 0.45), (3, 4.6, 1.0)), ((-3.2, 3.4, 0), (-2.8, 4.6, 0.7)), ((2.8, 3.4, 0), (3.2, 4.6, 0.7))], mat_flat("fhsofa", C(220, 210, 190)))
    xmas_tree("fh_tree", 6.2, 6.4, 0, 3.0)
    mesh_obj("fh_frames", [((x - 0.5, 7.75, 1.6), (x + 0.5, 7.78, 2.4)) for x in (-0.5, 0.8)], GOLDF)
    mesh_obj("fh_toys", [((-1.5, 1.0, 0), (-1.1, 1.4, 0.3)), ((1.6, 0.4, 0), (2.0, 0.8, 0.25))], [mat_flat("toyr", C(220, 60, 60))])
    point((0, 2, 3.2), 120, (1.0, 0.92, 0.82), 1.5)
    area((0, -5, 3.2), (0, 2, 1.2), 500, (1.0, 0.95, 0.9), 6, name="fhfill")
