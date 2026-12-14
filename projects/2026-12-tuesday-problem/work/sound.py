"""v5 sound kit for Video 1B: a deep ambient bed and playful cartoon sound effects, all synthesised here
(no licence needed, nothing to credit). Style rules: docs/VIDEO-STYLE-GUIDE.md, section "Sound".

Everything is numpy + scipy and returns float arrays at SR; stereo arrays have shape (n, 2)."""
import numpy as np
from scipy import signal

SR = 48000
RNG = np.random.default_rng(7)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _norm(x, peak=1.0):
    m = np.abs(x).max()
    return x * (peak / m) if m else x


def _env(n, a, r, sus=None):
    """Attack/release envelope in seconds over n samples."""
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    rel = np.clip((n / SR - t) / max(r, 1e-4), 0, 1)
    return e * rel


def pink(n):
    w = RNG.standard_normal(n)
    b, a = [0.049922035, -0.095993537, 0.050612699, -0.004408786], [1, -2.494956002, 2.017265875, -0.522189400]
    return _norm(signal.lfilter(b, a, w))


def sweep_lp(x, f0, f1, q=0.7, block=2048):
    """Low-pass whose cutoff moves (log) from f0 to f1 over the clip, block-wise with carried state."""
    y = np.zeros_like(x); zi = None
    nb = int(np.ceil(len(x) / block))
    for k in range(nb):
        fc = f0 * (f1 / f0) ** (k / max(nb - 1, 1))
        sos = signal.butter(2, min(fc, SR / 2 - 100), "low", fs=SR, output="sos")
        if zi is None: zi = signal.sosfilt_zi(sos) * 0
        seg = x[k * block:(k + 1) * block]
        y[k * block:k * block + len(seg)], zi = signal.sosfilt(sos, seg, zi=zi)
    return y


# ------------------------------------------------------------------ deep ambient bed
def saw(f, t, ph=0.0):
    return 2 * ((f * t + ph) % 1) - 1


def ambient_bed(total, guide_at, lift_at, out_at):
    """Deep drone: saturated sub + dark filtered saw chord + breathing air. Minor colour until the guide
    enters (guide_at), major after; the filter opens at the guide and again at lift_at. Returns (n, 2)."""
    t = _t(total); n = len(t)
    # (start, end, chord): A minor / F major alternating under the problem, A major for the guide, D major lift
    sched = []
    s = 0.0
    while s < guide_at:
        e = min(s + 6, guide_at)
        sched.append((s, e, [55.0, 110.0, 130.81, 164.81] if len(sched) % 2 == 0 else [43.65, 87.31, 130.81, 174.61]))
        s = e
    sched += [(guide_at, lift_at, [55.0, 110.0, 138.59, 164.81]), (lift_at, total, [73.42, 110.0, 146.83, 185.0])]
    XF = 1.5
    layer = np.zeros((n, 2)); sub = np.zeros(n)
    for s, e, ch in sched:
        w = np.clip((t - (s - XF / 2)) / XF, 0, 1) * np.clip(((e + XF / 2) - t) / XF, 0, 1)
        m = w > 0; tt = t[m]
        for j, f in enumerate(ch):
            g = 0.5 if j == 0 else 0.33
            for side, det in ((0, -0.18), (1, 0.21)):
                layer[m, side] += w[m] * g * (0.6 * saw(f * (1 + det / 100), tt, j * 0.37 + side * 0.5)
                                               + 0.4 * np.sin(2 * np.pi * f * tt))
        f0 = ch[0] if ch[0] > 50 else ch[0] * 2
        sub[m] += w[m] * np.tanh(1.6 * np.sin(2 * np.pi * f0 * tt + 0.3 * np.sin(2 * np.pi * 0.07 * tt))) / np.tanh(1.6)
    dark = np.stack([sweep_lp(layer[:, c], 240, 240) for c in (0, 1)], 1)
    opened = np.stack([sweep_lp(layer[:, c], 900, 900) for c in (0, 1)], 1)
    bright = np.interp(t, [0, guide_at, guide_at + 3, lift_at, lift_at + 2, total], [0, 0, 0.35, 0.35, 0.6, 0.45])[:, None]
    chord = _norm(dark) * (1 - bright) + _norm(opened) * bright
    air = signal.sosfilt(signal.butter(2, [180, 900], "band", fs=SR, output="sos"), pink(n))
    air = _norm(air) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 11.0) ** 2)            # slow breathing
    swell = (0.75 + 0.25 * np.sin(2 * np.pi * t / 8.0 - 1.2))[:, None]
    out = 0.6 * chord * swell + 0.5 * sub[:, None] + 0.1 * np.stack([air, np.roll(air, 2400)], 1)
    lvl = np.interp(t, [0, 2.5, out_at, total - 2.5, total], [0, 0.9, 1, 0.8, 0])
    return _norm(out * lvl[:, None], 0.9)


