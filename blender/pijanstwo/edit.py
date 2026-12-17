"""Final edit in Blender's video editor (runs in the cloud or locally):
shots + edge-tts voice + word-by-word captions + "Advancement Made!" toasts + Minecraft chat + scoreboards + SFX.
   blender --background --factory-startup --python edit.py -- [--out NAME.mp4] [--still SECONDS] [--music FILE VOL]
Caption font: assets/fonts/ArchivoBlack-Regular.ttf (downloaded by the workflow) or, on Windows, Segoe UI Black."""
import bpy, os, sys, json, math, blf, wave, struct
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
STILL = float(argv[argv.index("--still") + 1]) if "--still" in argv else None
OUT = argv[argv.index("--out") + 1] if "--out" in argv else "pijanstwo.mp4"
MUSIC_FILE, MUSIC = (argv[argv.index("--music") + 1], float(argv[argv.index("--music") + 2])) if "--music" in argv else (None, 0.0)
FPS = 30
TL = json.load(open(os.path.join(HERE, "audio", "timeline.json"), encoding="utf-8"))
AUD = os.path.join(HERE, "audio")
GA = {int(k): v for k, v in json.load(open(os.path.join(AUD, "words.json"), encoding="utf-8")).items()}   # exact edge-tts word timings
FONT_PIX = os.path.join(HERE, "assets", "fonts", "PixelifySans.ttf")
FONT = bpy.data.fonts.load(FONT_PIX)
os.makedirs(os.path.join(HERE, "renders"), exist_ok=True)

scn = bpy.context.scene
scn.render.fps = FPS
scn.render.resolution_x, scn.render.resolution_y, scn.render.resolution_percentage = 1080, 1920, 100
scn.frame_start = 1
scn.frame_end = round(TL["total"] * FPS)
scn.view_settings.view_transform = "Standard"     # frames are already graded - don't tone-map twice
sed = scn.sequence_editor_create()
strips = sed.strips if hasattr(sed, "strips") else sed.sequences
F = lambda sec: round(sec * FPS) + 1
S = lambda n: TL["shots"][n - 1]["start"]
L = lambda n: TL["shots"][n - 1]["length"]
def W(n, k):        # seconds where word k (0-based) of shot n starts
    ws = GA[n]; return ws[min(k, len(ws) - 1)][1]
def WE(n, k):
    ws = GA[n]; return ws[min(k, len(ws) - 1)][2]

def setattrs(s, pairs):
    for k, v in pairs:
        try:
            setattr(s, k, v)
        except (AttributeError, TypeError):
            pass

def new_text(name, ch, f0, f1):
    try:
        return strips.new_effect(name=name, type="TEXT", channel=ch, frame_start=f0, length=f1 - f0)
    except TypeError:
        return strips.new_effect(name=name, type="TEXT", channel=ch, frame_start=f0, frame_end=f1)

# ---------------------------------------------------------------- picture
for i, sh in enumerate(TL["shots"]):
    d = os.path.join(HERE, "renders", f"shot_{sh['shot']:02d}")
    files = sorted(f for f in os.listdir(d) if f.endswith(".jpg")) if os.path.isdir(d) else []
    if not files:
        print("MISSING SHOT", sh["shot"]); continue
    st = strips.new_image(name=f"shot{sh['shot']}", filepath=os.path.join(d, files[0]), channel=1, frame_start=F(sh["start"]))
    for fn in files[1:]:
        st.elements.append(fn)
    nxt = F(TL["shots"][i + 1]["start"]) if i + 1 < len(TL["shots"]) else scn.frame_end + 1
    slot = nxt - F(sh["start"])
    if len(files) > slot:
        st.frame_final_duration = slot
    elif len(files) < slot:        # hold the last frame
        hs = strips.new_image(name=f"hold{sh['shot']}", filepath=os.path.join(d, files[-1]), channel=1, frame_start=F(sh["start"]) + len(files))
        hs.frame_final_duration = slot - len(files)
    if abs(len(files) - slot) > 4:
        print("SHOT LENGTH OFF", sh["shot"], len(files), slot)

