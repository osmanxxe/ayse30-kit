"""Cüzdan + Telefon (yumuşak 3D). python3 bolumler/yumusak_cuzdan.py still|ses|video|parca t0 t1"""
import os, subprocess, sys
import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
from yumusak.render import render, stills
from align2 import syl
SR = 48000; K = 1.06; SES = ROOT / "ses" / "cuzdan_wnw.wav"; D = 1.13; T = lambda x: (x + D if x >= 15.85 else x) / K
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
V = load(SES); DUR = len(V) / SR + .75
env = [float(min(1, np.sqrt(np.sum(V[int(i/50*SR):int(i/50*SR)+960]**2)/960 + 1e-12) * 5)) for i in range(int(DUR * 50))]
TICK = dict(t="WNW", a="1,05 $", b="5,25 $", p=400, n="24–31 Aralık haftalık hareket, kapanış fiyatları")
# altyazı: (başlangıç, bitiş, [grup: "GÖRÜNEN|okunan GÖRÜNEN|okunan"]) — ham saniye
C = [(0, 2.37, ["Cüzdanım", "gece yarısı", "çığlık attı!"]), (2.64, 5.19, ["Telefon uyumamış,", "gizlice bir", "hisseye bakıyordu."]),
 (5.4, 7.49, ["Bir hafta önce", "1,05|birdolarbeşsent dolardı,|tti"]), (7.69, 10.55, ["31|otuzbir Aralık'ta|Aralıkta", "5,25_$|beşdolaryirmibeşsent oldu!"]),
 (10.72, 11.67, ["Cüzdan titredi:"]), (12.07, 12.68, ["Adı ne bunun?"]), (12.96, 14.8, ["WNW!|dabılyuendabılyu"]), (14.75, 15.86, ["Bir haftada", "%400|yüzdedörtyüz hareket."]),
 (15.97, 17.8, ["Bu seans fiyatı,", "satış fiyatı değil."]), (18.13, 19.21, ["Telefon fısıldadı:"]), (19.65, 21.46, ["Analizler", "biyografideki kanalda."]),
 (21.92, 23.86, ["Cüzdan", "sabaha kadar", "analiz okudu."]), (24.23, 25.5, ["Sabah cüzdanı", "açtım,"]), (25.72, 26.85, ["içinden", "sinek çıktı!"]), (27.31, 28.86, ["Sıradaki hisseyi", "yorumlara yaz."])]
caps = []
for a, b, gs in C:
    W = [[w.split("|") if "|" in w else [w, w] for w in g.split()] for g in gs]; tot = sum(syl(s) for g in W for _, s in g); t = a
    for g in W:
        ws = []
        for d, s in g:
            e = t + (b - a) * syl(s) / tot; d = d.replace("_", " "); ws.append([d.replace("dı", "dolardı") if d == "dı" else d, T(t), T(e)]); t = e
        caps.append(dict(t0=ws[0][1] - .03, t1=ws[-1][2] + .3, w=ws))
for x, y in zip(caps, caps[1:]): x["t1"] = min(x["t1"], y["t0"])
def cam(ly, d, x=0, h=.9, ly2=None, d2=None, x2=None):
    ly2 = ly if ly2 is None else ly2; d2 = d * .92 if d2 is None else d2; x2 = x if x2 is None else x2
    return dict(p=[x, ly + h, d], l=[x, ly, 0], p2=[x2, ly2 + h * .9, d2], l2=[x2, ly2, 0])
