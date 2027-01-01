"""Ayşe Bu Dünyada — 3D Roblox tarzı motor. Kullanım: cd <ses klasörü>; python3 engine3d.py bolum.py spans|sheet|render
Bölüm dosyası: OUT='...mp4' ; say(...) / P(...) satırları ; en sonda build(). Ses klasöründe <anahtar>.mp3 + spans.json."""
import json, math, os, sys, subprocess, wave
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent)]
from sfx import SR, SFX, tone, load
from r3d.render import render

def split_spans(k, count):
    """En uzun count-1 sessizlikten böler."""
    x = load(k + '.mp3'); w = 441; r = np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0, len(x)-w, w)]); idx = np.where(r > .008)[0]
    gaps = [(idx[i+1]-idx[i], idx[i], idx[i+1]) for i in range(len(idx)-1) if idx[i+1]-idx[i] > 1]
    cuts = sorted(sorted(gaps, reverse=True)[:count-1], key=lambda g: g[1])
    st = [idx[0]] + [g[2] for g in cuts]; en = [g[1]+1 for g in cuts] + [idx[-1]+1]
    return [(round(a*w/SR, 2), round(b*w/SR, 2)) for a, b in zip(st, en)]

# ---------- bölüm dili
def a(who, x=0.0, z=0.0, pose='down', mood='idle', **kw):
    """who: ayse anne teyze amca adam kadin dede cocuk mudur trader. pose: down up point shrug cheeks hold one wave think phone run arms hips.
    mood: idle happy shock angry sad sly flat. kw: ry (dönüş), look (-1..1), sit, from_=(x,z) yürüyerek gel, dur."""
    d = dict(who=who, x=x, z=z, pose=pose, mood=mood, **kw)
    if 'from_' in d: d['from'] = list(d.pop('from_'))
    return d
def S(set_, *actors, cam='auto', props=()):
    """set_: street school kitchen salon market shop park office city desk. cam: 'auto' | 'wide' | ('cu', who) | ('low', who) | dict(p=..,l=..)."""
    return dict(set=set_, actors=list(actors), camspec=cam, props=list(props))
def prop(kind, x=0.0, z=0.0, **kw): return dict(kind=kind, x=x, z=z, **kw)   # sign(text) bush crate(color) ball box(text) gold
B = []
def say(k, i, cap, who, shot, pre=0.0, gap=.1, sfx=None, big=None): B.append(dict(k=k, i=i, cap=cap, who=who, shot=shot, pre=pre, gap=gap, sfx=sfx, big=big))
def P(dur, shot, sfx=None, big=None): B.append(dict(k=None, dur=dur, shot=shot, who=None, sfx=sfx, big=big, cap=''))

def camera(sh):
    spec = sh['camspec']; acts = sh['actors']
    if isinstance(spec, dict): return spec
    if isinstance(spec, tuple):
        kind, who = spec; t = next(x for x in acts if x['who'] == who); s = {'cocuk': .74}.get(who, 1.0); x, z = t['x'], t['z']; hy = 2.2*s + t.get('y', 0)
        if kind == 'low': return dict(p=[x+.3, hy-.9, z+5.4], l=[x, hy+.1, z], p2=[x+.1, hy-.8, z+4.5], l2=[x, hy+.15, z], fov=38)
        return dict(p=[x+.45, hy+.35, z+6.0], l=[x, hy-.05, z], p2=[x+.15, hy+.15, z+4.9], l2=[x, hy, z], fov=38)
    xs = [x['x'] for x in acts] or [0]; cx = (min(xs)+max(xs))/2; hw = (max(xs)-min(xs))/2 + (1.9 if spec == 'wide' else .95)
    d = max(7.0, min(15.0, hw/.194)); z = sum(x['z'] for x in acts)/max(1, len(acts))
    return dict(p=[cx+.7, 3.3+d*.06, z+d], l=[cx, 1.8, z], p2=[cx+.1, 3.0+d*.05, z+d*.9], l2=[cx, 1.85, z], fov=38)

