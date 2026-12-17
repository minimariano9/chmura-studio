#!/usr/bin/env python3
"""story.json -> out/<slug>/voice.wav, voice.mp3, timing.json, captions.srt

Uses edge-tts (free Microsoft neural voices) and records the exact start/end of
every beat (sentence) and every word. Needs: pip install edge-tts, and ffmpeg.
Usage: python voiceover.py stories/my_video.json
"""
import asyncio
import json
import os
import re
import subprocess
import sys
import time
import wave

SR = 24000      # edge-tts output rate
LEAD = 0.3      # silence before the first beat (s)
TAIL = 0.6      # silence after the last beat (s)


def norm(w):
    return re.sub(r"[^\w]", "", w.lower())


async def synth(text, voice, rate, pitch):
    import edge_tts
    try:  # edge-tts >= 7 only sends word timings when asked
        comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    except TypeError:
        comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    audio, words = bytearray(), []
    async for ch in comm.stream():
        if ch["type"] == "audio":
            audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            s = ch["offset"] / 1e7
            words.append((s, s + ch["duration"] / 1e7, ch["text"]))
    if not audio:
        raise RuntimeError("no audio received")
    return bytes(audio), words


def decode(mp3):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "s16le", "-ac", "1",
                        "-ar", str(SR), "pipe:1"], input=mp3, capture_output=True, check=True)
    return p.stdout


def even_split(text, dur):
    """Fallback when the service sends no word timings: spread words by length."""
    toks = text.split()
    total = sum(len(t) for t in toks) or 1
    t, out = 0.05, []
    for tok in toks:
        d = (dur - 0.1) * len(tok) / total
        out.append((t, t + d, re.sub(r"[^\w'-]", "", tok) or tok))
        t += d
    return out


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: python voiceover.py story.json")
    st = json.load(open(sys.argv[1], encoding="utf-8-sig"))  # -sig: accept a Windows BOM
    slug = st["slug"]
    if not re.fullmatch(r"[A-Za-z0-9_-]+", slug):
        sys.exit("slug may only contain letters, digits, _ and -")
    voice = st.get("voice", "pl-PL-MarekNeural")
    if "Neural" not in voice:
        sys.exit(f"voice {voice!r}: this pipeline uses edge-tts voices (names containing 'Neural')")
    rate, pitch = st.get("rate", "+0%"), st.get("pitch", "+0Hz")
    keys = {norm(k) for k in st.get("keywords", [])}

    out = os.path.join("out", slug)
    os.makedirs(out, exist_ok=True)
    pcm = bytearray(b"\0\0" * int(LEAD * SR))
    beats, words = [], []

    for i, b in enumerate(st["beats"]):
        start = len(pcm) / 2 / SR
        for attempt in range(5):
            try:
                mp3, wb = asyncio.run(synth(b["text"], voice, rate, pitch))
                break
            except Exception as e:  # flaky connection: retry
                if attempt == 4:
                    raise
                print(f"  retry {attempt + 1}: {e}")
                time.sleep(3 * (attempt + 1))
        raw = decode(mp3)
        dur = len(raw) / 2 / SR
        wb = wb or even_split(b["text"], dur)
        pcm += raw
        for j, (ws, we, w) in enumerate(wb):
            words.append({"w": w, "start": round(start + ws, 3), "end": round(start + we, 3),
                          "key": norm(w) in keys, "beat": b["id"], "last": j == len(wb) - 1})
        beats.append({"id": b["id"], "start": round(start, 3), "end": round(start + dur, 3),
                      "text": b["text"]})
        last = i == len(st["beats"]) - 1
        pause = TAIL if last else float(b.get("pause", 0.3))
        pcm += b"\0\0" * int(pause * SR)
        print(f"{b['id']:>12}  {start:6.2f} - {start + dur:6.2f}  {b['text']}")

    total = len(pcm) / 2 / SR
    wav = os.path.join(out, "voice.wav")
    with wave.open(wav, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(bytes(pcm))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "libmp3lame",
                    "-b:a", "192k", os.path.join(out, "voice.mp3")], check=True)

    json.dump({"duration": round(total, 3), "beats": beats, "words": words},
              open(os.path.join(out, "timing.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    with open(os.path.join(out, "captions.srt"), "w", encoding="utf-8") as f:
        for n, w in enumerate(words, 1):
            f.write(f"{n}\n{srt_time(w['start'])} --> {srt_time(w['end'])}\n{w['w']}\n\n")

    print(f"duration {total:.1f} s" + ("  (over 60 s!)" if total > 60 else ""))
    print(f"done: {out}/voice.mp3")


if __name__ == "__main__":
    main()