def A(who, *keys, **k): return dict(who=who, keys=[dict(key, t=T(key.get("t", -5)) if "t" in key else -9) for key in keys], **{a: ([dict(j, t=T(j["t"])) for j in v] if a == "acts" else [[T(q) for q in s] for s in v] if a in ("trem", "talk") else v) for a, v in k.items()})
def H(l, r=None): return [l, r or l]
def sh(a, b, c, actors, ov=(), shake=(), **k): return dict(t0=T(a), t1=T(b), cam=c, actors=actors, ov=[dict(o, t=T(o["t"]), **({"e": T(o["e"])} if "e" in o else {})) for o in ov], shake=[T(s) for s in shake], **k)
W, P, F = "cuzdan", "telefon", "sinek"; END = DUR * K; card = dict(k="card", t=12.9, **{x: y for x, y in TICK.items() if x != "t"}); card.update(t=12.9); cardt = TICK["t"]
shots = [
 sh(0, 2.5, cam(1.2, 11, h=.8, d2=8.2, ly2=1.12), [A(W, dict(mood="scream", hand=H("cheeks"), look=[0, 0]), dict(t=1.5, look=[.9, .1]), acts=[dict(t=.16, k="jump", h=.8), dict(t=1.3, k="bump")], trem=[[.7, 2.5]])], shake=[.05, .6]),
 sh(2.5, 5.4, cam(1.6, 12.8, h=1.0, x=-.05, d2=12.0), [A(P, dict(mood="sly", hand=["hips", "shush"], x=.95, z=.2, ry=.25, look=[.5, -.3]), dict(t=4.1, look=[-.9, 0], mood="shock", hand=H("idle")), acts=[dict(t=4.1, k="bump")]),
    A(W, dict(mood="sus", hand=["hips", "hips"], x=-.86, z=-.1, ry=.35, look=[.9, .1], lean=-.05), dict(t=3.9, lean=-.14))]),
 sh(5.4, 9.55, cam(2.25, 13.6, h=.9, x=-.05, d2=12.8), [A(P, dict(mood="happy", hand=["hips", "up"], x=.85, z=.2, ry=-.2, look=[-.2, .9]), dict(t=8.4, hand=H("up")), acts=[dict(t=8.6, k="jump", h=.4)]),
    A(W, dict(mood="sus", hand=H("idle"), x=-.86, z=0, ry=.2, look=[.4, .9]), dict(t=7.4, mood="shock"), dict(t=8.6, hand=H("cheeks")))], holo=dict(pos=[.1, 3.75, -.7], ry=0, at=T(7.9))),
 sh(9.55, 10.62, cam(1.12, 9.0, h=.7, d2=8.0), [A(W, dict(mood="scream", hand=H("up"), look=[.1, .6]), acts=[dict(t=9.75, k="jump", h=.55)], trem=[[10.2, 10.6]])], shake=[9.6]),
 sh(10.62, 12.85, cam(1.3, 10.8, x=-.1, h=.8, d2=9.6), [A(W, dict(mood="scared", hand=H("hold"), x=-.45, z=.5, ry=.15, look=[.5, .2]), dict(t=11.95, mood="sus", hand=["hips", "think"], look=[.9, .2], lean=-.1), trem=[[10.7, 11.9]], talk=[[12.0, 12.7]]),
    A(P, dict(mood="sly", hand=H("hips"), x=1.05, z=-.9, ry=-.35, look=[-.8, 0]))]),
 sh(12.85, 15.9, cam(2.3, 13.2, h=.9, x=-.05, d2=12.6), [A(P, dict(mood="happy", hand=H("up"), x=.85, z=.1, ry=-.12), dict(t=14.3, hand=["hips", "wave"]), acts=[dict(t=13.0, k="jump", h=.5), dict(t=13.9, k="jump", h=.3)]), A(W, dict(mood="shock", hand=H("cheeks"), x=-.86, z=.1, ry=.15, look=[.1, .9]), dict(t=14.6, mood="happy", hand=["up", "idle"]), acts=[dict(t=13.15, k="bump"), dict(t=14.6, k="bump")])], [card], shake=[12.9], flash=True),
 sh(15.9, 17.95, cam(2.3, 12.8, h=.8, x=0, d2=12.2), [A(P, dict(mood="idle", hand=["hips", "think"], x=.9, z=.3, ry=-.1), dict(t=17.0, look=[-.9, 0])), A(W, dict(mood="flat", hand=H("hips"), x=-.9, z=.1, ry=.15, look=[.1, .8]), dict(t=17.0, look=[.9, .1]))], [card, dict(k="note", t=15.95, **{"_t": "Bu seans fiyatı, satış fiyatı değil"})]),
 sh(17.95, 21.7, cam(1.8, 12.4, h=.8, x=-.1, d2=11.6), [A(P, dict(mood="sly", hand=["hips", "shush"], x=.72, z=.35, ry=-.45, look=[-.9, -.1], lean=.02), dict(t=18.2, lean=.13), dict(t=20.2, mood="happy", hand=["hips", "one" if False else "up"], look=[0, .3], lean=0), talk=[[18.2, 21.4]]),
    A(W, dict(mood="sus", hand=H("idle"), x=-.86, z=0, ry=.35, look=[.9, .2], lean=-.06), dict(t=19.9, mood="shock", look=[0, .9]), dict(t=20.8, mood="happy", look=[.8, .3]), acts=[dict(t=19.9, k="bump")])], [dict(k="cta", t=19.6)]),
 sh(21.7, 22.85, cam(1.6, 11.4, h=.9, x=.08, d2=11.0), [A(W, dict(mood="read", hand=["idle", "think"], x=-.72, z=0, ry=.5, look=[.7, -.1])), A(P, dict(mood="happy", hand=["point", "hips"], x=.95, z=.3, ry=-.5, look=[-.6, 0]))], [dict(k="clock", t=21.75, _t="03:00")]),
 sh(22.85, 24.05, cam(1.6, 11.0, h=.9, x=.08, d2=10.6), [A(W, dict(mood="read", hand=["idle", "think"], x=-.72, z=0, ry=.5, look=[.7, -.1]), acts=[dict(t=23.2, k="bump")]), A(P, dict(mood="flat", hand=H("idle"), x=.95, z=.3, ry=-.5, look=[-.2, -.6], lean=-.16))], [dict(k="clock", t=22.9, _t="07:00")], day=True, flash=True),
 sh(24.05, 25.62, cam(1.5, 9.6, h=1.1, d2=8.8), [A(W, dict(mood="idle", hand=H("idle"), look=[0, .2], open=0), dict(t=24.95, open=1.0, mood="shock", look=[0, .95], hand=H("cheeks")), acts=[dict(t=24.9, k="bump")])], day=True),
 sh(25.62, 27.1, cam(1.95, 10.2, h=.9, d2=9.7), [A(W, dict(mood="shock", hand=H("cheeks"), look=[0, .95], open=1.0), dict(t=26.5, mood="sad", hand=H("idle"), look=[.3, .9]), acts=[dict(t=25.75, k="bump")]),
    A(F, dict(mood="happy", x=0, y=1.75, z=-.1, s=.4), dict(t=25.7, y=3.35, z=.3, s=1.0), dict(t=26.4, x=.35), sc=1.25)], day=True, shake=[25.72]),
 sh(27.1, END, cam(2.1, 13.0, h=.9, x=-.03, d2=12.3), [A(W, dict(mood="sad", hand=H("shrug"), x=-.85, z=.1, ry=.1, look=[.3, .8], open=1.0), dict(t=28.5, mood="flat", look=[0, 0], hand=H("hips"), open=0)), A(P, dict(mood="happy", hand=["hold", "point"], x=.98, z=0, ry=-.3, look=[-.8, 0]), acts=[dict(t=27.3, k="jump", h=.22), dict(t=27.95, k="jump", h=.2), dict(t=28.6, k="jump", h=.15)]),
    A(F, dict(mood="happy", x=.15, y=3.15, z=.5, s=1.0, look=[0, -.2]), dict(t=28.4, x=.05, y=3.05), sc=1.1)], [dict(k="ask", t=27.3)], day=True),
]
for s in shots:
    for o in s["ov"]:
        if "_t" in o: o["txt"] = o.pop("_t")
        if o["k"] == "card": o["txt"] = cardt
