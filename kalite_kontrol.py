#!/usr/bin/env python3
"""Bitmiş video kontrolü: boyut, ses, siyah/donuk bölümler, ses yüksekliği. Kullanım: kalite_kontrol.py video.mp4"""
import json, re, subprocess as sp, sys

def ff(*a):
    return sp.run(["ffmpeg", "-hide_banner", "-nostats", *a, "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr

f = sys.argv[1]
r = sp.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f], capture_output=True, text=True, check=True)
J = json.loads(r.stdout)
v = next(s for s in J["streams"] if s["codec_type"] == "video")
bak = []
print(f"{v['width']}x{v['height']}, {float(J['format']['duration']):.1f} sn")
if (v["width"], v["height"]) != (1080, 1920): bak.append("boyut 1080x1920 degil")
e = ff("-i", f, "-an", "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=0.001:d=1.5")
for a in re.findall(r"black_start:([\d.]+)", e): bak.append(f"siyah bolum {a} sn")
for a in re.findall(r"freeze_start: ([\d.]+)", e): bak.append(f"donuk bolum {a} sn")
if any(s["codec_type"] == "audio" for s in J["streams"]):
    e = ff("-i", f, "-vn", "-af", "ebur128=peak=true").split("Summary:")[-1]
    I, P = (float(m[1]) if (m := re.search(k, e)) else float("nan") for k in (r"I:\s+(-?[\d.]+)", r"Peak:\s+(-?[\d.]+)"))
    print(f"ses {I} LUFS, tepe {P} dB")
    if not -16 <= I <= -12.5: bak.append("ses yuksekligi -14 LUFS'tan uzak")
    if P > -0.5: bak.append("tepe cok yuksek")
else:
    bak.append("ses yok")
print("\n".join("BAK: " + x for x in bak) or "TEMIZ")
