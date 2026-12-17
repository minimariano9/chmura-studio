#!/usr/bin/env python3
"""out/<slug>/timing.json (voiceover.py, edge-tts word timings) -> blender/<film>/audio/timeline.json + words.json
(the format blocky_lib / the shot files / edit.py expect).  One beat = one shot.
Usage: python blender/make_tl.py out/pijanstwo/timing.json blender/pijanstwo [--lead 0.25] [--tail 1.2]"""
import json, os, re, sys

a = sys.argv[1:]
src, film = a[0], a[1]
LEAD = float(a[a.index("--lead") + 1]) if "--lead" in a else 0.25   # picture cuts this long before the voice starts
TAIL = float(a[a.index("--tail") + 1]) if "--tail" in a else 1.2    # extra hold after the last word
T = json.load(open(src, encoding="utf-8"))
beats, words = T["beats"], T["words"]
total = round(max(T["duration"], beats[-1]["end"] + TAIL), 3)
shots, wj = [], {}
for i, b in enumerate(beats):
    start = 0.0 if i == 0 else round(b["start"] - LEAD, 3)
    shots.append({"shot": i + 1, "start": start, "voice_start": b["start"], "voice_len": round(b["end"] - b["start"], 3),
                  "text": b["text"], "phrases": [[b["start"], b["end"]]]})
for i, s in enumerate(shots):
    nxt = shots[i + 1]["start"] if i + 1 < len(shots) else total
    s["length"] = round(nxt - s["start"], 3)
for i, b in enumerate(beats):
    ws = [w for w in words if w["beat"] == b["id"]]
    toks = [t for t in re.findall(r"[^\s–—…]+", b["text"]) if t.strip(".,!?…:;„”\"")]
    out = []
    for k, w in enumerate(ws):
        tok = toks[k] if len(toks) == len(ws) else w["w"]
        word = tok.strip(".,!?…:;„”\"").upper()
        out.append([word, w["start"], w["end"], tok[-1] in ".,!?…:;”"])
    if len(toks) != len(ws):
        print("WARN word count", b["id"], len(toks), len(ws))
    wj[str(i + 1)] = out
    # real speech phrases: split the beat at gaps > 0.18 s between words
    ph, cur = [], [ws[0]["start"], ws[0]["end"]]
    for w0, w1 in zip(ws, ws[1:]):
        if w1["start"] - w0["end"] > 0.18:
            ph.append(cur); cur = [w1["start"], w1["end"]]
        else:
            cur[1] = w1["end"]
    ph.append(cur); shots[i]["phrases"] = [[round(x, 3) for x in p] for p in ph]
os.makedirs(os.path.join(film, "audio"), exist_ok=True)
json.dump({"total": total, "voice_file": "audio/voice.mp3", "shots": shots},
          open(os.path.join(film, "audio", "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(wj, open(os.path.join(film, "audio", "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for s in shots:
    print(f"{s['shot']:2d} {s['start']:6.2f} +{s['length']:5.2f}  {s['text']}")
print("total", total, "frames", round(total * 30))
