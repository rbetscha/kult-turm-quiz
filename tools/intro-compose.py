"""Kult-Turm Quiz-Night – Intro-Jingle. Original composition, synthesized from scratch.
D major, 124 BPM: 2 bars build-up, 8 bars main theme, 1 bar break, final hit.

Render:  python3 tools/intro-compose.py intro.wav   (needs numpy)
Encode:  ffmpeg -i intro.wav -af loudnorm=I=-14:TP=-1.5 -b:a 192k intro.mp3
"""
import numpy as np, wave, sys

SR = 44100
BPM = 124
BEAT = 60 / BPM
BARS = 11
TAIL = 4.0
N = int((BARS * 4 * BEAT + TAIL) * SR)
rng = np.random.default_rng(7)

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def t2s(beats): return int(round(beats * BEAT * SR))

def blank(): return np.zeros((N, 2))

def add(bus, sig, start, pan=0.0, gain=1.0):
    """mix mono or stereo sig into bus at sample start with equal-power pan"""
    if start >= N: return
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], 1)
    end = min(N, start + len(sig))
    bus[start:end] += sig[: end - start] * gain

def env(n, a=0.005, d=0.1, s=0.7, r=0.1, hold=None):
    """ADSR; hold = seconds of note-on (default: whole length minus release)"""
    t = np.arange(n) / SR
    hold = (n / SR - r) if hold is None else hold
    e = np.where(t < a, t / max(a, 1e-6), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-6)))
    rel = t > hold
    e[rel] = e[rel] * np.exp(-(t[rel] - hold) / max(r / 4, 1e-6))
    return e

def saw(freq, n, phase=0.0):
    """polyBLEP band-limited saw"""
    dt = freq / SR
    p = (phase + dt * np.arange(n)) % 1.0
    y = 2 * p - 1
    m = p < dt
    x = p[m] / dt; y[m] -= x + x - x * x - 1
    m = p > 1 - dt
    x = (p[m] - 1) / dt; y[m] -= x * x + x + x + 1
    return y

def square(freq, n):
    return saw(freq, n) - saw(freq, n, 0.5)

def fft_filter(x, lo=None, hi=None):
    """zero-phase brickwall-ish band filter with soft edges (works on mono or stereo)"""
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(x.shape[0], 1 / SR)
    g = np.ones_like(f)
    if hi: g *= 1 / (1 + (f / hi) ** 4)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if x.ndim == 2: g = g[:, None]
    return np.fft.irfft(X * g, n=x.shape[0], axis=0)

def supersaw(m, n, voices=5, detune=0.12):
    out = np.zeros((n, 2))
    for k in range(voices):
        c = (k - (voices - 1) / 2) / ((voices - 1) / 2)
        f = mtof(m + c * detune)
        s = saw(f, n, rng.random())
        pan = c * 0.8
        out[:, 0] += s * np.cos((pan + 1) * np.pi / 4)
        out[:, 1] += s * np.sin((pan + 1) * np.pi / 4)
    return out / voices

# ---------------- music ----------------
#   chords per bar (bars 2..9 main theme), voicings around middle C
CH = {'Bm': [59, 62, 66], 'G': [55, 59, 62], 'D': [57, 62, 66], 'A': [57, 61, 64]}
ROOT = {'Bm': 35, 'G': 31, 'D': 38, 'A': 33}
PROG = ['Bm', 'G', 'D', 'A'] * 2

MEL1 = [(0, .5, 78), (.75, .25, 78), (1, .5, 76), (1.5, .5, 78), (2, 1, 81), (3, .5, 78), (3.5, .5, 76),
        (4, .5, 74), (4.5, .5, 76), (5, 1, 79), (6, .5, 78), (6.5, .5, 76), (7, 1, 74),
        (8, .5, 78), (8.75, .25, 78), (9, .5, 76), (9.5, .5, 78), (10, 1, 81), (11, .5, 83), (11.5, .5, 81),
        (12, 1.5, 85), (13.5, .5, 83), (14, 2, 81)]
