"""Warm house bed + sound design for the Crumbs to Code intro. 120 BPM, F major, 22 s.
Every hit sits on the beat grid counted from frame 0 (beat = 0.5 s)."""
import numpy as np, wave, sys

SR = 48000
DUR = 22.0
N = int(SR * DUR)
BEAT = 0.5
rng = np.random.default_rng(3)
out = np.zeros((N, 2))


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N:
        return
    sig = sig[: N - i]
    l = gain * np.cos((pan + 1) * np.pi / 4)
    r = gain * np.sin((pan + 1) * np.pi / 4)
    out[i : i + len(sig), 0] += sig * l
    out[i : i + len(sig), 1] += sig * r


def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = int(a * SR)
    if na > 0:
        e[:na] *= np.linspace(0, 1, na)
    return e


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def lp_fast(x, fc):
    # FFT brickwall-ish soft lowpass
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(X, len(x))


def hp_fast(x, fc):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 - 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(X, len(x))


def kick():
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t / 0.04)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.16) * 0.95


def clap():
    n = int(0.25 * SR)
    x = rng.standard_normal(n)
    x = hp_fast(lp_fast(x, 4500), 900)
    e = np.zeros(n)
    for k, o in enumerate([0, 0.012, 0.024]):
        i = int(o * SR)
        e[i:] += np.exp(-np.arange(n - i) / SR / (0.01 if k < 2 else 0.09))
    return x * e * 0.35


def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    x = hp_fast(rng.standard_normal(n), 7000)
    return x * env(n, 0.001, 0.06 if open_ else 0.015) * 0.22


def saw(f, n, det=0.0):
    t = np.arange(n) / SR
    s = 0
    for d in (-det, 0, det):
        s = s + 2 * ((t * f * (1 + d)) % 1) - 1
    return s / 3


def pad(notes, dur, bright=1400):
    n = int(dur * SR)
    s = sum(saw(midi(m), n, 0.004) for m in notes) / len(notes)
    s = lp_fast(s, bright)
    a = np.minimum(1, np.arange(n) / (0.25 * SR))
    r = np.minimum(1, (n - np.arange(n)) / (0.3 * SR))
    return s * a * r * 0.55


def stab(notes, dur=0.22):
    n = int(dur * SR)
    s = sum(saw(midi(m), n, 0.006) for m in notes) / len(notes)
    s = lp_fast(s, 2400)
    return s * env(n, 0.003, 0.09) * 0.6


def bass(m, dur=0.22):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) + 0.12 * saw(f, n)
    e = np.minimum(1, t / 0.004) * np.exp(-t / 0.18)
    return lp_fast(s * e, 900) * 0.55


def chime(m, dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = midi(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / 0.15) + 0.12 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / 0.08)
    return s * env(n, 0.002, 0.45) * 0.22


def tick(m=96, dur=0.06, g=0.12):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * midi(m) * t) * np.exp(-t / 0.012)
    return s * g


def pop(m):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    f = midi(m) * (1 + 0.6 * np.exp(-t / 0.01))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)
    return s * 0.25