# ---------------------------------------------------------------- captions: bold uppercase chunks, spoken word in yellow
_cands = [os.path.join(HERE, "assets", "fonts", "ArchivoBlack-Regular.ttf"), r"C:\Windows\Fonts\seguibl.ttf"]
CAP_TTF = next(p for p in _cands if os.path.exists(p))
CAP_FONT = bpy.data.fonts.load(CAP_TTF)
_fid = blf.load(CAP_TTF)
YELLOW, WHITE_C = (1.0, 0.80, 0.22, 1), (1, 1, 1, 1)
CAP_Y, CAP_SIZE, MAX_W = 0.36, 96 if "seguibl" in CAP_TTF else 88, 990

def cap_strip(name, text, ch, f0, f1, size, x_px, y, color):
    s = new_text(name, ch, f0, f1)
    s.text = text; s.font = CAP_FONT; s.font_size = size; s.color = color
    s.location = (x_px / 1080, y)
    setattrs(s, (("anchor_x", "LEFT"), ("anchor_y", "CENTER"), ("alignment_x", "LEFT"),
                 ("use_outline", True), ("outline_color", (0, 0, 0, 1)), ("outline_width", 0.22),
                 ("use_shadow", True), ("shadow_color", (0, 0, 0, 0.9)), ("shadow_offset", 0.07), ("shadow_angle", 0.9)))
    s.blend_type = "ALPHA_OVER"
    return s

def width(t, size):
    blf.size(_fid, size); return blf.dimensions(_fid, t)[0]

chunks = []
for n in sorted(GA):
    cur = []
    for wd in GA[n]:
        cur.append(wd)
        if len(cur) >= 3 or sum(len(w[0]) for w in cur) >= 15 or wd[3]:
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
n_cap = 0; CAP_FREE = {}
for ci, ch in enumerate(chunks):
    start = ch[0][1]
    nxt = chunks[ci + 1][0][1] if ci + 1 < len(chunks) else ch[-1][2] + 0.6
    end = nxt if nxt - ch[-1][2] < 0.6 else min(ch[-1][2] + 0.6, nxt - 0.1)
    size = CAP_SIZE; space = width(" ", size) * 1.1
    total = sum(width(w[0], size) for w in ch) + space * (len(ch) - 1)
    if total > MAX_W:
        size = int(size * MAX_W / total); space = width(" ", size) * 1.1
        total = sum(width(w[0], size) for w in ch) + space * (len(ch) - 1)
    x = (1080 - total) / 2
    for wi, (w, t0, t1, _) in enumerate(ch):      # one channel per word slot (white 61-63, yellow 64-66): no flicker
        cw0, cw1 = max(F(start), CAP_FREE.get(61 + wi, 0)), max(F(end), F(start) + 3)
        if cw1 > cw0:
            cap_strip(f"cw{n_cap}", w, 61 + wi, cw0, cw1, size, x, CAP_Y, WHITE_C); CAP_FREE[61 + wi] = cw1
        y_end = ch[wi + 1][1] if wi + 1 < len(ch) else end
        cy0 = max(F(t0), CAP_FREE.get(64 + wi, 0), cw0)
        cy1 = min(max(F(y_end), cy0 + 2), cw1)
        if cy1 > cy0:
            cap_strip(f"cy{n_cap}", w, 64 + wi, cy0, cy1, size, x, CAP_Y, YELLOW); CAP_FREE[64 + wi] = cy1
        x += width(w, size) + space; n_cap += 1

