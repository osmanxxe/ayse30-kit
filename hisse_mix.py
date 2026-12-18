"""Seslendirmenin (ses/esyn.mp3) üstüne hafif arka plan müziği + ses efektleri ekler -> ses/csai_mix.mp3
Sonra: python3 make_esyn.py   (tek seferde)  veya parça parça + AUDIO=ses/csai_mix.mp3 OUT=video/ESYN_Hikaye.mp4 python3 birlestir.py"""
import subprocess, os
os.environ.setdefault("GUN", "01")
import make_hisse as M
from ff import FFMPEG
T = M.TIMES; D = M.DUR
def at(i): return T[i][0]
inputs = ["-i", M.AUDIO]
fl = []; labels = ["[v]"]; n = 1
fl.append("[0:a]volume=1.0[v]")
def add(src, delay, vol, post=""):
    global n
    inputs.extend(["-f", "lavfi", "-i", src]); ms = int(delay * 1000)
    fl.append(f"[{n}:a]{post}adelay={ms}|{ms},volume={vol}[a{n}]"); labels.append(f"[a{n}]"); n += 1
# arka plan: yumuşak pad (La minör) + hafif nabız
for f in (110, 164.8, 220):
    add(f"sine=f={f}:d={D+1}", 0, 0.035, "tremolo=f=0.6:d=0.4,")
add(f"sine=f=55:d={D+1}", 0, 0.05, "tremolo=f=2.0:d=0.9,")
# efektler
add("anoisesrc=d=0.6:c=pink:a=0.5", 0.0, 0.5, "highpass=f=800,afade=t=in:d=0.2,afade=t=out:st=0.25:d=0.35,")       # açılış whoosh
add("aevalsrc='sin(2*PI*(280+420*t)*t)':d=%.2f:s=44100" % max(1.0, T[4][1] - T[4][0]), at(4), 0.10, "afade=t=out:st=%.2f:d=0.4," % max(0.5, T[4][1] - T[4][0] - 0.4))  # yükseliş
add("sine=f=1320:d=0.5", at(5), 0.22, "afade=t=out:st=0.05:d=0.45,")                                                  # ding (ticker)
add("sine=f=520:d=0.35", at(7), 0.20, "afade=t=out:st=0.05:d=0.3,")                                                    # uyarı tonu
add("anoisesrc=d=0.4:c=pink:a=0.5", at(9), 0.35, "highpass=f=1000,afade=t=out:st=0.1:d=0.3,")                         # sahne geçişi
add("sine=f=880:d=0.4", at(12), 0.18, "afade=t=out:st=0.05:d=0.35,")                                                   # kapanış
fl.append("".join(labels) + f"amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.95[o]")
out = str(M.ROOT / "ses" / f"hisse_gun{M.GUN}_mix.mp3")
subprocess.run([FFMPEG, "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fl), "-map", "[o]", "-t", f"{D:.2f}", out], check=True)
print("karışım:", out)
