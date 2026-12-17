"""Original background groove for the reel: ~112 BPM, warm pluck chords + soft house beat.
Usage: python make_beat.py <seconds> <out.wav>
"""
import sys, wave
import numpy as np

SR = 44100
DUR = float(sys.argv[1])
OUT = sys.argv[2]
BPM = 112
BEAT = 60 / BPM
N = int(SR * (DUR + 1))
rng = np.random.default_rng(7)

mixL = np.zeros(N); mixR = np.zeros(N)

def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    sig = sig[: N - i]
    l = gain * np.cos((pan + 1) * np.pi / 4); r = gain * np.sin((pan + 1) * np.pi / 4)
    mixL[i:i + len(sig)] += sig * l
    mixR[i:i + len(sig)] += sig * r

def env(n, a=0.005, d=0.3, curve=4.0):
    t = np.arange(n) / SR
    e = np.minimum(t / a, 1.0) * np.exp(-curve * t / d)
    return e

def onepole_lp(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y

# ---- drums ----
def kick():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7.5) * 0.95

def hat(open_=False):
    n = int((0.22 if open_ else 0.06) * SR)
    x = rng.standard_normal(n)
    x = x - onepole_lp(x, 7000)           # crude high-pass
    return x * env(n, 0.001, 0.12 if open_ else 0.03, 3) * 0.35

def clap():
    n = int(0.25 * SR)
    x = rng.standard_normal(n)
    x = onepole_lp(x - onepole_lp(x, 900), 5000)
    e = np.zeros(n)
    for k, off in enumerate([0, 0.011, 0.022]):
        i = int(off * SR); e[i:] += env(n - i, 0.001, 0.05 if k < 2 else 0.16, 3)
    return x * e * 0.55

K, H, HO, CL = kick(), hat(), hat(True), clap()

# ---- harmony: Am – F – C – G (one bar each) ----
def midi(m): return 440 * 2 ** ((m - 69) / 12)
CHORDS = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]
BASS = [45, 41, 48, 43]

def pluck(freq, dur, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for h, amp in [(1, 1), (2, 0.45 * bright), (3, 0.22 * bright), (4, 0.1 * bright)]:
        for det in (-0.12, 0.12):  # slight detune for width
            s += amp * np.sin(2 * np.pi * freq * h * (1 + det / 100) * t)
    return s * env(n, 0.004, dur * 0.9, 3.2) * 0.12

def bass(freq, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * 2 * freq * t)
    return s * env(n, 0.01, dur, 1.6) * 0.32

def pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t + 0.5) for f in freqs)
    a = np.minimum(t / 0.6, 1) * np.minimum((dur - t) / 0.6, 1)
    return s * np.clip(a, 0, 1) * 0.035

bar = 4 * BEAT
nbars = int(np.ceil(DUR / bar)) + 1
INTRO = 3.4  # matches the hook — lighter before the beat drops

for b in range(nbars):
    t0 = b * bar
    c = b % 4
    freqs = [midi(m) for m in CHORDS[c]]
    add(pad(freqs, bar), t0, 1.0, 0)
    # pluck pattern: off-beat stabs
    for step in [0.5, 1.5, 2.0, 2.75, 3.5]:
        tt = t0 + step * BEAT
        for j, f in enumerate(freqs):
            add(pluck(f, 0.45, 0.9), tt, 0.8, -0.35 + 0.23 * j)
    if t0 >= INTRO - 0.01:
        for beat in range(4):
            tb = t0 + beat * BEAT
            add(K, tb, 1.0)
            add(H, tb + BEAT / 2, 0.9, 0.3)
            add(H, tb + BEAT * 0.75, 0.45, -0.3)
            if beat in (1, 3): add(CL, tb, 0.9, 0.05)
        add(HO, t0 + 3.5 * BEAT, 0.6, 0.25)
        bf = midi(BASS[c])
        for step in [0, 0.75, 1.5, 2.5, 3.0]:
            add(bass(bf, BEAT * 0.7), t0 + step * BEAT, 1.0)
    else:
        for beat in range(8):
            add(H, t0 + beat * BEAT / 2, 0.5, 0.3)

# riser into the drop at INTRO
n = int(1.2 * SR); x = rng.standard_normal(n)
x = x - onepole_lp(x, 2500)
add(x * np.linspace(0, 1, n) ** 2 * 0.18, INTRO - 1.2, 1.0)

mix = np.stack([mixL, mixR], 1)[: int(DUR * SR)]
# fade out the last 1.5 s
f = int(1.5 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix * 1.1) / np.tanh(1.1)          # gentle saturation / limiting
mix /= np.max(np.abs(mix)) + 1e-9
pcm = (mix * 0.89 * 32767).astype(np.int16)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok", OUT)
