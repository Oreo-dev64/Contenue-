"""Shared helpers for the voice-less supplier videos 59-61: a synthesized dark trap beat, word-cue captions
built from (time, text) pairs, beat zoom punches and a render loop that runs on music only."""
import math, os, wave
import numpy as np
from PIL import Image, ImageDraw
from division import W, H, SR, font, pill, INK
from dark import WHITE, RED, rimlit
from b3common import run, tt, SCR

BPM = 120
BEAT = 60 / BPM
S16 = BEAT / 4


# ------------------------------------------------------------------ music
def _kick():
    x = tt(0.45)
    return np.tanh(2.2 * np.sin(2 * np.pi * (45 * x + 110 / 25 * (1 - np.exp(-x * 25)))) * np.exp(-x * 7))


def _clap(seed):
    r = np.random.default_rng(seed); x = tt(0.25)
    n = r.standard_normal(len(x))
    n = n - np.convolve(n, np.ones(6) / 6, 'same')
    env = sum(np.exp(-np.clip(x - d, 0, None) * 60) * (x >= d) for d in (0, 0.012, 0.024)) / 2
    return n * env * np.exp(-x * 14)


def _hat(seed, d=0.05):
    r = np.random.default_rng(seed); x = tt(d)
    n = r.standard_normal(len(x)); n = n - np.convolve(n, np.ones(3) / 3, 'same')
    return n * np.exp(-x * 120)


def _bass(f, d):
    x = tt(d)
    ph = 2 * np.pi * f * x
    env = np.minimum(1, x / 0.01) * np.exp(-x * 0.9) * np.minimum(1, (d - x) / 0.03)
    return np.tanh(1.8 * (np.sin(ph) + 0.25 * np.sin(2 * ph))) * env


def _pad(freqs, d):
    x = tt(d)
    s = sum(np.sin(2 * np.pi * f * x + 0.3 * np.sin(2 * np.pi * 0.25 * x)) for f in freqs) / len(freqs)
    env = np.minimum(1, x / 0.6) * np.minimum(1, (d - x) / 0.4)
    return s * env


ROOTS = [55.0, 43.65, 65.41, 49.0]          # A1 F1 C2 G1
CHORDS = [(220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7)]


def music(dur, start=0.0, breaks=(), end=None):
    """Dark 120 bpm beat. `breaks`: (t0, t1) spans with drums muted (bass + pad only)."""
    n = int(dur * SR); out = np.zeros(n)

    def add(t0, sig, g):
        i = int(t0 * SR)
        if i >= n or i < 0: return
        j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g

    end = end or dur
    kick, hat = _kick(), _hat(3)
    t = start; step = 0
    while t < end:
        bar = int(step // 16); s = step % 16
        muted = any(a <= t < b for a, b in breaks)
        if not muted:
            if s in (0, 6, 10) or (bar % 2 == 1 and s == 14): add(t, kick, 0.9)
            if s in (4, 12): add(t, _clap(step), 0.45)
            if s % 2 == 0: add(t, hat, 0.16 if s % 4 else 0.22)
            elif bar % 2 == 1 and s >= 13: add(t, _hat(step), 0.12)
        if s == 0:
            ci = bar % 4
            add(t, _bass(ROOTS[ci], 16 * S16), 0.42)
            add(t, _pad(CHORDS[ci], 16 * S16), 0.07)
        t += S16; step += 1
    return out


def riser(d=1.0):
    x = tt(d)
    n = np.random.default_rng(9).standard_normal(len(x))
    n = np.convolve(n, np.ones(8) / 8, 'same')
    tone = np.sin(2 * np.pi * (200 * x + 600 * x ** 2 / d))
    return (n * 0.6 + tone * 0.3) * (x / d) ** 2


# ------------------------------------------------------------------ captions
def seq(cues, gap=0.07):
    """[(t, 'SOME WORDS'), ...] -> (WORDS, BREAKS) for dark.headline; every cue starts a new block."""
    words, breaks = [], []
    for t, txt in cues:
        breaks.append(t)
        for i, w in enumerate(txt.split()):
            words.append((t + i * gap, w))
    return words, breaks


def beat_punch(t, t0=0.0, amt=0.025):
    """Small zoom kick on every beat (decays within the beat)."""
    if t < t0: return 1.0
    ph = ((t - t0) % BEAT) / BEAT
    return 1 + amt * math.exp(-ph * 7)


def zoom(img, z, cx=540, cy=960):
    if abs(z - 1) < 1e-3: return img
    w, h = W / z, H / z
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    return img.transform((W, H), Image.EXTENT, box, Image.BILINEAR)


def flash(img, a, col=(255, 255, 255)):
    if a <= 0: return
    img.alpha_composite(Image.new('RGBA', (W, H), col + (int(255 * min(1, a)),)))


def price_tag(text, sz=64, bg=RED, fg=WHITE):
    return pill(text, sz, bg, fg)


def strike(img, cx, cy, w, p, col=WHITE, width=12):
    if p <= 0: return
    d = ImageDraw.Draw(img)
    x0 = cx - w / 2; x1 = x0 + w * min(1, p)
    d.line([(x0, cy + 8), (x1, cy - 8)], fill=col + (255,), width=width)


PRODS = [('POUMON', 120, 'poumon/front.png'), ('TOKYO', 120, 'tokyo/pant_cut.png'), ('AEROSWIFT', 130, 'aero/cut.png'),
         ('UA', 149, 'ua/ua_cut.png'), ('DIVISION', 160, 'div/flat_cut.png'), ('ZABUZA', 180, 'zab/cut.png'),
         ('BERLIN', 250, 'berlin/cut.png')]


def product(name, h, col):
    f = dict((n, p) for n, _, p in PRODS)[name]
    return rimlit(Image.open(os.path.join(SCR, f)).convert('RGBA'), h, col)


def run_music(name, render, sfx, dur):
    sil = os.path.join(SCR, f'{name}_silence.wav')
    with wave.open(sil, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.zeros(int(dur * SR), np.int16).tobytes())
    run(name, render, sfx, sil, dur)
