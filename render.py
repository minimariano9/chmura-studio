#!/usr/bin/env python3
"""story.json + out/<slug>/timing.json -> out/<slug>/video.mp4  (1080x1920, 30 fps)

Each beat (sentence) = one shot: a photo with slow zoom/pan (or a video clip),
cut exactly to its sentence. Word-by-word captions with the spoken word highlighted,
optional background music ducked under the voice, final mix at -14 LUFS.

Heavy work: meant for GitHub Actions. Locally only run the plan:
    DRY=1 python render.py stories/my_video.json     (PowerShell: $env:DRY=1; python render.py ...)
"""
import json
import os
import re
import shutil
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
MOTIONS = ["zoom_in", "pan_right", "zoom_out", "pan_left"]
VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}
SEG_ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-an"]
DRY = os.environ.get("DRY") == "1"


def load(p):
    with open(p, encoding="utf-8-sig") as f:  # -sig: accept files saved with a BOM on Windows
        return json.load(f)


def run(cmd):
    subprocess.run(cmd, check=True)


# ---------- style ----------

DEFAULT_STYLE = {
    "font": "Anton", "font_size": 100, "uppercase": True,
    "text_color": "#FFFFFF", "active_color": "#FFE135", "key_color": "#3DF5FF",
    "outline_color": "#000000", "outline": 7, "shadow": 3,
    "caption_words": 3, "caption_margin_v": 640, "active_scale": 115,
    "title_size": 78, "title_color": "#FFFFFF", "title_box_color": "#000000",
    "motion_strength": 0.14, "bg_color": "#101014", "music_vol": 0.12,
}


def get_style(st):
    s = dict(DEFAULT_STYLE)
    path = st.get("style", "style.json")
    if os.path.exists(path):
        s.update(load(path))
    s.update(st.get("style_override", {}))
    return s


