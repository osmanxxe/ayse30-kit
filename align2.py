"""Better alignment: DP over silences for sentence boundaries + syllable-weighted words on a speech-only timeline."""
import re
from align import silences, duration

VOW = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")

def syl(w):
    n = sum(1 for c in w if c in VOW)
    return max(1, n)

def speech_intervals(sil, dur):
    iv = []; cur = 0.0
    for a, b in sil:
        if a > cur + 0.02: iv.append((cur, a))
        cur = max(cur, b)
    if cur < dur - 0.02: iv.append((cur, dur))
    return iv

def align2(sentences, audio, db=-35, d=0.09):
    dur = duration(audio)
    sil = silences(audio, db, d)
    iv = speech_intervals(sil, dur)
    # candidate boundaries = gaps between speech intervals (index k: between iv[k] and iv[k+1])
    gaps = [(iv[k][1], iv[k + 1][0]) for k in range(len(iv) - 1)]
    speech_before = [0.0]
    for a, b in iv: speech_before.append(speech_before[-1] + (b - a))
    total_speech = speech_before[-1]
    sy = [sum(syl(w) for w in s.split()) for s in sentences]
    rate = total_speech / sum(sy)
    n, G = len(sentences), len(gaps)
    INF = 1e18
    # dp[i][g]: best cost placing first i boundaries, last at gap g ; boundary after sentence i-1
    # sentence j spans speech from boundary j-1 to boundary j; speech amount = speech_before[g_j+1]-speech_before[g_{j-1}+1]
    import math
    def cost(j, g0, g1):  # sentence j spans intervals g0+1 .. g1  (g = -1 means start, g = G means end)
        sp = speech_before[g1 + 1] - speech_before[g0 + 1]
        exp = rate * sy[j]
        c = ((sp - exp) / max(0.4, exp)) ** 2
        return c
    gap_len = [b - a for a, b in gaps]
    dp = [[INF] * (G + 1) for _ in range(n)]
    bk = [[-1] * (G + 1) for _ in range(n)]
    # unused long gaps penalty: we reward using long gaps as boundaries
    for g in range(G):
        dp[0][g] = cost(0, -1, g) - 0.6 * min(1.0, gap_len[g] / 0.3)
    for j in range(1, n - 1):
        for g in range(G):
            best, arg = INF, -1
            for p in range(g):
                v = dp[j - 1][p]
                if v >= INF: continue
                v2 = v + cost(j, p, g)
                if v2 < best: best, arg = v2, p
            if arg >= 0:
                dp[j][g] = best - 0.6 * min(1.0, gap_len[g] / 0.3); bk[j][g] = arg
    # last sentence ends at end (g = G-1 means last interval index len(iv)-1)
    best, arg = INF, -1
    for p in range(G):
        v = dp[n - 2][p]
        if v >= INF: continue
        v2 = v + cost(n - 1, p, len(iv) - 1)
        if v2 < best: best, arg = v2, p
    bounds_g = [arg]
    for j in range(n - 2, 0, -1):
        bounds_g.append(bk[j][bounds_g[-1]])
    bounds_g = bounds_g[::-1]  # gap index after sentence j
    # sentence time spans (on real timeline)
    starts = [iv[0][0]] + [gaps[g][1] for g in bounds_g]
    ends = [gaps[g][0] for g in bounds_g] + [iv[-1][1]]
    # words on speech-only timeline within each sentence
    words = []  # (sentence_idx, word, t_start, t_end)
    giv = [-1] + bounds_g + [len(iv) - 1]
    for j, s in enumerate(sentences):
        my_iv = iv[giv[j] + 1: giv[j + 1] + 1]
        sp_total = sum(b - a for a, b in my_iv)
        ws = s.split(); wsy = [syl(w) for w in ws]; tot = sum(wsy)
        def at(x):  # speech-offset -> real time
            acc = 0.0
            for a, b in my_iv:
                if x <= acc + (b - a): return a + (x - acc)
                acc += b - a
            return my_iv[-1][1]
        acc = 0.0
        for w, k in zip(ws, wsy):
            t0 = at(acc + 1e-6); acc += sp_total * k / tot; t1 = at(acc - 1e-6)
            words.append((j, w, t0, t1))
    # sentence windows for scenes: start at previous gap midpoint
    TIMES = []
    for j in range(n):
        a = 0.0 if j == 0 else (ends[j - 1] + starts[j]) / 2
        b = dur if j == n - 1 else (ends[j] + starts[j + 1]) / 2
        TIMES.append((a, b))
    return TIMES, words, dur
