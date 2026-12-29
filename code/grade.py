#!/usr/bin/env python3
"""Grade raw replacement frames to the finished-film look and burn titles for that film time."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

RAW = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
START = dict(s00=0, s01=10, s02=23, s03=35, s04=46, s05=59, s06=71, s07=83, s08=96, s09=112, s10=123, s11=147)
FONT = subprocess.run(["fc-match", "-f", "%{file}", "serif:bold"], capture_output=True, text=True).stdout.strip()
TITLES = [
    (.6, "FOUR YEARS AGO", 3.2, "decathlon final, last event"),
    (10.3, "TONIGHT", 2.6, "event 1 - 100 metres"),
    (23.3, "LONG JUMP", 2.3, "event 2"),
    (35.3, "SHOT PUT", 2.3, "event 3"),
    (46.3, "HIGH JUMP", 2.3, "event 4"),
    (59.3, "400 METRES", 2.3, "event 5"),
    (71.3, "110 METRES HURDLES", 2.3, "event 6"),
    (83.3, "DISCUS", 2.3, "event 7"),
    (96.3, "POLE VAULT", 2.3, "event 8"),
    (112.3, "JAVELIN", 2.3, "event 9"),
    (123.3, "1500 METRES", 2.6, "event 10 - the last chance"),
]
GRADE = "scale=1280:536:flags=lanczos,unsharp=5:5:.35,eq=contrast=1.05:saturation=.94,colorbalance=rs=-.015:bs=.03:rh=.02:bh=-.02,vignette=PI/5.5,noise=alls=4:allf=t"

def alpha(t, start, dur):
    if t < start or t > start + dur + 0.4:
        return 0.0
    if t < start + 0.35:
        return (t - start) / 0.35
    if t < start + dur:
        return 1.0
    return max(0.0, 1 - (t - start - dur) / 0.4)

def draw_titles(path, film_t):
    im = Image.open(path).convert("RGBA")
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(overlay)
    w, h = im.size
    for start, title, dur, sub in TITLES:
        a = alpha(film_t, start, dur)
        if a <= 0:
            continue
        fa = int(255 * 0.92 * a)
        sa = int(255 * 0.6 * a)
        f1 = ImageFont.truetype(FONT, 34)
        f2 = ImageFont.truetype(FONT, 19)
        for text, font, y in ((title, f1, h - 86), (sub, f2, h - 44)):
            dr.text((58, y + 2), text, font=font, fill=(0, 0, 0, sa))
            dr.text((56, y), text, font=font, fill=(255, 255, 255, fa))
    Image.alpha_composite(im, overlay).convert("RGB").save(path, quality=92)

n = 0
for name in sorted(os.listdir(RAW)):
    if not name.endswith(".jpg"):
        continue
    scene, fr = name[:-4].split("_")
    fr = int(fr)
    film_t = START[scene] + (fr - 1) / 24
    src = os.path.join(RAW, name)
    dst = os.path.join(OUT, name)
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", GRADE, "-q:v", "2", dst])
    draw_titles(dst, film_t)
    n += 1
print("graded", n)
