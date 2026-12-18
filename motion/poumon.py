"""Video 50 (~21 s): Nike Poumon - dark 'heart monitor' concept. Screamed hook '120 BALLES ?! POUR UNE VESTE ?!' over
the jacket with breathing pink lungs and an ECG line, front/back flip, Vinted card (hand tile blurred), the wallet's
ECG flatlines, then revives in green with the supplier (3x moins cher), Discord en bio."""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import (stage2, rimlit, vin_card, glow_num, pointer, place_product, headline, VIGN, GRAIN, BASE, SCR, RED,
                  WHITE, PILL_AUTH, PILL_DEST)
from division import (W, H, FPS, SR, INK, font, clamp, eo, eio, eback, k, paste, draw_ring_box, pill, word_img, fit_h)

PINK = (255, 120, 110)
MINT = (80, 255, 160)
DUR = 21.0
VO = os.path.join(SCR, 'dl_vo16', 'poumon.mp3')
D = os.path.join(SCR, 'poumon')
FRONT = Image.open(os.path.join(D, 'front.png')).convert('RGBA')
BACK = Image.open(os.path.join(D, 'back.png')).convert('RGBA')
PH = 760


def lung_glow(cut, h):
    im = fit_h(cut, h)
    a = np.array(im).astype(int)
    m = ((a[..., 0] > 200) & (a[..., 1] > 100) & (a[..., 1] < 200) & (a[..., 2] < 185) & (a[..., 3] > 200)).astype(np.uint8) * 255
    pad = 90
    full = Image.new('L', (im.width + 2 * pad, im.height * 2 + 2 * pad), 0)
    full.paste(Image.fromarray(m), (pad, pad))
    g = Image.new('RGBA', full.size, PINK + (255,)); g.putalpha(full.filter(ImageFilter.GaussianBlur(28)))
    return g


PF = rimlit(FRONT, PH, PINK)
PB = rimlit(BACK, PH, PINK)
GF = lung_glow(FRONT, PH)
GB = lung_glow(BACK, PH)
PF_M = rimlit(FRONT, PH, MINT)
PF_S = rimlit(FRONT, int(PH * 0.6), MINT)
CARD, CPAD, CS = vin_card(os.path.join(D, 'vinted_clean.png'), (0, 535, 1170, 2020))
PRICE_BOX = (70, 1340, 660, 1470)
PILL_BIO = pill('DISCORD EN BIO', 54, MINT, INK)
PILL_VINTED = pill('PRIX VINTED', 40, RED, WHITE)

WORDS = [(0.16, '120'), (0.72, 'BALLES ?!'), (1.253, 'POUR'), (1.44, 'UNE'), (1.6, 'VESTE ?!'),
         (3.0, 'ESPÈCE'), (3.28, 'DE'), (3.44, 'GROS'), (3.8, 'FLOCO'), (4.16, 'VA !'),
         (4.8, 'LA'), (5.04, 'NIKE'), (5.36, 'POUMON.'),
         (6.08, 'DEVANT...'), (6.827, 'DERRIÈRE...'), (7.68, 'LES'), (7.84, 'POUMONS'), (8.16, 'EN'), (8.4, 'MESH.'),
         (9.017, 'ET'), (9.12, 'SUR'), (9.28, 'VINTED,'), (9.88, "Y'A"), (10.08, 'DES'), (10.24, 'GROS'), (10.56, 'FILS'),
         (10.8, 'DE'), (11.15, '#BIP'), (11.51, 'QUI'), (11.6, 'LA'), (11.8, 'PAIENT'), (12.2, '120'), (12.48, 'EUROS.'),
         (13.2, 'TON'), (13.44, 'PORTE-MONNAIE,'), (14.16, 'IL'), (14.36, 'RESPIRE'), (14.72, 'PLUS'), (14.88, 'LÀ.'),
         (15.497, 'MON'), (15.573, 'FOURNISSEUR ?'), (16.347, 'TROIS'), (16.48, 'FOIS'), (16.68, 'MOINS'), (16.92, 'CHER.'),
         (17.4, 'AUTHENTIQUE.'), (18.12, 'EN'), (18.24, 'DÉSTOCKAGE.'),
         (19.08, 'LE'), (19.2, 'DISCORD'), (19.76, 'EST'), (19.96, 'EN'), (20.12, 'BIO.')]
