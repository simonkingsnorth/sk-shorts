#!/usr/bin/env python3
"""Build a 1080x1920 Simon Kingsnorth Short from a talking-head clip.

Layout (matches the first short, 2026-12-01-clarity-test):
  top: "MARKETING TIP" label + two-line headline, last word highlighted yellow
  middle: avatar band 1080x696 at y=540
  below: caption phrases timed across the clip
  yellow rule at y=1600 (14px), "Simon Kingsnorth" at the bottom

Usage: build_short.py spec.json avatar.mp4 out.mp4
spec.json: {"line1": "Finish this sentence", "line2": "before you", "highlight": "post",
            "captions": ["Before you post, finish this sentence:", ...]}
avatar.mp4 must contain the narration audio. Captions are spread evenly by
character count over the clip duration.
"""
import json, subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BG, INK, YEL = (245, 244, 247), (29, 29, 31), (248, 220, 76)
BAND_Y, BAND_H = 540, 696
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"

def font(w, s):
    return ImageFont.truetype(F % w, s)

def centred(d, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = word
    lines.append(cur)
    return lines

def base(spec):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    centred(d, 196, "MARKETING TIP", font("Bold", 30), INK)
    fh = font("Bold", 74)
    centred(d, 290, spec["line1"], fh, INK)
    l2, hl = spec["line2"] + " ", spec["highlight"]
    tw = d.textlength(l2 + hl, font=fh)
    x = (W - tw) / 2
    d.text((x, 395), l2, font=fh, fill=INK)
    d.text((x + d.textlength(l2, font=fh), 395), hl, font=fh, fill=(240, 190, 0))
    d.rectangle([0, 1600, W, 1613], fill=(245, 194, 0))
    centred(d, 1700, "Simon Kingsnorth", font("Bold", 34), INK)
    return im

def caption_img(spec, text):
    im = base(spec)
    d = ImageDraw.Draw(im)
    f = font("Bold", 56)
    y = 1290
    for ln in wrap(d, text, f, 780):
        centred(d, y, ln, f, INK)
        y += 78
    return im

def main(spec_p, avatar, out):
    spec = json.load(open(spec_p))
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", avatar]).decode())
    caps = spec["captions"]
    total = sum(len(c) for c in caps)
    tmp = tempfile.mkdtemp()
    t, parts = 0.0, []
    for i, c in enumerate(caps):
        p = os.path.join(tmp, "c%02d.png" % i)
        caption_img(spec, c).save(p)
        end = dur if i == len(caps) - 1 else t + dur * len(c) / total
        parts.append((p, t, end)); t = end
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", avatar]
    for p, _, _ in parts:
        cmd += ["-loop", "1", "-i", p]
    fc = ["[0:v]scale=%d:-2,crop=%d:%d,setsar=1[av]" % (W, W, BAND_H)]
    prev = "[bg]"
    fc.append("color=c=black:s=%dx%d:r=25:d=%.3f[bg]" % (W, H, dur))
    for i, (_, a, b) in enumerate(parts):
        fc.append("%s[%d:v]overlay=0:0:enable='between(t,%.3f,%.3f)':shortest=0[o%d]" % (prev, i + 1, a, b, i))
        prev = "[o%d]" % i
    fc.append("%s[av]overlay=0:%d[v]" % (prev, BAND_Y))
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "0:a",
            "-t", "%.3f" % dur, "-r", "25", "-c:v", "libx264", "-preset", "slow",
            "-crf", "20", "-maxrate", "2800k", "-bufsize", "5600k",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
            "-movflags", "+faststart", out]
    subprocess.check_call(cmd)

if __name__ == "__main__":
    main(*sys.argv[1:4])