def plucks(total, start, end, bpm=92, seed=3):
    """Soft kalimba plucks, sparse pentatonic: the playful layer from the guide's entrance. Returns (n, 2)."""
    t = _t(total); out = np.zeros((len(t), 2)); rng = np.random.default_rng(seed)
    scale = [440.0, 493.88, 554.37, 659.25, 739.99, 880.0]       # A major pentatonic
    step = 60 / bpm / 2
    pattern = [0, None, 2, None, 4, 3, None, 1, 0, None, 5, None, 4, None, 2, None]
    k = 0; tt0 = start
    while tt0 < end:
        idx = pattern[k % len(pattern)]
        if idx is not None and rng.random() > 0.15:
            f = scale[idx]; d = 0.9; tt = _t(d)
            x = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 4.07 * tt) * np.exp(-tt * 18))
            x *= np.exp(-tt * 5.5) * np.minimum(1, tt / 0.004)
            i = int(tt0 * SR); m = min(len(x), len(t) - i)
            pan = 0.5 + 0.35 * np.sin(k * 1.7)
            out[i:i + m, 0] += (1 - pan) * x[:m] * 0.5
            out[i:i + m, 1] += pan * x[:m] * 0.5
        k += 1; tt0 += step
    fade = np.interp(t, [start, start + 2, end - 2, end], [0, 1, 1, 0], left=0, right=0)
    return out * fade[:, None]


# ------------------------------------------------------------------ playful sound effects (mono)
def boing(d=0.55, f=180):
    tt = _t(d)
    fm = f * (1 + 0.5 * np.exp(-tt * 9) * np.sin(2 * np.pi * 14 * tt))        # spring wobble
    x = np.sin(2 * np.pi * np.cumsum(fm) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(fm) / SR)
    return _norm(x * np.exp(-tt * 5) * np.minimum(1, tt / 0.003))


def slide_whistle(d=0.55, f0=500, f1=1500):
    tt = _t(d)
    f = f0 * (f1 / f0) ** (tt / d) * (1 + 0.012 * np.sin(2 * np.pi * 6 * tt))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.08 * pink(len(tt))
    return _norm(x * _env(len(tt), 0.04, 0.12))


def pop(f=900, d=0.09):
    tt = _t(d)
    f_ = f * np.exp(-tt * 30) + f * 0.4
    x = np.sin(2 * np.pi * np.cumsum(f_) / SR)
    return _norm(x * np.exp(-tt * 45) * np.minimum(1, tt / 0.001))


def bloop(f0=300, f1=900, d=0.18):
    tt = _t(d)
    f = f0 + (f1 - f0) * (tt / d) ** 0.6
    return _norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 0.7)


def tick(f=3200, d=0.035):
    tt = _t(d)
    return _norm(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 160) + 0.3 * RNG.standard_normal(len(tt)) * np.exp(-tt * 300))


def clock(n_ticks, gap=0.5):
    out = np.zeros(int((n_ticks * gap + 0.1) * SR))
    for k in range(n_ticks):
        x = tick(2600 if k % 2 else 3400); i = int(k * gap * SR); out[i:i + len(x)] += x * (0.8 if k % 2 else 1)
    return _norm(out)


def sad_trombone():
    """Four falling 'wah' notes, the last one wobbling: the 'until it doesn't' gag."""
    notes = [(293.66, 0.36), (277.18, 0.36), (261.63, 0.36), (246.94, 1.1)]
    out = []
    for i, (f, d) in enumerate(notes):
        tt = _t(d)
        vib = 1 + (0.02 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / 0.3) if i == 3 else 0)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        x = sum(np.sin(k * ph) / k ** 0.9 for k in range(1, 9))                    # brassy
        wah = sweep_lp(x, 350, 1800 if i < 3 else 900)                             # 'wah' opening
        out.append(wah * _env(len(tt), 0.03, 0.08 if i < 3 else 0.5))
    return _norm(np.concatenate(out))


def ka_ching():
    """Cash-register: a short mechanical rattle, then two bright bell strikes."""
    n = int(1.1 * SR); out = np.zeros(n)
    rat = RNG.standard_normal(int(0.12 * SR)) * np.exp(-np.arange(int(0.12 * SR)) / SR * 25)
    rat = signal.sosfilt(signal.butter(2, [1500, 6000], "band", fs=SR, output="sos"), rat)
    out[:len(rat)] += _norm(rat) * 0.6
    for st, f in ((0.10, 2093.0), (0.19, 2637.0)):
        tt = _t(0.9); x = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * dcy)
                               for a, r, dcy in ((1, 1, 4), (0.6, 2.76, 6), (0.4, 5.4, 9), (0.25, 8.9, 14)))
        i = int(st * SR); m = min(len(x), n - i); out[i:i + m] += x[:m] * 0.8
    return _norm(out)


def sparkle(d=0.9, seed=11):
    rng = np.random.default_rng(seed); out = np.zeros(int(d * SR))
    for k in range(9):
        f = rng.choice([1760, 2093, 2349, 2637, 3136, 3520]); st = k * d / 12
        tt = _t(0.35); x = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 14)
        i = int(st * SR); m = min(len(x), len(out) - i); out[i:i + m] += x[:m] * (1 - k / 12)
    return _norm(out)


def whoosh(d=0.7, seed=1):
    n = int(d * SR); x = np.random.default_rng(seed).standard_normal(n)
    y = sweep_lp(x, 300, 4500)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return _norm(y * env)


def chomp():
    """Cartoon bite for 'the job eats your margin': two low crunchy thumps."""
    out = np.zeros(int(0.42 * SR))
    for st in (0.0, 0.2):
        tt = _t(0.16); f = 140 * np.exp(-tt * 12) + 60
        x = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tt * 22)
        cr = signal.sosfilt(signal.butter(2, [900, 4000], "band", fs=SR, output="sos"), RNG.standard_normal(len(tt))) * np.exp(-tt * 40)
        x = x + 0.5 * _norm(cr)
        i = int(st * SR); out[i:i + len(x)] += x
    return _norm(out)
