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


# ------------------------------------------------------------------ v10: trucking / industry sound effects
# Owner (short cut): fewer cartoon "boops and pops"; use sounds from the trade instead.
def _bp(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def air_brake(d=0.75):
    """Truck air-brake release: a short valve chuff, then a bright hiss that decays."""
    n = int(d * SR); tt = np.arange(n) / SR
    hiss = _bp(RNG.standard_normal(n), 2500, 9000) * np.exp(-tt * 4.5) * np.minimum(1, tt / 0.006)
    chuff = _bp(RNG.standard_normal(n), 150, 900) * np.exp(-tt * 40)
    return _norm(_norm(hiss) + 0.6 * _norm(chuff))


def truck_horn(notes=((0.22, 0.12), (0.5, 0.0))):
    """Two-tone air horn (about 165 + 208 Hz), given as (length, gap after) per blast."""
    out = []
    for d, gap in notes:
        tt = _t(d); x = np.zeros(len(tt))
        for f in (165.0, 208.0):
            ph = 2 * np.pi * np.cumsum(f * (1 + 0.004 * np.sin(2 * np.pi * 5 * tt))) / SR
            x += sum(np.sin(k * ph) / k for k in range(1, 12))
        x = np.tanh(1.5 * sweep_lp(x, 2600, 2600))
        out += [x * _env(len(tt), 0.03, 0.07), np.zeros(int(gap * SR))]
    return _norm(np.concatenate(out))


def reverse_beeper(n=3, f=1150.0, on=0.28, off=0.22):
    """Back-up alarm: the 'beep beep beep' of a reversing truck."""
    tt = _t(on); b = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sign(np.sin(2 * np.pi * f * tt))) * _env(len(tt), 0.005, 0.01)
    b = sweep_lp(b, 4000, 4000)
    return _norm(np.concatenate([np.concatenate([b, np.zeros(int(off * SR))]) for _ in range(n)]))


def turn_signal(n=6, period=0.38):
    """Indicator relay: alternating click-on / click-off."""
    out = np.zeros(int((n * period + 0.1) * SR))
    for k in range(n):
        tt = _t(0.03); f = 1800 if k % 2 == 0 else 1250
        x = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 220) + 0.4 * _bp(RNG.standard_normal(len(tt)), 1500, 6000) * np.exp(-tt * 300)
        i = int(k * period * SR); out[i:i + len(x)] += x * (1 if k % 2 == 0 else 0.7)
    return _norm(out)


def cb_squelch(d=0.22):
    """CB radio key-up: click, burst of band-limited static, squelch tail."""
    n = int(d * SR); tt = np.arange(n) / SR
    st = _bp(RNG.standard_normal(n), 400, 3200, 4) * (0.35 + 0.65 * np.exp(-tt * 12))
    st *= np.minimum(1, tt / 0.004) * np.clip((d - tt) / 0.03, 0, 1)
    click = np.zeros(n); click[:int(0.004 * SR)] = 1
    return _norm(st + 0.5 * click)


def engine(d, f0, f1, rough=0.3, seed=2):
    """Diesel engine tone sweeping f0 -> f1 Hz (firing frequency), with combustion roughness."""
    tt = _t(d); f = f0 + (f1 - f0) * tt / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph + k) / k ** 0.8 for k in range(1, 16))
    x *= 1 + rough * _bp(np.random.default_rng(seed).standard_normal(len(tt)), 5, 40, 1) * 4
    return _norm(sweep_lp(x, 700, 700) + 0.15 * sweep_lp(np.random.default_rng(seed).standard_normal(len(tt)), 400, 400))


def truck_passby(d=1.3):
    """A truck passing close: engine pitch drops (Doppler), level swells and falls, stereo L -> R. Returns (n, 2)."""
    x = engine(d, 62, 48, 0.25); tt = _t(d)
    amp = np.exp(-((tt - d * 0.45) / (d * 0.22)) ** 2)
    x = x * amp + 0.4 * _bp(RNG.standard_normal(len(tt)), 300, 3000) * amp ** 2     # tyre/air noise
    pan = np.clip(tt / d, 0, 1)
    return _norm(np.stack([x * np.sqrt(1 - pan), x * np.sqrt(pan)], 1))


def engine_stall():
    """Engine sputters and dies (the 'until it doesn't' gag): uneven firing, pitch sinking, then a last cough."""
    d = 1.5; tt = _t(d)
    x = engine(d, 38, 14, 0.9, seed=5)
    gate = (np.sin(2 * np.pi * np.cumsum(np.linspace(9, 3, len(tt))) / SR) > -0.2).astype(float)
    gate = np.convolve(gate, np.ones(400) / 400, "same")
    x = x * gate * np.clip((d - tt) / 0.5, 0, 1) * np.minimum(1, tt / 0.02)
    cough = np.zeros(len(tt)); c = engine(0.12, 30, 22, 0.8, seed=9) * np.exp(-_t(0.12) * 25); i = int(1.25 * SR)
    cough[i:i + len(c)] = c * 0.8
    return _norm(x + cough)


def fuel_nozzle(d=0.9):
    """Pump nozzle: metal latch click, then the pump motor running."""
    n = int(d * SR); tt = np.arange(n) / SR
    click = _bp(RNG.standard_normal(n), 2500, 7000) * np.exp(-tt * 90)
    motor = (np.sin(2 * np.pi * 118 * tt) + 0.5 * np.sin(2 * np.pi * 236 * tt) + 0.2 * _bp(RNG.standard_normal(n), 600, 2400))
    motor *= np.clip((tt - 0.06) / 0.08, 0, 1) * np.clip((d - tt) / 0.25, 0, 1)
    flow = _bp(RNG.standard_normal(n), 800, 4000) * np.clip((tt - 0.1) / 0.1, 0, 1) * np.clip((d - tt) / 0.25, 0, 1)
    return _norm(_norm(click) + 0.35 * _norm(motor) + 0.25 * _norm(flow))


def keyboard(n=7, seed=4):
    """Fast typing on a laptop keyboard, ending on a heavier Enter."""
    rng = np.random.default_rng(seed); out = np.zeros(int((n * 0.09 + 0.2) * SR)); t0 = 0.0
    for k in range(n + 1):
        tt = _t(0.04); heavy = k == n
        x = _bp(rng.standard_normal(len(tt)), 1500 if heavy else 2500, 7000) * np.exp(-tt * (90 if heavy else 160))
        x += (0.6 if heavy else 0.2) * np.sin(2 * np.pi * (180 if heavy else 400) * tt) * np.exp(-tt * 60)
        i = int(t0 * SR); out[i:i + len(x)] += x * (1.2 if heavy else rng.uniform(0.6, 1))
        t0 += rng.uniform(0.06, 0.11) + (0.08 if k == n - 1 else 0)
    return _norm(out)


def low_pulse(total, start, end, bpm=100):
    """Soft sub pulse (kick-like) that drives the solution half. Returns mono."""
    out = np.zeros(int(total * SR)); step = 60 / bpm
    tt = _t(0.35); k = np.sin(2 * np.pi * np.cumsum(55 + 60 * np.exp(-tt * 30)) / SR) * np.exp(-tt * 9)
    t0 = start
    while t0 < end:
        i = int(t0 * SR); m = min(len(k), len(out) - i); out[i:i + m] += k[:m]; t0 += step
    t = np.arange(len(out)) / SR
    return out * np.interp(t, [start, start + 1.5, end - 1.5, end], [0, 1, 1, 0], left=0, right=0)