BREAKS = [0.16, 1.253, 3.0, 4.8, 6.08, 6.827, 7.68, 9.017, 9.88, 11.51, 13.2, 15.497, 16.347, 17.4, 19.08]
ACC = {'120': RED, 'BALLES ?!': RED, 'VESTE ?!': RED, 'FLOCO': PINK, 'POUMON.': PINK, 'POUMONS': PINK, 'MESH.': PINK,
       'VINTED,': RED, '#BIP': RED, 'EUROS.': RED, 'PORTE-MONNAIE,': RED, 'FOURNISSEUR ?': MINT, 'CHER.': MINT,
       'AUTHENTIQUE.': MINT, 'DÉSTOCKAGE.': MINT, 'DISCORD': MINT, 'BIO.': MINT}


def beat_shape(u):
    """One heartbeat over u in [0,1): flat, small P, sharp QRS, T wave."""
    if 0.30 < u < 0.36: return 0.12 * math.sin((u - 0.30) / 0.06 * math.pi)
    if 0.40 < u < 0.42: return -0.15 * (u - 0.40) / 0.02
    if 0.42 <= u < 0.45: return -0.15 + 1.15 * (u - 0.42) / 0.03
    if 0.45 <= u < 0.49: return 1.0 - 1.35 * (u - 0.45) / 0.04
    if 0.49 <= u < 0.52: return -0.35 + 0.35 * (u - 0.49) / 0.03
    if 0.60 < u < 0.72: return 0.22 * math.sin((u - 0.60) / 0.12 * math.pi)
    return 0.0


def ecg(img, t, y, col, amp=120, period=420, speed=520, flat=0.0, x0=60, x1=1020, width=6):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = []
    head = x0 + ((t * speed) % (x1 - x0 + 200)) - 100
    for x in range(x0, x1, 3):
        u = ((x + t * speed * 0) / period) % 1
        v = beat_shape(u) * amp * (1 - flat)
        pts.append((x, y - v))
    # trail fade: brighter near the sweep head
    for i in range(len(pts) - 1):
        dx = (pts[i][0] - head) % (x1 - x0 + 200)
        a = int(255 * max(0.18, 1 - dx / 900))
        d.line([pts[i], pts[i + 1]], fill=col + (a,), width=width)
    g = lay.filter(ImageFilter.GaussianBlur(10))
    img.alpha_composite(g); img.alpha_composite(g); img.alpha_composite(lay)