MEL2 = MEL1[:13] + [(8, .5, 78), (8.5, .5, 81), (9, .5, 86), (9.5, .5, 85), (10, 1, 83), (11, 1, 81),
                    (12, .5, 81), (12.5, .5, 83), (13, .5, 85), (13.5, .5, 88), (14, 2, 86)]
MELODY = [(8 + b, d, m) for b, d, m in MEL1] + [(24 + b, d, m) for b, d, m in MEL2]

drums, bass, chords, pad, lead, fx, rev_send = (blank() for _ in range(7))

# ---- drums ----
def kick(gain=1.0):
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 45 + 110 * np.exp(-t * 28)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = rng.standard_normal(n) * np.exp(-t * 300) * 0.3
    return np.tanh((body + click) * 1.6) * gain

def snare(gain=1.0):
    n = int(0.3 * SR); t = np.arange(n) / SR
    noise = fft_filter(rng.standard_normal(n), lo=1500, hi=9000) * np.exp(-t * 18)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return (noise * 0.9 + tone * 0.6) * gain

def hat(open_=False, gain=1.0):
    n = int((0.25 if open_ else 0.05) * SR); t = np.arange(n) / SR
    s = fft_filter(rng.standard_normal(n), lo=7000) * np.exp(-t * (14 if open_ else 90))
    return s * gain

def tom(m, gain=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = mtof(m) * (1 + 0.5 * np.exp(-t * 30))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * gain

def crash(gain=1.0, length=2.5):
    n = int(length * SR); t = np.arange(n) / SR
    s = fft_filter(rng.standard_normal((n, 2)), lo=4000) * np.exp(-t * 1.8)[:, None]
    return s * gain

def tick(gain=1.0):
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 220) * gain

# intro: clock ticks (8ths) getting louder, tom roll into the theme
for i in range(16):
    add(fx, tick(0.25 + 0.35 * i / 15), t2s(i * .5), pan=(0.4 if i % 2 else -0.4))
for i, m in enumerate([50, 50, 47, 47, 45, 45, 43, 43]):
    add(drums, tom(m, 0.55 + 0.05 * i), t2s(6 + i * .25), pan=0.5 - i * 0.12)
add(drums, kick(0.9), t2s(4)); add(drums, kick(0.9), t2s(6))

# main groove bars 2..9
for bar in range(2, 10):
    b0 = bar * 4
    for q in range(4):
        add(drums, kick(), t2s(b0 + q))
        add(drums, hat(False, 0.22), t2s(b0 + q + .25), pan=0.3)
        add(drums, hat(True, 0.28), t2s(b0 + q + .5), pan=0.3)
        add(drums, hat(False, 0.18), t2s(b0 + q + .75), pan=0.3)
    for q in (1, 3):
        s = snare(0.75); add(drums, s, t2s(b0 + q)); add(rev_send, s * 0.35, t2s(b0 + q))
    if bar in (5, 9):  # little fill at the end of each phrase
        for k in range(4): add(drums, snare(0.25 + 0.1 * k), t2s(b0 + 3 + k * .25))
for bar in (2, 6):
    c = crash(0.5); add(drums, c, t2s(bar * 4)); add(rev_send, c * 0.3, t2s(bar * 4))

# break bar 10: stabs + snare roll crescendo
add(drums, kick(), t2s(40))
for k in range(12):
    add(drums, snare(0.15 + 0.06 * k), t2s(41 + k * .25), pan=rng.uniform(-.2, .2))
# final hit bar 11
add(drums, kick(1.2), t2s(44)); add(drums, tom(38, 0.8), t2s(44))
c = crash(0.75, 4.0); add(drums, c, t2s(44)); add(rev_send, c * 0.4, t2s(44))
s = snare(0.9); add(drums, s, t2s(44)); add(rev_send, s * 0.6, t2s(44))