def boom(dur=1.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 36 + 70 * np.exp(-t / 0.08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.5)
    nz = lp_fast(rng.standard_normal(n), 500) * np.exp(-t / 0.15) * 0.25
    return (s + nz) * 0.8


def riser(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # rising band via progressive high-pass mix
    lo = lp_fast(x, 1500)
    hi = hp_fast(x, 3000)
    k = (t / dur) ** 2
    s = (lo * (1 - k) + hi * k) * k * 0.18
    tone = np.sin(2 * np.pi * np.cumsum(midi(60) * 2 ** (2 * t / dur)) / SR) * k * 0.05
    return s + tone


def swoosh(dur=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = lp_fast(rng.standard_normal(n), 2500)
    e = np.sin(np.pi * t / dur) ** 2
    return x * e * 0.12


# chords per 2 s bar (F major): Fmaj7, Dm9, Bbmaj7, C6/9-ish
CH = [[53, 57, 60, 64], [50, 57, 60, 64], [46, 53, 57, 62], [48, 55, 60, 64]]
ROOT = [41, 38, 34, 36]


def bar(i):
    return CH[i % 4], ROOT[i % 4]


# ---- arrangement ----
for b in range(11):
    t0 = b * 2.0
    notes, root = bar(b)
    full = (4.0 <= t0 < 16.0) or (19.5 <= t0 + 0.5 and t0 >= 18.0)
    # pad throughout (bright on full sections)
    add(pad(notes, 2.05, 1800 if full else 1100), t0, 0.32 if full else 0.85)

def sec(t):
    if t < 3.0:
        return "intro"
    if t < 4.0:
        return "build"
    if t < 16.0:
        return "full"
    if t < 18.5:
        return "break"
    if t < 19.5:
        return "build"
    if t < 21.5:
        return "full"
    return "end"

for k in range(int(DUR / (BEAT / 2))):
    t = k * BEAT / 2  # 8th notes
    s = sec(t)
    b = int(t // 2)
    notes, root = bar(b)
    on_beat = k % 2 == 0
    beat_n = (k // 2) % 4
    if s == "full":
        if on_beat:
            add(kick(), t, 0.9)
            if beat_n in (1, 3):
                add(clap(), t, 0.55, 0.05)
        else:
            add(hat(open_=True), t, 0.5, 0.25)
            add(bass(root + 12 if beat_n % 2 else root), t, 0.85)
            if beat_n in (1, 3):
                add(stab([n + 12 for n in notes[1:]]), t, 0.32, -0.2)
        add(hat(), t, 0.35, -0.3)
    elif s == "intro" and t >= 1.0:
        if not on_beat:
            add(hat(), t, 0.25, 0.2)
    elif s == "break":
        if not on_beat:
            add(hat(open_=True), t, 0.3, 0.25)
            if beat_n in (1, 3):
                add(bass(root, 0.3), t, 0.5)
    elif s == "build":
        # snare/clap roll accelerating into the drop
        add(clap(), t, 0.15 + 0.25 * ((t % 1.0)), 0.0)

# risers into each drop
add(riser(1.0), 3.0, 1.8)
add(riser(1.0), 18.5, 1.8)
# impacts on drops
add(boom(), 4.0, 0.9)
add(boom(), 19.5, 0.9)
# final chord hit at 21.5 (beat 43), ring out to 22.0
add(stab([53, 57, 60, 64, 69], 0.5) * 1.2, 21.5, 0.5)
add(kick(), 21.5, 0.9)
add(chime(77, 0.5), 21.5, 0.6)

# ---- sound design, in key ----
for t in (0.0, 0.5):
    add(tick(84, 0.05, 0.08), t, 1.0, -0.1)  # cursor blinks
add(pop(72), 1.0, 0.9)  # crumb lands on the cursor
for i, t in enumerate(np.arange(1.25, 1.9, 0.125)):  # typing, 16ths
    add(tick(91 + (i % 3) * 2, 0.04, 0.06), t, 1.0, 0.1 * ((-1) ** i))
for i, t in enumerate((4.75, 5.0, 5.25)):  # sparkles
    add(chime([84, 89, 93][i]), t, 0.8, [-0.3, 0.1, 0.35][i])
for i, t in enumerate(np.arange(5.25, 5.8, 0.125)):
    add(tick(93 + (i % 2) * 3, 0.04, 0.05), t, 1.0)
add(swoosh(0.6), 6.85, 1.0)  # logo tucks + pixel dissolve
add(tick(79, 0.08, 0.1), 7.5, 1.0)
add(pop(79), 9.5, 0.8)  # tap on the portfolio
add(boom(0.6), 10.0, 0.35)  # brace wipe
for i, t in enumerate(np.arange(10.5, 12.25, 0.125)):  # code typing
    if i % 3 != 2:
        add(tick(88 + (i % 4), 0.03, 0.035), t, 1.0, 0.15 * ((-1) ** i))
for i, t in enumerate((13.5, 14.0, 14.5)):  # ARTHA cards lift
    add(pop([77, 81, 84][i]), t, 0.8, [-0.3, 0.3, 0.0][i])
add(swoosh(0.6), 15.6, 1.4)  # tail sweep
for i, t in enumerate((20.0, 20.25, 20.5)):
    add(chime([84, 89, 93][i]), t, 0.75, [-0.3, 0.1, 0.35][i])
for i, t in enumerate(np.arange(20.25, 20.75, 0.125)):
    add(tick(93 + (i % 2) * 3, 0.04, 0.045), t, 1.0)

# ---- master: fade in, simple room, soft limit, fade out ----
t = np.arange(N) / SR
fade = np.minimum(1, t / 0.5) * np.minimum(1, (DUR - t) / 0.45)
mix = out * fade[:, None]
# small stereo room: two short delays
for ch, d in ((0, 0.023), (1, 0.031)):
    i = int(d * SR)
    wet = np.zeros(N)
    wet[i:] = lp_fast(mix[:-i, 1 - ch], 3000)
    mix[:, ch] += 0.18 * wet
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
pcm = (mix * 32767).astype(np.int16)
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("ok", N / SR)