def ass_col(hexs, alpha=0):
    h = hexs.lstrip("#")
    return f"&H{alpha:02X}{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def tag_col(hexs):
    """Inline override colour (\\c&HBBGGRR), without alpha."""
    h = hexs.lstrip("#")
    return f"&H{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def ass_time(t):
    cs = int(round(max(t, 0) * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def esc(t):
    return t.replace("\\", "").replace("{", "(").replace("}", ")")


# ---------- timing ----------

def estimate_timing(st):
    """Rough timing for DRY runs before the voice exists."""
    wps = 2.3 if st.get("voice", "pl-").startswith("pl-") else 2.6
    t, beats, words = 0.3, [], []
    for b in st["beats"]:
        toks = b["text"].split()
        d = max(len(toks) / wps, 1.0)
        for j, tok in enumerate(toks):
            ws = t + d * j / len(toks)
            words.append({"w": re.sub(r"[^\w'-]", "", tok) or tok, "start": ws,
                          "end": ws + d / len(toks), "key": False, "beat": b["id"],
                          "last": j == len(toks) - 1})
        beats.append({"id": b["id"], "start": t, "end": t + d, "text": b["text"]})
        t += d + float(b.get("pause", 0.3))
    keys = {re.sub(r"[^\w]", "", k.lower()) for k in st.get("keywords", [])}
    for w in words:
        w["key"] = re.sub(r"[^\w]", "", w["w"].lower()) in keys
    return {"duration": t + 0.3, "beats": beats, "words": words}


# ---------- captions ----------

def build_ass(st, timing, s):
    n = int(st.get("caption_words", s["caption_words"]))
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{s['font']},{s['font_size']},{ass_col(s['text_color'])},{ass_col(s['text_color'])},{ass_col(s['outline_color'])},{ass_col('#000000', 0x60)},0,0,0,0,100,100,1,0,1,{s['outline']},{s['shadow']},2,90,90,{s['caption_margin_v']},1
Style: Title,{s['font']},{s['title_size']},{ass_col(s['title_color'])},{ass_col(s['title_color'])},{ass_col(s['title_box_color'], 0x30)},{ass_col(s['title_box_color'], 0x30)},0,0,0,0,100,100,1,0,3,18,0,8,80,80,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    title = st.get("on_screen_title")
    if title and timing["beats"]:
        b0 = timing["beats"][0]
        txt = esc(title.upper() if s["uppercase"] else title)
        ev.append(f"Dialogue: 1,{ass_time(0)},{ass_time(b0['end'] + 0.2)},Title,,0,0,0,,{{\\fad(0,200)}}{txt}")

    # chunks of n words, never crossing a beat
    chunks, cur = [], []
    for w in timing["words"]:
        if cur and (len(cur) == n or cur[-1]["beat"] != w["beat"]):
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)

    act, key = tag_col(s["active_color"]), tag_col(s["key_color"])
    sc = int(s["active_scale"])
    for ci, ch in enumerate(chunks):
        nxt = chunks[ci + 1][0]["start"] if ci + 1 < len(chunks) else timing["duration"]
        ch_end = min(ch[-1]["end"] + 0.35, nxt)
        for j, w in enumerate(ch):
            t0 = w["start"]
            t1 = ch[j + 1]["start"] if j + 1 < len(ch) else ch_end
            if t1 - t0 < 0.02:
                continue
            parts = []
            for k, x in enumerate(ch):
                word = esc(x["w"].upper() if s["uppercase"] else x["w"])
                if k == j:
                    parts.append(f"{{\\c{act}&\\fscx100\\fscy100\\t(0,90,\\fscx{sc}\\fscy{sc})}}{word}{{\\r}}")
                elif x["key"]:
                    parts.append(f"{{\\c{key}&}}{word}{{\\r}}")
                else:
                    parts.append(word)
            pop = "{\\fad(60,0)}" if j == 0 else ""
            ev.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    return hdr + "\n".join(ev) + "\n"


# ---------- shots ----------

def shot_source(b):
    """photo: "photos/x.jpg"  or  clip: ["footage/x.mp4", start_s]"""
    if b.get("photo"):
        return b["photo"], 0.0
    if b.get("clip"):
        c = b["clip"]
        return (c[0], float(c[1]) if len(c) > 1 else 0.0) if isinstance(c, list) else (c, 0.0)
    return None, 0.0


def fix_photo(src, tmpdir, i):
    """Apply phone EXIF rotation so photos are never sideways."""
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return src
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    out = os.path.join(tmpdir, f"photo_{i:02d}.jpg")
    im.save(out, quality=95)
    return out


def seg_cmd(src, start, frames, motion, strength, bg, outp):
    if src is None:
        c = bg.lstrip("#")
        return ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=0x{c}:s={W}x{H}:r={FPS}",
                "-frames:v", str(frames), *SEG_ENC, outp]
    if os.path.splitext(src)[1].lower() in VIDEO_EXT:
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},format=yuv420p"
        return ["ffmpeg", "-y", "-v", "error", "-stream_loop", "-1", "-ss", str(start), "-i", src,
                "-vf", vf, "-frames:v", str(frames), *SEG_ENC, outp]
    N, s = max(frames - 1, 1), strength
    z = {"zoom_in": f"1+{s}*on/{N}", "zoom_out": f"1+{s}-{s}*on/{N}",
         "pan_right": f"1+{s}", "pan_left": f"1+{s}", "none": "1"}[motion]
    x = {"pan_right": f"(iw-iw/zoom)*on/{N}", "pan_left": f"(iw-iw/zoom)*(1-on/{N})"}.get(
        motion, "iw/2-(iw/zoom/2)")
    vf = (f"scale={2 * W}:{2 * H}:force_original_aspect_ratio=increase,crop={2 * W}:{2 * H},setsar=1,"
          f"zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},format=yuv420p")
    return ["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", vf, "-frames:v", str(frames), *SEG_ENC, outp]