TL = dict(dur=DUR, shots=shots, caps=caps, env=env, price=[1.05, 5.25], holoBaslik="SON 1 HAFTA")
def muzik():
    n = int(DUR * SR); M = np.zeros((n, 2)); X = np.zeros((n, 2)); rng = np.random.default_rng(3)
    def put(B, s, t, v, pan=0.):
        i = int(t * SR)
        if i < 0 or i >= n: return
        s = s[:n - i]; B[i:i+len(s), 0] += s * v * np.sqrt(.5 - pan / 2); B[i:i+len(s), 1] += s * v * np.sqrt(.5 + pan / 2)
    tt = lambda d: np.arange(int(d * SR)) / SR
    def pizz(f, d=.55):
        t = tt(d); return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k)) * np.exp(-t*(7+4.5*k)) / k**1.15 for k in range(1, 8)) * np.minimum(1, t / .003)
    def bell(f, d=1.2): t = tt(d); return (np.sin(2*np.pi*f*t) * np.exp(-t*4) + .4*np.sin(2*np.pi*f*2.76*t) * np.exp(-t*9) + .2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))
    def noise(d, lo, hi):
        m = int(d * SR); q = np.fft.rfft(rng.standard_normal(m)); f = np.fft.rfftfreq(m, 1/SR); q[(f < lo) | (f > hi)] = 0; y = np.fft.irfft(q, m); return y / np.abs(y).max()
    def snap(): y = noise(.09, 1400, 5200); return y * np.exp(-tt(.09) * 60)
    def shk(): y = noise(.05, 6000, 14000); return y * np.exp(-tt(.05) * 70)
    def whoosh(d=.35): y = noise(d, 500, 5000); return y * np.sin(np.pi * np.linspace(0, 1, len(y)))**2.2
    def boom(): t = tt(.7); return np.sin(2*np.pi*(46*t + 34*(1-np.exp(-t*16))/16*2)) * np.exp(-t*5.5)
    def popp(f=420): t = tt(.1); return np.sin(2*np.pi*(f*t + 1700*t*t)) * np.exp(-t*38)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12); beat = 60 / 112
    prog = [(45, [57, 60, 64]), (45, [57, 60, 64]), (41, [57, 60, 65]), (40, [56, 59, 64])]; mel = [76, None, 75, 76, None, 72, None, 69, 71, None, 72, 71, None, 68, None, None]
    stop, geri = T(25.45), T(27.15); k = 0; t = 0.0
    while t < DUR - .5:
        bar, st = divmod(k, 8); b, ch = prog[bar % 4]
        if t < stop or t >= geri:
            if st % 4 == 0: put(M, pizz(hz(b if st == 0 else b + 7), .7), t, .55)
            if st % 2 == 1: [put(M, pizz(hz(c), .3), t, .15, .25) for c in ch]
            if st % 4 == 2: put(M, snap(), t, .28, -.25)
            if t > T(5.4): put(M, shk(), t, .1 if st % 2 else .05, .4)
            m = mel[k % 16]
            if m and (t > T(2.4)): put(M, pizz(hz(m), .5), t, .2, -.3)
        t += beat / 2; k += 1
    for s in shots[1:]: put(X, whoosh(), s["t0"] - .17, .22, rng.uniform(-.4, .4))
    # çığlık: kısa çizgi film kayması
    q = tt(.5); put(X, np.sin(2*np.pi*np.cumsum(760 + 420*np.sin(np.pi*q/.5) + 35*np.sin(2*np.pi*17*q))/SR) * np.sin(np.pi*q/.5)**.5, 0.0, .13)
    for a in (.05, T(9.6), T(12.88)): put(X, boom(), a, .75)
    for c, d in zip((69, 72, 76, 81), range(4)): put(X, bell(hz(c)), T(12.9) + d * .06, .2, d * .2 - .3)
    q = tt(1.2); put(X, np.sin(2*np.pi*np.cumsum(300 + 620*(q/1.2)**1.6)/SR) * (q/1.2)**1.2, T(7.9), .07); put(X, bell(hz(84)), T(7.9) + 1.3, .2)
    for a in (4.1, 15.95, 19.6, 21.75, 22.9, 27.3): put(X, popp(), T(a), .3)
    for i in range(5): put(X, snap(), T(21.8) + i * .2, .12, .3)
    put(X, popp(220), T(24.92), .5); q = tt(1.5); bz = np.sign(np.sin(2*np.pi*np.cumsum(185 + 26*np.sin(2*np.pi*3.1*q) + 12*np.sin(2*np.pi*7*q))/SR)); bz = np.convolve(bz, np.ones(24)/24, "same")
    put(X, bz * np.minimum(1, q/.08) * np.clip((1.5-q)/.5, 0, 1), T(25.66), .1, .2)
    for i, c in enumerate((64, 63, 62, 57)): put(X, pizz(hz(c), .7), T(26.3) + i * .17, .3)
    for a in (27.3, 27.95, 28.6): put(X, popp(300), T(a) + .5, .12, .3)
    v = np.pad(V, (0, n - len(V)))[:n]; e = np.convolve(np.abs(v), np.ones(7200)/7200, "same"); duck = 1 - .5 * np.clip(e / .05, 0, 1)
    ir = noise(.5, 200, 7000) * np.exp(-tt(.5) * 9); wet = np.fft.irfft(np.fft.rfft(M.mean(1), 2*n) * np.fft.rfft(ir, 2*n))[:n]; wet /= np.abs(wet).max() + 1e-9
    Y = (M * .34 + wet[:, None] * .05) * duck[:, None] + X * .5 + v[:, None] * 1.0; Y = np.tanh(Y / np.abs(Y).max() * 1.15); fade = np.clip((DUR - np.arange(n)/SR) / .4, 0, 1); Y *= fade[:, None]
    os.makedirs(ROOT / "chk", exist_ok=True); raw = ROOT / "chk" / "wnw.raw"; (Y * .9).astype(np.float32).tofile(raw)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), str(ROOT / "chk" / "wnw_mix.wav")], check=True)
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "still": stills(TL, [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [min(s["t1"] - .05, s["t0"] + (s["t1"] - s["t0"]) * .7) for s in shots], ROOT / "chk" / "wnw.jpg", cols=5)
    if m == "ses": muzik()
    if m == "parca":   # yalnız değişen sahneler (fiyat ve kart) yeniden çizilir; baş ve son eski videodan alınır
        import math
        muzik(); n0 = math.ceil(T(5.4) * 30); n1 = math.ceil(T(17.95) * 30 - 1e-6); old = ROOT / "video" / "Cuzdan_ve_Telefon.mp4"; mid = ROOT / "chk" / "wnw_orta.mp4"
        render(TL, None, mid, n0 / 30, n1 / 30)
        f = f"[0:v]trim=end_frame={n0},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[2:v]trim=start_frame=509,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(old), "-i", str(mid), "-i", str(old), "-i", str(ROOT / "chk" / "wnw_mix.wav"), "-filter_complex", f, "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(ROOT / "video" / "Cuzdan_WNW.mp4")], check=True)
