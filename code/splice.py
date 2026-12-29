#!/usr/bin/env python3
"""Splice graded replacement frames into a copy of the source film. Audio is copied."""
import os, subprocess, sys
SRC = "/workspace/docs/film.mp4"
OUT = sys.argv[1]
FIX = "/tmp/filmwork/graded"
# scene start times in seconds
START = dict(s00=0, s01=10, s02=23, s03=35, s04=46, s05=59, s06=71, s07=83, s08=96, s09=112, s10=123, s11=147)
# replacement windows: scene, first scene frame, last scene frame (inclusive)
WINS = [
    ("s00", 86, 154),
    ("s01", 29, 88),
    ("s02", 173, 198),
    ("s03", 44, 205),
    ("s05", 236, 270),
    ("s07", 87, 248),
    ("s08", 97, 346),
    ("s09", 92, 190),
    ("s10", 370, 398),
    ("s10", 461, 558),
]
FPS = 24
# film frame index 0-based for a scene frame
def film_i(scene, fr):
    return int(round(START[scene] * FPS)) + fr - 1

repl = {}
missing = []
for scene, a, b in WINS:
    for fr in range(a, b + 1):
        p = f"{FIX}/{scene}_{fr:04d}.jpg"
        if not os.path.exists(p):
            missing.append(p)
        else:
            repl[film_i(scene, fr)] = p
print("replacements", len(repl), "missing", len(missing))
if missing:
    print("first missing", missing[:8])
    sys.exit(2)

# extract all source frames
srcd = "/tmp/filmwork/srcframes"
os.makedirs(srcd, exist_ok=True)
if len(os.listdir(srcd)) < 3600:
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vsync", "0", f"{srcd}/f_%04d.jpg"])
n = len([x for x in os.listdir(srcd) if x.endswith(".jpg")])
print("source frames", n)
lst = "/tmp/filmwork/splice.txt"
with open(lst, "w") as f:
    for i in range(n):
        p = repl.get(i, f"{srcd}/f_{i+1:04d}.jpg")
        f.write(f"file '{p}'\nduration {1/FPS:.10f}\n")
    f.write(f"file '{repl.get(n-1, f'{srcd}/f_{n:04d}.jpg')}'\n")
subprocess.check_call([
    "ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
    "-i", SRC, "-map", "0:v", "-map", "1:a",
    "-r", "24", "-vsync", "cfr",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
    "-c:a", "copy", "-movflags", "+faststart", "-t", "152", OUT,
])
print("wrote", OUT)