# riser noise over the intro and over the break
def riser(beats, gain):
    n = t2s(beats); t = np.linspace(0, 1, n)
    s = rng.standard_normal((n, 2))
    lo = fft_filter(s, lo=300, hi=1200); hi = fft_filter(s, lo=2000, hi=9000)
    return (lo * (1 - t)[:, None] + hi * t[:, None]) * (t ** 2)[:, None] * gain
add(fx, riser(8, 0.18), 0); add(fx, riser(4, 0.22), t2s(40))

# ---- bass ----
def bassnote(m, beats, gain=0.5):
    n = t2s(beats)
    s = saw(mtof(m), n) * 0.6 + np.sin(2 * np.pi * mtof(m) * np.arange(n) / SR)
    return s * env(n, a=0.003, d=0.12, s=0.6, r=0.05) * gain
# intro: long low notes
add(bass, fft_filter(bassnote(ROOT['Bm'], 4, 0.45), hi=400), 0)
add(bass, fft_filter(bassnote(ROOT['G'], 4, 0.45), hi=400), t2s(4))
for bar, ch in enumerate(PROG, start=2):
    r = ROOT[ch]
    for e in range(8):
        m = r + (12 if e % 2 else 0)
        add(bass, bassnote(m, .45, 0.5 if e % 2 == 0 else 0.38), t2s(bar * 4 + e * .5))
# break stabs and final
for b, ch in ((40, 'G'), (40.75, 'G'), (41.5, 'A'), (42.25, 'A')):
    add(bass, bassnote(ROOT[ch], .5, 0.55), t2s(b))
add(bass, bassnote(38, 6, 0.6) * env(t2s(6), a=0.003, d=1.2, s=0.0, r=0.5), t2s(44))
bass = fft_filter(bass, hi=900)

# ---- pad (soft sustained chords), filter opens during intro ----
def padchord(notes, beats, gain=0.12):
    n = t2s(beats)
    s = sum(supersaw(m, n, voices=5, detune=0.18) for m in notes)
    return s * env(n, a=0.25, d=0.5, s=0.8, r=0.4)[:, None] * gain
intro_pad = blank()
add(intro_pad, padchord(CH['Bm'], 4.1), 0); add(intro_pad, padchord(CH['G'], 4.1), t2s(4))
open_ = np.clip(np.arange(N) / t2s(8), 0, 1)[:, None]
pad += fft_filter(intro_pad, hi=500) * (1 - open_) + fft_filter(intro_pad, hi=5000) * open_
for bar, ch in enumerate(PROG, start=2):
    add(pad, padchord([m - 12 for m in CH[ch]] + CH[ch], 4.05, 0.07), t2s(bar * 4))
pad = fft_filter(pad, hi=3500)

# ---- chord stabs (syncopated) ----
def stab(notes, beats=.3, gain=0.16):
    n = t2s(beats)
    s = sum(supersaw(m + 12, n, voices=7, detune=0.15) for m in notes)
    return s * env(n, a=0.002, d=0.09, s=0.35, r=0.06)[:, None] * gain
for bar, ch in enumerate(PROG, start=2):
    for p in (0, .75, 1.5, 2.5, 3.25):
        add(chords, stab(CH[ch]), t2s(bar * 4 + p))
for b, ch in ((40, 'G'), (40.75, 'G'), (41.5, 'A'), (42.25, 'A')):
    st = stab(CH[ch], .45, 0.24); add(chords, st, t2s(b)); add(rev_send, st * 0.4, t2s(b))
final = [50, 57, 62, 66, 69, 74]
n = t2s(8)
big = sum(supersaw(m, n, voices=7, detune=0.16) for m in final) * env(n, a=0.004, d=1.6, s=0.0, r=1.0)[:, None] * 0.11
add(chords, big, t2s(44)); add(rev_send, big * 0.5, t2s(44))
chords = fft_filter(chords, lo=150, hi=6000)