# ---------- main ----------

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: python render.py story.json")
    st = load(sys.argv[1])
    slug = st["slug"]
    if not re.fullmatch(r"[A-Za-z0-9_-]+", slug):
        sys.exit("slug may only contain letters, digits, _ and -")
    s = get_style(st)
    out = os.path.join("out", slug)
    tpath = os.path.join(out, "timing.json")
    if os.path.exists(tpath):
        timing, est = load(tpath), False
    elif DRY:
        timing, est = estimate_timing(st), True
    else:
        sys.exit(f"{tpath} missing: run voiceover.py first")
    os.makedirs(out, exist_ok=True)

    D = timing["duration"]
    tb = {b["id"]: b for b in timing["beats"]}
    beats = st["beats"]
    # shot i runs from beat i start (0 for the first) to beat i+1 start (end of video for the last)
    bounds = [0.0] + [tb[b["id"]]["start"] for b in beats[1:]] + [D]
    fb = [round(t * FPS) for t in bounds]

    plan, warn = [], []
    for i, b in enumerate(beats):
        src, start = shot_source(b)
        if src and not os.path.exists(src):
            warn.append(f"missing file {src} (beat {b['id']}): dark background used")
            src = None
        motion = b.get("motion", MOTIONS[i % len(MOTIONS)])
        if motion not in MOTIONS + ["none"]:
            warn.append(f"unknown motion {motion!r} in beat {b['id']}: using zoom_in")
            motion = "zoom_in"
        plan.append((b, src, start, fb[i + 1] - fb[i], motion))

    print(f"{slug}: {D:.1f} s{' (ESTIMATED, no voice yet)' if est else ''}, {len(beats)} shots")
    for b, src, start, frames, motion in plan:
        print(f"  {b['id']:>12}  {frames / FPS:5.2f} s  {motion:9}  {src or '(dark background)'}")
    for w in warn:
        print("  WARNING:", w)
    if D > 60:
        print(f"  WARNING: {D:.0f} s is over 60 s; shorter videos usually perform better")

    ass = build_ass(st, timing, s)
    with open(os.path.join(out, "captions_preview.ass" if est else "captions.ass"), "w", encoding="utf-8") as f:
        f.write(ass)
    post = {k: st[k] for k in ("title", "caption", "hashtags") if k in st}
    if post:
        json.dump(post, open(os.path.join(out, "post.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if DRY:
        print("DRY run: nothing rendered")
        return

    tmp = os.path.join(out, "_seg")
    os.makedirs(tmp, exist_ok=True)
    lst = []
    for i, (b, src, start, frames, motion) in enumerate(plan):
        if src and os.path.splitext(src)[1].lower() not in VIDEO_EXT:
            src = fix_photo(src, tmp, i)
        seg = os.path.join(tmp, f"seg_{i:02d}.mp4")
        print(f"shot {i + 1}/{len(plan)}: {b['id']}")
        run(seg_cmd(src, start, frames, motion, float(s["motion_strength"]), s["bg_color"], seg))
        lst.append(f"file '{os.path.abspath(seg)}'")
    with open(os.path.join(tmp, "list.txt"), "w") as f:
        f.write("\n".join(lst) + "\n")
    silent = os.path.join(tmp, "silent.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"),
         "-c", "copy", silent])

    music = st.get("music")
    if music and not os.path.exists(music):
        print(f"WARNING: music {music} missing, rendering without music")
        music = None
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", os.path.join(out, "voice.wav")]
    vf = f"[0:v]ass={out}/captions.ass:fontsdir=fonts[v]"
    af = "[1:a]aresample=48000,aformat=channel_layouts=stereo[vo]"
    if music:
        mv = float(st.get("music_vol", s["music_vol"]))
        cmd += ["-stream_loop", "-1", "-i", music]
        af += (f";[vo]asplit[v1][v2];[2:a]aresample=48000,aformat=channel_layouts=stereo,"
               f"volume={mv},atrim=0:{D:.3f},afade=t=out:st={max(D - 2, 0):.3f}:d=2[mu];"
               f"[mu][v2]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[md];"
               f"[v1][md]amix=inputs=2:duration=first:normalize=0[mx];"
               f"[mx]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    else:
        af += ";[vo]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"
    video = os.path.join(out, "video.mp4")
    cmd += ["-filter_complex", f"{vf};{af}", "-map", "[v]", "-map", "[a]", "-t", f"{D:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high",
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", video]
    print("final mix + captions")
    run(cmd)

    for k, f in enumerate([0.12, 0.38, 0.62, 0.88], 1):
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{D * f:.2f}", "-i", video, "-frames:v", "1",
             "-vf", "scale=540:-2", "-q:v", "3", os.path.join(out, f"frame_{k}.jpg")])
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"done: {video}")


if __name__ == "__main__":
    main()