V = {}
def prepare():
    SPANS = json.load(open('spans.json'))
    for k, L in SPANS.items():
        x = load(k + '.mp3'); V[k] = []
        for i, (s, e) in enumerate(L):
            lo = max(0, s-.1, (L[i-1][1]+.05) if i else 0); hi = min(e+.3, (L[i+1][0]-.05) if i+1 < len(L) else 1e9)
            y = x[int(lo*SR):int(hi*SR)]; w = 441; r = np.array([np.sqrt(np.mean(y[j:j+w]**2)) for j in range(0, len(y)-w, w)]); on = np.where(r > .008)[0]
            y = y[max(0, on[0]-3)*w:(on[-1]+6)*w].copy(); y[:300] *= np.linspace(0, 1, 300); y[-600:] *= np.linspace(1, 0, 600)
            y *= min(.12/(np.sqrt(np.mean(y**2))+1e-9), .95/np.abs(y).max()); V[k].append(y)

TL = {}
COLORS = dict(n='#a8e6ff')
def build():
    prepare(); t = 0.0; shots = []; caps = []; prev = {}
    for b in B:
        b['t0'] = t
        if b['k']: y = V[b['k']][b['i']]; b['y'] = y; b['a'] = t+b['pre']; b['b'] = b['a']+len(y)/SR; t = b['b']+b['gap']
        else: t += b['dur']
        sh = b['shot']; acts = []
        for act in sh['actors']:
            act = dict(act); who = act['who']; act['prev'] = prev.get(who, 'down'); prev[who] = act['pose']
            if b['k'] and b['who'] == who: act['talk'] = [[b['a'], b['b']]]
            acts.append(act)
        ov = []
        if b.get('big'): ov.append(dict(type='title', text=b['big'], y=430, size=190, color='#ffffff'))
        shots.append(dict(t0=b['t0'], t1=t, set=sh['set'], actors=acts, props=sh['props'], cam=camera(sh), ov=ov,
                          shake=bool(b.get('big') or b['sfx'] in ('boom', 'slap')), flash=b['sfx'] == 'boom'))
        if b['k']:
            words = b['cap'].split(); total = sum(len(w)+1 for w in words); cur = b['a']; timed = []
            for w in words:
                d = (b['b']-b['a'])*(len(w)+1)/total; timed.append([w.replace('i', 'İ').upper(), cur, cur+d]); cur += d
            groups = [[]]
            for tw in timed:
                groups[-1].append(tw)
                if len(groups[-1]) == 4 or tw[0][-1] in '.!?': groups.append([])
            groups = [g for g in groups if g]
            for i, g in enumerate(groups):
                caps.append(dict(t0=g[0][1], t1=groups[i+1][0][1] if i+1 < len(groups) else t, words=g, y=1500, color=COLORS.get(b['who'], '#ffffff')))
    TL.update(dur=t, shots=shots, captions=caps)

def mix():
    N = int(TL['dur']*SR); m = np.zeros(N+SR)
    def put(y, at, g=1):
        i = max(0, int(at*SR)); j = min(len(m), i+len(y)); m[i:j] += y[:j-i]*g
    for b in B:
        if b['k']: put(b['y'], b['a'])
        if b['sfx']: put(SFX[b['sfx']], b['t0'], .45)
    beat = .34; t = 0; k = 0; notes = [220, 262, 330, 262, 208, 247, 330, 247, 175, 220, 262, 220, 196, 247, 294, 330]
    while t < TL['dur']-.3:
        f = notes[k % 16]; put(tone(f, f, .3, .022, 10), t)
        if k % 4 == 0: put(tone(f/2, f/2, .6, .035, 5), t); put(tone(60, 45, .2, .16, 12), t)
        t += beat; k += 1
    w = wave.open('mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m[:N], -.98, .98)*32767).astype(np.int16).tobytes()); w.close()

if __name__ == '__main__':
    mode = sys.argv[2]; OUT = 'bolum.mp4'
    if mode != 'spans':
        exec(compile(open(sys.argv[1], encoding='utf-8').read(), sys.argv[1], 'exec'), globals())
        if mode == 'sheet': render(TL, None, 'sheet.jpg', stills=[s['t0']+(s['t1']-s['t0'])*.6 for s in TL['shots']]); print(round(TL['dur'], 1), 'sn', len(TL['shots']), 'plan')
        else: mix(); render(TL, 'mix.wav', OUT)
    else:   # spans: python3 engine3d.py sayilar.json spans   ({"a":3,"n":2})
        json.dump({k: split_spans(k, n) for k, n in json.load(open(sys.argv[1])).items()}, open('spans.json', 'w')); print('spans.json yazıldı')