# ---------------------------------------------------------------- "Advancement Made!" toasts
TOAST_X0, TOAST_W, TOAST_Y0, TOAST_H = 395, 665, 110, 160
def icon_pixels(kind):
    g = np.zeros((16, 16, 4), np.float32)
    def put(x, y, c):
        g[y, x] = (c[0] / 255, c[1] / 255, c[2] / 255, 1)
    if kind == "goblet":
        for y in range(2, 8):
            for x in range(4 + (y - 2) // 3, 12 - (y - 2) // 3):
                put(x, y, (240, 196, 60) if x % 3 else (255, 236, 140))
        for x in range(5, 11):
            put(x, 2, (150, 20, 40)); put(x, 3, (190, 30, 50))
        for y in range(8, 12):
            put(7, y, (220, 170, 40)); put(8, y, (240, 196, 60))
        for x in range(5, 11):
            put(x, 12, (220, 170, 40)); put(x, 13, (180, 130, 30))
    elif kind == "map":
        for y in range(2, 14):
            for x in range(1, 15):
                put(x, y, (232, 214, 170) if (x // 5) % 2 else (210, 190, 140))
        for x, y in ((3, 10), (4, 9), (5, 9), (6, 8), (7, 7), (8, 7), (9, 6), (10, 5), (11, 5), (12, 4)):
            put(x, y, (200, 30, 30))
        for (x, y) in ((11, 3), (13, 4), (12, 5), (12, 3)):
            put(x, y, (200, 30, 30))
    elif kind == "sword":
        for i in range(9):
            put(4 + i, 11 - i, (220, 226, 236)); put(5 + i, 11 - i, (160, 170, 186))
        for i in range(-2, 3):
            put(4 + i, 11 + i, (230, 180, 50))
        put(3, 12, (110, 70, 40)); put(2, 13, (110, 70, 40)); put(1, 14, (230, 180, 50))
    elif kind == "book":
        for y in range(2, 14):
            for x in range(3, 13):
                put(x, y, (130, 50, 40) if x < 11 else (236, 228, 200))
        for y in range(2, 14):
            put(3, y, (90, 30, 26))
        for x in range(5, 10):
            put(x, 5, (230, 190, 70))
    elif kind == "crown":
        for y in range(7, 13):
            for x in range(2, 14):
                put(x, y, (240, 196, 60) if (x + y) % 4 else (255, 236, 140))
        for x0 in (2, 7, 12):
            for y in range(3, 7):
                put(x0, y, (240, 196, 60)); put(x0 + 1, y, (220, 170, 40))
        put(5, 9, (200, 30, 40)); put(10, 9, (40, 90, 200)); put(7, 10, (40, 180, 90))
    return g

def toast_png(name, kind):
    a = np.zeros((1920, 1080, 4), np.float32)
    x0, y0, w, h = TOAST_X0, TOAST_Y0, TOAST_W, TOAST_H
    a[y0:y0 + h, x0:x0 + w] = (0.08, 0.08, 0.09, 0.96)
    b = 5
    for (ya, yb, xa, xb) in ((y0, y0 + b, x0, x0 + w), (y0 + h - b, y0 + h, x0, x0 + w), (y0, y0 + h, x0, x0 + b), (y0, y0 + h, x0 + w - b, x0 + w)):
        a[ya:yb, xa:xb] = (0.55, 0.55, 0.58, 1)
    for (yy, xx) in ((y0, x0), (y0, x0 + w - b), (y0 + h - b, x0), (y0 + h - b, x0 + w - b)):
        a[yy:yy + b, xx:xx + b] = 0
    ic = np.repeat(np.repeat(icon_pixels(kind), 6, 0), 6, 1)
    iy, ix = y0 + (h - 96) // 2, x0 + 30
    m = ic[..., 3:] > 0
    a[iy:iy + 96, ix:ix + 96] = np.where(m, ic, a[iy:iy + 96, ix:ix + 96])
    img = bpy.data.images.new(name, 1080, 1920, alpha=True)
    img.pixels.foreach_set(np.flipud(a).ravel())
    path = os.path.join(HERE, "renders", f"{name}.png")
    img.filepath_raw = path; img.file_format = "PNG"; img.save()
    return path

_pfid = blf.load(FONT_PIX)
def pfw(t, size):
    blf.size(_pfid, size); return blf.dimensions(_pfid, t)[0]

def toast(i, sec, title, kind, dur=3.0):
    path = toast_png(f"toast{i}", kind)
    f0, f1 = F(sec), F(sec + dur)
    st = strips.new_image(name=f"toast{i}", filepath=path, channel=15, frame_start=f0)
    st.frame_final_duration = f1 - f0; st.blend_type = "ALPHA_OVER"
    setattrs(st, (("alpha_mode", "STRAIGHT"),))
    off = 720
    for f, o in ((f0, off), (f0 + 7, 0), (f1 - 7, 0), (f1, off)):
        st.transform.offset_x = o; st.transform.keyframe_insert("offset_x", frame=f)
    tx = TOAST_X0 + 150
    tsize = min(50, int(50 * (TOAST_W - 175) / max(pfw(title, 50), 1)))
    for k, (txt, col, size, yy) in enumerate((("Advancement Made!", (1.0, 1.0, 0.33, 1), 42, TOAST_Y0 + 52), (title, (1, 1, 1, 1), tsize, TOAST_Y0 + 112))):
        s = new_text(f"toast{i}t{k}", 16 + k, f0, f1)
        s.text = txt; s.font = FONT; s.font_size = size; s.color = col
        setattrs(s, (("anchor_x", "LEFT"), ("anchor_y", "CENTER"), ("alignment_x", "LEFT"), ("use_shadow", True), ("shadow_color", (0.25, 0.25, 0.1, 1)), ("shadow_offset", 0.05)))
        s.blend_type = "ALPHA_OVER"
        for f, o in ((f0, off), (f0 + 7, 0), (f1 - 7, 0), (f1, off)):
            s.location = ((tx + o) / 1080, 1 - yy / 1920); s.keyframe_insert("location", frame=f)

ADV = [(WE(4, 8) + 0.1, "Biesiada do upadłego", "goblet"),
       (W(6, 5) + 0.3, "Plany podbojów", "map"),
       (WE(8, 8) + 0.1, "Bójka o króla", "sword"),
       (WE(10, 8) + 0.3, "Klin klinem", "goblet"),
       (W(11, 1) + 0.3, "Satyra napisana", "book")]
for i, (sec, title, kind) in enumerate(ADV):
    nxt = ADV[i + 1][0] - 0.1 if i + 1 < len(ADV) else TL["total"] - 0.2
    toast(i, sec, title, kind, dur=min(2.5, nxt - sec))

# ---------------------------------------------------------------- Minecraft chat (bottom-left) + sidebar scoreboards (right)
YEL, WHT, RED_S = (1.0, 1.0, 0.33, 1), (1, 1, 1, 1), (1.0, 0.33, 0.33, 1)
NAME_COL = {"Sarmata": (1.0, 0.5, 0.28), "Szlachcic": (0.35, 0.85, 1.0), "Wojciech": (0.45, 1.0, 0.45), "Jan": (0.85, 0.55, 1.0), "Krasicki": (1.0, 0.85, 0.3)}

def rect_png(name, rects):
    a = np.zeros((1920, 1080, 4), np.float32)
    for (x0, y0, w, h, col) in rects:
        a[y0:y0 + h, x0:x0 + w] = col
    img = bpy.data.images.new(name, 1080, 1920, alpha=True)
    img.pixels.foreach_set(np.flipud(a).ravel())
    path = os.path.join(HERE, "renders", f"{name}.png")
    img.filepath_raw = path; img.file_format = "PNG"; img.save()
    return path

def img_strip(name, path, ch, f0, f1):
    st = strips.new_image(name=name, filepath=path, channel=ch, frame_start=f0)
    st.frame_final_duration = f1 - f0; st.blend_type = "ALPHA_OVER"
    setattrs(st, (("alpha_mode", "STRAIGHT"),))
    return st

def txt_strip(name, text, ch, f0, f1, size, col, anchor="LEFT"):
    s = new_text(name, ch, f0, f1)
    s.text = text; s.font = FONT; s.font_size = size; s.color = col
    setattrs(s, (("anchor_x", anchor), ("anchor_y", "CENTER"), ("alignment_x", anchor), ("use_shadow", True), ("shadow_color", (0.15, 0.15, 0.15, 1)), ("shadow_offset", 0.05)))
    s.blend_type = "ALPHA_OVER"
    return s

def fade_out(strips_, f1, n=8):
    for s in strips_:
        try:
            s.blend_alpha = 1.0; s.keyframe_insert("blend_alpha", frame=f1 - n)
            s.blend_alpha = 0.0; s.keyframe_insert("blend_alpha", frame=f1)
        except (AttributeError, TypeError):
            pass

CHAT_X, CHAT_Y, CHAT_H, CHAT_SIZE, CHAT_LIFE = 30, 1560, 58, 38, 4.0
def info(sec, text):
    return (sec, [("[Info] ", YEL), (text, WHT)])
def say(sec, name, text):
    return (sec, [(f"<{name}> ", (*NAME_COL.get(name, (1, 1, 1)), 1)), (text, WHT)])
def plain(sec, text):
    return (sec, [(text, WHT)])
def joined(sec, text):
    return (sec, [(text, YEL)])
CHAT = [info(S(1) + 2.9, "Biom: dworek szlachecki"),
        joined(S(2) + 0.4, "Sarmata dołączył do gry"),
        say(W(2, 5) + 0.3, "Sarmata", "Ale wczoraj była biesiada..."),
        info(S(3) + 0.3, "Podano obiad: dwanaście dań"),
        say(W(4, 2), "Wojciech", "Wasze zdrowie, waszmościowie!"),
        plain(WE(4, 8) - 0.2, "Szlachcic padł pod stół"),
        say(W(5, 6), "Jan", "Ja wam powiem, co z Polską!"),
        say(W(6, 5) + 0.6, "Wojciech", "Na Turka! Na Moskwę!"),
        say(W(8, 1), "Jan", "Król jest dobry!"),
        say(W(8, 5), "Wojciech", "Precz z królem!"),
        say(W(8, 8) + 0.3, "Sarmata", "Bij obu!"),
        info(S(9) + 0.25, "Następnego dnia rano..."),
        say(W(9, 4), "Sarmata", "Pijaństwo to zguba, bracie..."),
        say(W(10, 6), "Szlachcic", "Muszę się napić."),
        info(S(11) + 0.3, "Autor: biskup Ignacy Krasicki"),
        say(W(13, 8), "Sarmata", "Lej i nie gadaj!")]
starts = [c[0] for c in CHAT]
for i, (sec, segs) in enumerate(CHAT):
    f0, f1 = F(sec), F(min(sec + CHAT_LIFE, TL["total"] - 0.05))
    slot = i % 4
    total = sum(pfw(t, CHAT_SIZE) for t, _ in segs)
    bg = img_strip(f"chatbg{i}", rect_png(f"chat{i}", [(CHAT_X - 12, CHAT_Y - CHAT_H // 2, int(total + 28), CHAT_H, (0, 0, 0, 0.45))]), 30 + 3 * slot, f0, f1)
    ts, xs, x = [], [], CHAT_X
    for k, (t, col) in enumerate(segs[:2]):
        ts.append(txt_strip(f"chat{i}_{k}", t, 31 + 3 * slot + k, f0, f1, CHAT_SIZE, col)); ts[-1].location = (x / 1080, 1 - CHAT_Y / 1920)
        xs.append(x); x += pfw(t, CHAT_SIZE)
    pushes = [F(s) for s in starts[i + 1:] if sec < s < sec + CHAT_LIFE]
    for s in ts:
        s.keyframe_insert("location", frame=f0)
    bg.transform.offset_y = 0; bg.transform.keyframe_insert("offset_y", frame=f0)
    for n, fp in enumerate(pushes, 1):
        for s, sx in zip(ts, xs):
            s.location = (sx / 1080, 1 - (CHAT_Y - (n - 1) * CHAT_H) / 1920); s.keyframe_insert("location", frame=fp - 1)
            s.location = (sx / 1080, 1 - (CHAT_Y - n * CHAT_H) / 1920); s.keyframe_insert("location", frame=fp + 2)
        bg.transform.offset_y = (n - 1) * CHAT_H; bg.transform.keyframe_insert("offset_y", frame=fp - 1)
        bg.transform.offset_y = n * CHAT_H; bg.transform.keyframe_insert("offset_y", frame=fp + 2)
    fade_out([bg] + ts, f1)

SB_Y0, SB_RH, SB_TS, SB_RS = 520, 50, 40, 34
def scoreboard(i, s0, s1, title, rows, new=(), SB_Y0=SB_Y0):
    f0, f1 = F(s0), F(min(s1, TL["total"] - 0.05))
    Wd = int(max([pfw(title, SB_TS) + 40] + [pfw(n, SB_RS) + pfw(str(v), SB_RS) + 70 for n, v in rows]))
    H = SB_RH * (len(rows) + 1) + 14
    x0 = 1080 - 20 - Wd
    path = rect_png(f"sb{i}", [(x0, SB_Y0, Wd, SB_RH + 4, (0, 0, 0, 0.62)), (x0, SB_Y0 + SB_RH + 4, Wd, H - SB_RH - 4, (0, 0, 0, 0.42))])
    off = Wd + 60
    bg = img_strip(f"sbbg{i}", path, 45, f0, f1)
    for f, o in ((f0, off), (f0 + 7, 0)):
        bg.transform.offset_x = o; bg.transform.keyframe_insert("offset_x", frame=f)
    items = [(txt_strip(f"sbt{i}", title, 46, f0, f1, SB_TS, YEL, "CENTER"), x0 + Wd / 2, SB_Y0 + SB_RH / 2 + 2)]
    for r, (name, val) in enumerate(rows):
        y = SB_Y0 + SB_RH * (r + 1) + SB_RH / 2 + 8
        items.append((txt_strip(f"sbn{i}_{r}", name, 47 + 2 * r, f0, f1, SB_RS, YEL if r in new else WHT), x0 + 16, y))
        items.append((txt_strip(f"sbv{i}_{r}", str(val), 48 + 2 * r, f0, f1, SB_RS, RED_S, "RIGHT"), x0 + Wd - 16, y))
    for s, x, y in items:
        for f, o in ((f0, off), (f0 + 7, 0)):
            s.location = ((x + o) / 1080, 1 - y / 1920); s.keyframe_insert("location", frame=f)
    fade_out([bg] + [s for s, _, _ in items], f1)

SB = [(WE(8, 8) + 0.3, S(9) + 1.8, "BÓJKA O KRÓLA", [("Wojciech", "przeciw"), ("Jan", "za"), ("Sarmata", "bije obu")], {2}),
      (W(13, 10) + 0.2, TL["total"], "SZLACHCIC CHCE:", [("Pić", "100%"), ("Kłócić się", "100%"), ("Myśleć", "0%")], {2}, 720)]
for i, sb in enumerate(SB):
    scoreboard(i, *sb)

# ---------------------------------------------------------------- audio
def snd(name, path, ch, sec, vol):
    s = strips.new_sound(name=name, filepath=path, channel=ch, frame_start=F(sec))
    s.volume = vol
    return s

VOICE = TL["voice_file"] if os.path.isabs(TL["voice_file"]) else os.path.join(HERE, TL["voice_file"])
snd("voice", VOICE, 7, 0, 1.0)
if MUSIC_FILE and MUSIC > 0:
    mus = snd("music", MUSIC_FILE, 8, 0, MUSIC)
    mus.frame_final_end = scn.frame_end + 1
    fe = scn.frame_end
    for f, v in ((1, 0.0), (F(1.2), MUSIC), (fe - int(3.0 * FPS), MUSIC), (fe, 0.0)):
        mus.volume = v; mus.keyframe_insert("volume", frame=f)

def write_wav(name, sig, sr=44100):
    p = os.path.join(AUD, f"sfx_{name}.wav")
    if os.path.exists(p):
        return
    sig = np.clip(sig / max(1e-6, np.abs(sig).max()) * 0.9, -1, 1)
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((sig * 32000).astype("<i2").tobytes())

def synth_sfx():
    sr = 44100; rng = np.random.default_rng(5)
    T = lambda d: np.arange(int(sr * d)) / sr
    t = T(0.9); s = np.zeros_like(t)                      # glug-glug (drinking)
    for st in (0.0, 0.22, 0.44, 0.66):
        m = (t >= st) & (t < st + 0.18); tt = t[m] - st
        s[m] += np.sin(2 * np.pi * (180 + 260 * tt) * tt) * np.exp(-tt * 14)
    write_wav("glug", s)
    t = T(0.6); s = np.zeros_like(t)                      # goblets clink
    for f0, st in ((2600, 0.0), (3150, 0.04)):
        m = t >= st; tt = t[m] - st; s[m] += np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 9)
    write_wav("clink", s)
    t = T(1.2); s = np.zeros_like(t)                      # drunk hiccup "hik!"
    m = t < 0.12; s[m] = np.sin(2 * np.pi * (600 - 1800 * t[m]) * t[m]) * np.exp(-t[m] * 20) + 0.3 * rng.standard_normal(m.sum()) * np.exp(-t[m] * 40)
    write_wav("hic", s)
    t = T(0.35); s = np.sin(2 * np.pi * (140 - 200 * t) * t) * np.exp(-t * 14) + 0.6 * rng.standard_normal(len(t)) * np.exp(-t * 40)
    write_wav("punch", s)
    t = T(0.9); s = np.zeros_like(t)                      # achievement ding
    for f0, st in ((784, 0.0), (1175, 0.12)):
        m = t >= st; tt = t[m] - st
        s[m] += 0.35 * np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 5) + 0.1 * np.sin(4 * np.pi * f0 * tt) * np.exp(-tt * 8)
    write_wav("ding", s)
synth_sfx()

SFX = [("wind", S(1) + 0.1, 0.2), ("horn", S(1) + 0.6, 0.15), ("chime", S(1) + 0.3, 0.2),
       ("wind", S(2), 0.15), ("heart", S(2) + 0.5, 0.35), ("heart", S(2) + 2.2, 0.3), ("chime", W(2, 4), 0.25),
       ("laugh", S(3) + 1.0, 0.25), ("clink", W(3, 4), 0.35),
       ("glug", S(4) + 0.6, 0.3), ("clink", S(4) + 1.4, 0.3), ("laugh", S(4) + 0.3, 0.15), ("hic", W(4, 5), 0.35),
       ("thud", W(4, 6) + 0.35, 0.35), ("thud", W(4, 8) + 0.5, 0.4), ("glug", W(4, 8) + 0.9, 0.25),
       ("chime", W(5, 7) - 0.15, 0.25), ("hic", W(5, 4), 0.25),
       ("crack", W(6, 1) + 0.25, 0.25), ("whoosh", W(6, 5) - 0.1, 0.3), ("clash", W(6, 5) + 0.15, 0.3), ("laugh", W(6, 5) + 0.4, 0.2),
       ("thud", W(7, 1), 0.3), ("thud", W(7, 2), 0.3), ("thud", W(7, 4), 0.3),
       ("whoosh", W(8, 0), 0.25)] + \
      [("punch", W(8, 0) + 0.15 + k * 0.3, 0.35) for k in range(10)] + \
      [("clash", W(8, 4), 0.25), ("crack", W(8, 4) + 0.75, 0.35), ("clink", W(8, 2) + 0.8, 0.3), ("laugh", W(8, 3), 0.25),
       ("chime", W(8, 8) - 0.05, 0.3),
       ("wind", S(9), 0.15), ("heart", S(9) + 0.4, 0.3), ("chime", W(9, 5) - 0.1, 0.25),
       ("whoosh", W(10, 6) - 0.1, 0.25), ("glug", W(10, 8) + 0.2, 0.45), ("glug", W(10, 8) + 1.1, 0.35),
       ("typing", S(11) + 0.2, 0.15), ("laugh", W(11, 1) + 0.1, 0.3), ("chime", W(11, 2), 0.25),
       ("chime", W(12, 3), 0.25), ("whoosh", W(12, 5) - 0.1, 0.3), ("laugh", W(12, 6) + 0.2, 0.3), ("hic", W(12, 8), 0.3),
       ("glug", W(13, 6) - 0.1, 0.35), ("clink", W(13, 7), 0.3), ("thud", W(13, 10), 0.35), ("punch", W(13, 10) + 0.3, 0.3), ("laugh", W(13, 10) + 0.6, 0.2)]
for sec, _, _ in ADV:
    SFX.append(("ding", sec, 0.6))
for i, (n, sec, v) in enumerate(SFX):
    p = os.path.join(AUD, f"sfx_{n}.wav")
    if os.path.exists(p) and sec < TL["total"] - 0.2:
        snd(f"sfx_{n}_{i}", p, 100 + (i % 8), sec, v * 0.6)
    else:
        print("SFX SKIPPED", n, sec)

# ---------------------------------------------------------------- output
os.makedirs(os.path.join(HERE, "final"), exist_ok=True)
if STILL is not None:
    scn.frame_set(F(STILL))
    scn.render.image_settings.file_format = "PNG"
    os.makedirs(os.path.join(HERE, "renders", "preview"), exist_ok=True)
    scn.render.filepath = os.path.join(HERE, "renders", "preview", f"edit_{STILL:05.1f}.png")
    bpy.ops.render.render(write_still=True)
else:
    im = scn.render.image_settings
    setattrs(im, (("media_type", "VIDEO"),))
    im.file_format = "FFMPEG"
    ff = scn.render.ffmpeg
    ff.format = "MPEG4"; ff.codec = "H264"; ff.constant_rate_factor = "HIGH"; ff.ffmpeg_preset = "GOOD"
    ff.audio_codec = "AAC"; ff.audio_bitrate = 192; ff.audio_channels = "STEREO"; ff.audio_mixrate = 44100
    scn.render.filepath = os.path.join(HERE, "final", OUT)
    bpy.ops.render.render(animation=True)
print("EDIT_DONE")