# ---- lead melody: bright square/saw blend with vibrato + slapback delay ----
def leadnote(m, beats, gain=0.17):
    n = t2s(beats * 0.95)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / 0.25, 0, 1)
    f = mtof(m) * vib
    ph = np.cumsum(f) / SR
    s = 0.55 * (2 * (ph % 1) - 1) + 0.45 * np.sign(np.sin(2 * np.pi * ph))
    return s * env(n, a=0.006, d=0.15, s=0.65, r=0.08) * gain
for b, d, m in MELODY:
    ln = leadnote(m, d)
    add(lead, ln, t2s(b), pan=0.0)
    add(lead, ln * 0.28, t2s(b + .75), pan=-0.5)   # dotted-eighth echo
    add(lead, ln * 0.14, t2s(b + 1.5), pan=0.5)
    add(rev_send, ln * 0.35, t2s(b))
lead = fft_filter(lead, lo=250, hi=7000)

# ---- bells: arpeggio answering the final hit ----
def bell(m, gain=0.2):
    n = int(2.2 * SR); t = np.arange(n) / SR; f = mtof(m)
    s = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3)
         + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 6))
    return s * np.exp(-t * 2.2) * gain
for k, m in enumerate([74, 78, 81, 86, 90]):
    b = bell(m, 0.16); add(fx, b, t2s(44.5 + k * .25), pan=-0.6 + k * 0.3); add(rev_send, b * 0.5, t2s(44.5 + k * .25))
# bell doubling the last melody note of each phrase for sparkle
for b, m in ((22, 93), (38, 98)):
    bb = bell(m, 0.07); add(fx, bb, t2s(b)); add(rev_send, bb * 0.5, t2s(b))

# ---------------- mix ----------------
def reverb(x, seconds=2.4):
    n = int(seconds * SR); t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-t * 3.2)[:, None]
    ir = fft_filter(ir, lo=200, hi=6000); ir /= np.sqrt((ir ** 2).sum(0))
    L = 1 << int(np.ceil(np.log2(x.shape[0] + n)))
    y = np.fft.irfft(np.fft.rfft(x, L, axis=0) * np.fft.rfft(ir, L, axis=0), L, axis=0)[: x.shape[0]]
    return y

# sidechain-style pump on pad/chords/bass from the four-on-the-floor kick (bars 2..9)
pump = np.ones(N)
for bar in range(2, 10):
    for q in range(4):
        s0 = t2s(bar * 4 + q); n = t2s(1); t = np.arange(n) / SR
        pump[s0:s0 + n] = np.minimum(pump[s0:s0 + n], 1 - 0.45 * np.exp(-t * 9))
pump = pump[:, None]

G = dict(drums=0.5, bass=1.2, pad=2.6, chords=6.5, lead=5.0, fx=2.2, rev=1.5)
import json, os
if os.environ.get('GAINS'): G.update(json.loads(os.environ['GAINS']))
busses = dict(drums=drums, bass=bass * pump, pad=pad * pump, chords=chords * pump, lead=lead, fx=fx, rev=reverb(rev_send))
if os.environ.get('STATS'):
    a, b = t2s(8), t2s(40)
    for k, v in busses.items(): print(f'{k:7s} rms(groove) {20*np.log10(np.sqrt((v[a:b]**2).mean())*G[k]+1e-9):6.1f} dB')
mix = sum(busses[k] * G[k] for k in busses)
mix = fft_filter(mix, lo=38)
# gentle bus compression + soft clip
mix = fft_filter(mix, hi=16000)
mix /= np.max(np.abs(mix)) / 0.7
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix /= np.max(np.abs(mix)) / 0.7
fade = np.ones(N); fl = int(0.8 * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 2
mix *= fade[:, None]

out = sys.argv[1] if len(sys.argv) > 1 else 'intro.wav'
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('written', out, round(N / SR, 1), 's')
