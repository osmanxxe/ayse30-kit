from ff import FFMPEG, duration as _ffdur
import subprocess, re

def silences(audio, db=-32, d=0.12):
    r = subprocess.run([FFMPEG, "-i", audio, "-af", f"silencedetect=n={db}dB:d={d}", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en))

def duration(audio):
    return _ffdur(audio)

def align(sentences, audio):
    """returns list of (t0,t1) per sentence, snapped to silences"""
    dur = duration(audio)
    sil = silences(audio)
    sp0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    sp1 = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
    inner = [(a, b) for a, b in sil if a > sp0 + 0.05 and b < sp1 - 0.05]
    lens = [len(s) + 4 for s in sentences]  # +4 ~ pause weight
    tot = sum(lens)
    bounds = [sp0]
    acc = 0
    used = set()
    for L in lens[:-1]:
        acc += L
        est = sp0 + (sp1 - sp0) * acc / tot
        best = None
        for i, (a, b) in enumerate(inner):
            if i in used: continue
            m = (a + b) / 2
            if abs(m - est) < 1.2 and m > bounds[-1] + 0.25 and (best is None or abs(m - est) < abs((inner[best][0] + inner[best][1]) / 2 - est)):
                best = i
        if best is not None:
            used.add(best); bounds.append((inner[best][0] + inner[best][1]) / 2)
        else:
            bounds.append(max(est, bounds[-1] + 0.3))
    bounds.append(sp1)
    return [(bounds[i], bounds[i + 1]) for i in range(len(sentences))], dur, sp0