def jacket(img, t, cx, foot, sc=1.0, a=1.0, flip=0.0, breathe=True, prod=None):
    """flip 0 -> front, 1 -> back, with a horizontal squash through 0.5."""
    if prod is None:
        back = flip >= 0.5
        prod = PB if back else PF
        glow = GB if back else GF
    else:
        glow = None
    sx = abs(math.cos(flip * math.pi))
    br = 0.5 + 0.5 * math.sin(t * 2 * math.pi / 1.6) if breathe else 0.0
    s2 = sc * (1 + 0.012 * br)
    im, pad, h = prod
    w = max(2, int(im.width * s2 * max(sx, 0.02)))
    hh = int(im.height * s2)
    cy = foot - (pad + h) * s2 + hh / 2
    body = im.resize((w, hh), Image.BICUBIC)
    if a < 0.999:
        body.putalpha(body.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(body, (int(cx - w / 2), int(cy - hh / 2)))
    if glow is not None and breathe:
        gl = glow.resize((w, hh), Image.BICUBIC)
        gl.putalpha(gl.getchannel('A').point(lambda v: int(v * (0.2 + 0.45 * br) * a)))
        img.alpha_composite(gl, (int(cx - w / 2), int(cy - hh / 2)))


def monitor(img, t, t0, y=1120, col=RED, flat=0.0, label='', value=''):
    a = eo(k(t, t0, 0.3))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([50, y - 330, 1030, y + 260], 36, fill=(10, 12, 14, int(230 * a)), outline=col + (int(120 * a),), width=3)
    for gx in range(90, 1000, 60):
        d.line([(gx, y - 300), (gx, y + 230)], fill=(255, 255, 255, int(12 * a)), width=1)
    for gy in range(y - 300, y + 231, 60):
        d.line([(80, gy), (1000, gy)], fill=(255, 255, 255, int(12 * a)), width=1)
    d.text((90, y - 290), label, font=font(40, 'InterDisplay-SemiBold'), fill=col + (int(255 * a),))
    d.text((990, y - 290), value, font=font(64), fill=col + (int(255 * a),), anchor='ra')
    img.alpha_composite(lay)
    if a > 0.05:
        ecg(img, t, y + 40, col, amp=150, flat=flat, x0=90, x1=990)


def render(t):
    sup = t >= 15.45
    col = MINT if sup else (RED if 9.0 <= t < 15.45 else PINK)
    img = stage2(t, col, 1.0)
    # S1+S2 hook + floco (0 - 4.8)
    if t < 4.9:
        out = eio(k(t, 4.75, 0.2))
        dim = 1.0
        jacket(img, t, 540, 1520, 1.0 + 0.03 * t / 4.8, (1 - out) * dim)
        ecg(img, t, 1700, PINK, amp=110 * (1 + 0.6 * math.sin(math.pi * k(t, 0.16, 0.4))))
        if t < 2.44:
            p = eback(k(t, 0.0, 0.25), 2.0)
            sh = math.sin(t * 70) * 10 * (1 - k(t, 0.1, 0.6))
            paste(img, glow_num('120 € ?!', 210, RED), 540 + sh, 600, p, min(1, p * 2), rot=-4)
        if 3.0 <= t < 4.8:
            p = eback(k(t, 3.0, 0.3), 2.0)
            paste(img, glow_num('GROS FLOCO', 150, WHITE), 540, 600, p, min(1, p * 2), rot=-5)
    # S3 showcase (4.8 - 9.0): front -> flip to back at 6.83 -> lungs breathe
    if 4.75 <= t < 9.1:
        e = eback(k(t, 4.8, 0.5), 1.0)
        out = eio(k(t, 8.95, 0.15))
        flip = eio(k(t, 6.7, 0.45))
        jacket(img, t, 540, 1560 + (1 - e) * 200, 1.08, min(1, e * 1.5) * (1 - out), flip=flip)
        if t >= 7.84:
            p = eo(k(t, 7.84, 0.35))
            paste(img, pill('MESH RESPIRANT', 44, PINK, INK), 540, 1700, eback(p, 1.4), p)
    # S4 Vinted (9.0 - 13.2)
    if 8.95 <= t < 13.35:
        e = eback(k(t, 9.0, 0.55), 1.0)
        out = eio(k(t, 13.05, 0.3))
        sc = (0.8 + 0.08 * e) * (1 + 0.04 * math.sin(math.pi * k(t, 12.2, 0.35)))
        cy = 1200 + (1 - e) * 500 - out * 200
        paste(img, CARD, 540, cy, sc, min(1, e * 1.5) * (1 - out))
        if out < 0.02 and e > 0.98:
            s = CS * sc
            ox = 540 - CARD.width * sc / 2 + CPAD * sc
            oy = cy - CARD.height * sc / 2 + CPAD * sc
            x0, y0, x1, y1 = PRICE_BOX
            draw_ring_box(img, t, ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s, t0=12.2)
    # S5 wallet flatline (13.2 - 15.45)
    if 13.2 <= t < 15.6:
        out = eio(k(t, 15.4, 0.2))
        flat = eio(k(t, 13.8, 1.1))
        bpm = int(round(120 * (1 - flat)))
        if out < 1:
            monitor(img, t, 13.2, col=RED, flat=flat, label='PORTE-MONNAIE', value=f'{bpm} BPM')
    # S6 revival (15.45 - 19.08)
    if 15.45 <= t < 19.2:
        if t < 15.6:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(220 * (1 - k(t, 15.45, 0.15))))))
        out = eio(k(t, 19.0, 0.2))
        a = 1 - out
        ecg(img, t, 1080, MINT, amp=140 * eback(k(t, 15.5, 0.5), 1.5))
        if t >= 16.347:
            p = eback(k(t, 16.347, 0.4), 1.6)
            paste(img, glow_num('÷3', 300, MINT), 540, 820, p, min(1, p * 2) * a)
        jacket(img, t, 540, 1700, 0.5, a * eo(k(t, 15.6, 0.4)), breathe=False, prod=PF_M)
        y = 1780
        tw = PILL_AUTH.width + PILL_DEST.width + 24
        if t >= 17.4:
            pa = eback(k(t, 17.4, 0.4), 1.4)
            xa = 540 if t < 18.24 else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, 18.24, 0.3))
            paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * a)
        if t >= 18.24:
            pd = eback(k(t, 18.24, 0.4), 1.4)
            paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * a)
    # S7 CTA
    if t >= 19.0:
        e = eback(k(t, 19.05, 0.5), 1.0)
        jacket(img, t, 420, 1560 + (1 - e) * 300, 0.62, min(1, e * 1.4))
        pointer(img, t, 19.2, MINT)
        pb = eback(k(t, 19.6, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1720, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, ACC)
    img.alpha_composite(VIGN)
    img.alpha_composite(GRAIN[int(t * FPS) % 4])
    return img.convert('RGB')


def sfx():
    n = int(DUR * SR); out = np.zeros(n)
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    tt = lambda d: np.arange(int(d * SR)) / SR
    def whoosh(d=0.5):
        x = np.random.default_rng(1).standard_normal(int(d * SR))
        y = np.convolve(x, np.ones(40) / 40, 'same')
        return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 3
    def impact():
        x = tt(0.8); return np.sin(2 * np.pi * (48 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 5)
    def beep(d=0.12, f=1050):
        x = tt(d); e = np.minimum(1, np.minimum(x / 0.005, (d - x) / 0.005)); return np.sin(2 * np.pi * f * x) * e
    add(0.12, impact(), 0.6)
    for b in (0.4, 1.4, 2.4): add(b, beep(), 0.12)  # monitor beeps in the hook
    add(3.0, impact(), 0.35)
    add(4.7, whoosh(0.45), 0.25)
    add(6.7, whoosh(0.4), 0.2)
    add(8.9, whoosh(0.45), 0.25)
    add(11.15, beep(0.36, 1000), 0.26)
    for i, b in enumerate((13.5, 14.0, 14.6)): add(b, beep(), 0.12)
    add(15.0, beep(0.45, 1050), 0.14)  # flatline tone
    add(15.45, impact(), 0.5)
    add(16.347, impact(), 0.3)
    add(19.0, whoosh(0.45), 0.25)
    return out


def main():
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_poumon.jpg'); sh.save(p); print('preview', p); return
    out = os.environ.get('OUT', os.path.join(SCR, 'poumon.mp4'))
    wav = os.path.join(SCR, 'poumon_sfx.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(sfx(), -1, 1) * 32767).astype(np.int16).tobytes())
    af = ('[1:a]volume=0.5[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-i', VO, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(DUR),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', out)


if __name__ == '__main__':
    main()
