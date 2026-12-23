"""8-bit sound effects synthesised with numpy (no music)."""
import wave
import numpy as np

SR = 44100
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(SR * d)) / SR


def sq(freq, d, duty=0.5):
    t = t_(d)
    if np.isscalar(freq):
        ph = (t * freq) % 1
    else:
        ph = np.cumsum(freq / SR) % 1
    return np.where(ph < duty, 1.0, -1.0)


def env(x, a=0.002, r=None):
    n = len(x); e = np.ones(n)
    na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r is None:
        e *= np.linspace(1, 0, n) ** 1.5
    else:
        nr = min(n, int(r * SR)); e[-nr:] *= np.linspace(1, 0, nr)
    return x * e


def sweep(f0, f1, d):
    return np.geomspace(f0, f1, int(SR * d))


def noise(d):
    return rng.uniform(-1, 1, int(SR * d))


def lowpass(x, k=8):
    return np.convolve(x, np.ones(k) / k, mode='same')


def make(name, **kw):
    if name == 'blip':
        p = kw.get('pitch', 1.0)
        return 0.16 * env(sq(880 * p, 0.035, 0.25))
    if name == 'menu':
        return 0.3 * env(np.concatenate([sq(1320, 0.03), sq(1760, 0.04)]))
    if name == 'pop':
        return 0.35 * env(sq(sweep(400, 1400, 0.08), 0.08))
    if name == 'tick':
        return 0.25 * env(sq(1800, 0.03))
    if name == 'alarm':
        parts = [sq(sweep(700, 1100, 0.12), 0.12, 0.5) for _ in range(3)]
        return 0.32 * env(np.concatenate(parts), r=0.05)
    if name == 'whoosh':
        n = noise(0.3); n = lowpass(n, 6)
        e = np.sin(np.linspace(0, np.pi, len(n))) ** 2
        return 0.35 * n * e
    if name == 'cut':
        n = lowpass(noise(0.12), 3)
        return 0.3 * env(n)
    if name == 'slam':
        a = env(sq(sweep(220, 50, 0.35), 0.35))
        b = env(lowpass(noise(0.35), 12))
        return 0.55 * a + 0.4 * b
    if name == 'thud':
        return 0.6 * env(sq(sweep(140, 40, 0.25), 0.25)) + 0.3 * env(lowpass(noise(0.25), 20))
    if name == 'hit':
        a = env(lowpass(noise(0.22), 3))
        b = env(sq(sweep(600, 90, 0.22), 0.22, 0.3))
        return 0.45 * a + 0.35 * b
    if name == 'fall':
        return 0.3 * env(sq(sweep(1200, 150, 0.4), 0.4, 0.25), r=0.1)
    if name == 'sparkle':
        notes = [1046, 1318, 1568, 2093]
        return 0.25 * np.concatenate([env(sq(f, 0.06, 0.25)) for f in notes])
    if name == 'crit':
        notes = [523, 659, 784, 1046, 1318, 1568]
        return 0.3 * np.concatenate([env(sq(f, 0.05, 0.5), r=0.01) for f in notes])
    if name == 'drain':
        steps = np.concatenate([sq(f, 0.045, 0.5) for f in np.geomspace(900, 120, 18)])
        return 0.22 * env(steps, r=0.05)
    if name == 'bip':
        d = kw.get('dur', 0.6)
        x = np.sin(2 * np.pi * 1000 * t_(d))
        return 0.45 * env(x, a=0.005, r=0.01)
    if name == 'ko':
        a = env(sq(sweep(300, 40, 0.9), 0.9, 0.5), r=0.4)
        b = env(lowpass(noise(0.9), 30), r=0.6)
        return 0.5 * a + 0.35 * b
    raise KeyError(name)


def render(events, dur, path):
    buf = np.zeros(int(SR * (dur + 1)))
    for t, name, kw in events:
        x = np.asarray(make(name, **kw), dtype=float)
        i = int(t * SR)
        j = min(len(buf), i + len(x))
        buf[i:j] += x[:j - i]
    buf = buf[:int(SR * dur)]
    peak = np.max(np.abs(buf)) or 1
    buf = buf / peak * 0.7  # about -3 dBFS peak
    pcm = (buf * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
