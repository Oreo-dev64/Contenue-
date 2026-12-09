"""Video 47 (~20 s): clean motion design - 'Arrete. N'achete surtout pas le Nike Running Tokyo a 120 balles.'
Hero cut-out hook with a red price tag, Vinted screenshot (hand/feet tiles blurred, no username), rolling 120 € counter,
supplier side on black, '3x moins cher' bar split, 'Discord en bio' + follow CTA. Few soft sound effects."""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
import division as dv
from division import (W, H, FPS, SR, INK, RED, VOLT, NIGHT, font, clamp, eo, eio, eback, k, shadowed, rounded, fit_w,
                      fit_h, paste, draw_ring_box, pill, big_num, ghost_text, pointer, BG_L, BG_D, GRAIN, VGLOW,
                      PILL_AUTH, PILL_DEST, PILL_BIO)

SCR = dv.SCR
D = os.path.join(SCR, 'tokyo')
VO = os.path.join(SCR, 'dl_vo14', 'tokyo.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'tokyo.mp4'))
DUR = 20.0

VIN = shadowed(rounded(fit_w(Image.open(os.path.join(D, 'vinted_clean.png')).convert('RGB'), 860), 34), 40, (0, 30), 0.35)
VIN_PAD = 120
_s = 860 / 1170
PRICE_BOX = (70 * _s, 1365 * _s, 650 * _s, 1490 * _s)
CUT = Image.open(os.path.join(D, 'pant_cut.png')).convert('RGBA')
HERO = shadowed(fit_h(CUT, 1060), 36, (0, 30), 0.45)
HERO_D = shadowed(fit_h(CUT, 1000), 40, (0, 30), 0.75)
PILL_VINTED = pill('PRIX VINTED', 40, INK, (255, 255, 255))
PILL_SUB = pill('ABONNE-TOI', 50, (255, 255, 255), INK)

dv.WORDS = [(0.08, 'ARRÊTE.'),
            (0.8, "N'ACHÈTE"), (1.2, 'SURTOUT'), (1.64, 'PAS'), (1.72, 'LE'), (1.84, 'NIKE'), (2.2, 'RUNNING'),
            (2.4, 'TOKYO'), (2.72, 'À'), (2.84, '120'), (3.12, 'BALLES.'),
            (3.813, 'PARCE'), (3.947, 'QUE'), (4.08, 'SUR'), (4.2, 'VINTED,'),
            (4.8, "Y'A"), (4.96, 'ENCORE'), (5.28, 'DES'), (5.44, 'GROS'), (5.72, 'FLOCOS'), (6.08, 'QUI'),
            (6.24, 'LE'), (6.36, 'PAIENT'), (6.56, 'CE'), (6.72, 'PRIX-LÀ...'),
            (8.96, 'POUR'), (9.12, 'UN'), (9.28, 'JOGGING.'),
            (10.213, 'MON'), (10.293, 'FOURNISSEUR ?'), (11.04, 'IL'), (11.2, "L'A."),
            (11.68, 'AUTHENTIQUE.'), (12.507, 'EN'), (12.64, 'DÉSTOCKAGE.'),
            (13.44, 'TROIS'), (13.76, 'FOIS'), (13.96, 'MOINS'), (14.16, 'CHER.'),
            (14.72, 'TROIS'), (15.04, 'FOIS.'),
            (15.76, 'LE'), (15.96, 'DISCORD'), (16.24, 'EST'), (16.36, 'EN'), (16.64, 'BIO.'),
            (16.96, 'ABONNE-TOI...'), (17.76, 'SINON'), (18.08, 'TU'), (18.16, 'VAS'), (18.28, 'LE'), (18.4, 'PAYER'),
            (18.72, 'PLEIN'), (18.96, 'POT.')]
dv.BREAKS = [0.08, 0.8, 1.84, 3.813, 4.8, 6.08, 7.5, 8.96, 10.213, 11.04, 11.68, 13.44, 14.72, 15.76, 16.96, 17.76]
dv.ACCENT = {'ARRÊTE.': RED, 'TOKYO': RED, '120': RED, 'BALLES.': RED, 'FLOCOS': RED, 'VINTED,': RED,
             'FOURNISSEUR ?': 'acc', "L'A.": 'acc', 'AUTHENTIQUE.': 'acc', 'DÉSTOCKAGE.': 'acc', 'CHER.': 'acc',
             'DISCORD': 'acc', 'BIO.': 'acc', 'ABONNE-TOI...': 'acc', 'POT.': 'acc'}

DARK_T = 10.2


def price_tag(t, t0):
    """Swinging red price tag '120 €'."""
    p = eback(k(t, t0, 0.45), 1.6)
    if p <= 0: return None, 0
    f = font(70)
    tw = f.getlength('120 €')
    w, h = int(tw + 110), 130
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, h / 2), (44, 0), (w, 0), (w, h), (44, h)], fill=RED)
    d.ellipse([26, h / 2 - 11, 48, h / 2 + 11], fill=(255, 255, 255))
    d.text((70 + tw / 2, h / 2 + 3), '120 €', font=f, fill=(255, 255, 255), anchor='mm')
    sw = math.sin((t - t0) * 5) * 9 * math.exp(-(t - t0) * 1.5)
    return im, (p, sw)


def scene_light(img, t):
    # A: hero hook 0 -> 3.8
    if t < 4.2:
        out = eio(k(t, 3.7, 0.45))
        e = eo(k(t, 0.0, 0.5))
        gx = ghost_text('TOKYO', 330)
        paste(img, gx, 540 - t * 16, 1110, 1.0, e * (1 - out))
        sc = 0.96 + 0.04 * e + 0.015 * t
        paste(img, HERO, 540 - out * 700, 1160 + (1 - e) * 120 + math.sin(t * 1.5) * 6, sc, e)
        if t < 0.6:  # frame-0 stop slash for the hook
            pass
        tag, st = price_tag(t, 2.84)
        if tag is not None:
            p, sw = st
            paste(img, tag, 790 - out * 700, 760, p, min(1, p), rot=-12 + sw)
        # 'ARRETE.' stop ring around the hero on frame 0
        if t < 0.9:
            a = 1 - eo(k(t, 0.6, 0.3))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            r = 470 * (1.08 - 0.08 * eo(k(t, 0, 0.3)))
            d.ellipse([540 - r, 1160 - r, 540 + r, 1160 + r], outline=RED + (int(255 * a),), width=22)
            d.line([(540 - r * 0.7, 1160 + r * 0.7), (540 + r * 0.7, 1160 - r * 0.7)], fill=RED + (int(255 * a),), width=22)
            img.alpha_composite(lay)
    # B: Vinted 3.8 -> 7.5
    if 3.6 <= t < 8.0:
        e = eo(k(t, 3.75, 0.55))
        out = eio(k(t, 7.35, 0.45))
        z = 1.0 + 0.02 * (t - 3.7)
        cy = 1190 + (1 - e) * 900 - out * 120
        sc = z * (0.94 + 0.06 * e) * (1 - 0.25 * out)
        paste(img, VIN, 540 + (1 - e) * 0, cy, sc, e * (1 - out))
        cw = (VIN.width - 2 * VIN_PAD) * sc
        s = cw / 860
        ox = 540 - VIN.width * sc / 2 + VIN_PAD * s
        oy = cy - VIN.height * sc / 2 + VIN_PAD * s
        if out < 0.05:
            draw_ring_box(img, t, ox + PRICE_BOX[0] * s, oy + PRICE_BOX[1] * s, ox + PRICE_BOX[2] * s,
                          oy + PRICE_BOX[3] * s, t0=6.36)
    # C: counter 7.5 -> 10.2
    if 7.5 <= t < DARK_T + 0.2:
        a = eo(k(t, 7.55, 0.3))
        p = eio(k(t, 7.76, 1.1))
        v = int(round(120 * p))
        punch = 1 + 0.06 * math.sin(math.pi * k(t, 8.32, 0.3))
        paste(img, big_num(f'{v} €', 330, RED), 540, 860, punch * (0.9 + 0.1 * a), a)
        paste(img, PILL_VINTED, 540, 1080, 1.0, eo(k(t, 7.9, 0.3)))
        e = eo(k(t, 8.96, 0.5))
        paste(img, HERO, 540, 1450 + (1 - e) * 500, 0.46, e, rot=0)
        if t >= 9.28:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            pr = eo(k(t, 9.28, 0.3))
            d.text((540, 1730), 'POUR UN JOGGING', font=font(46, 'InterDisplay-Bold'), fill=INK + (int(140 * pr),), anchor='mm')
            img.alpha_composite(lay)


def scene_dark(img, t):
    if t < 13.4 or t >= 15.7: img.alpha_composite(VGLOW)
    # D: supplier 10.2 -> 13.44
    if t < 13.7:
        out = eio(k(t, 13.35, 0.35))
        if t < 11.04:
            p = eo(k(t, 10.25, 0.5))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            r = 120 + 12 * math.sin(t * 6)
            d.ellipse([540 - r, 1100 - r, 540 + r, 1100 + r], outline=VOLT + (int(200 * p),), width=8)
            d.text((540, 1100), '?', font=font(150), fill=VOLT + (int(255 * p),), anchor='mm')
            img.alpha_composite(lay)
        e = eback(k(t, 11.04, 0.6), 1.0)
        if t >= 11.04:
            paste(img, HERO_D, 540, 1110 + (1 - e) * 650 - out * 160 + math.sin(t * 1.4) * 6, 0.86 * (0.9 + 0.1 * e),
                  min(1, e * 1.4) * (1 - out))
        pa = eback(k(t, 11.68, 0.4), 1.4); pd = eback(k(t, 12.64, 0.4), 1.4)
        y = 1640 - out * 60
        tw = PILL_AUTH.width + PILL_DEST.width + 24
        if t >= 11.68:
            xa = 540 if t < 12.64 else 540 - tw / 2 + PILL_AUTH.width / 2
            if t >= 12.64:
                m = eo(k(t, 12.64, 0.3)); xa = 540 + (xa - 540) * m
            paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * (1 - out))
        if t >= 12.64:
            paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
    # E: price split 13.44 -> 15.7
    if 13.4 <= t < 15.9:
        out = eio(k(t, 15.6, 0.3))
        a = eo(k(t, 13.44, 0.3)) * (1 - out)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        x0, x1, y0, hh = 110, 970, 900, 150
        split = eio(k(t, 13.76, 0.35))
        drop = eio(k(t, 13.96, 0.5))
        segw = (x1 - x0 - 2 * 24 * split) / 3
        for i in range(3):
            sx = x0 + i * (segw + 24 * split)
            yy = y0 + (drop * 140 if i > 0 else 0)
            al = a * (1 - drop if i > 0 else 1)
            col = VOLT if (i == 0 and drop > 0.5) else (255, 255, 255)
            d.rounded_rectangle([sx, yy, sx + segw, yy + hh], 26, fill=col + (int(255 * al),))
        if t < 13.76:
            d.text((540, y0 + hh / 2 + 4), '120 €', font=font(84), fill=INK + (int(255 * a),), anchor='mm')
        if t >= 14.16:
            lab = eo(k(t, 14.16, 0.35))
            d.text((x0 + segw / 2, y0 + hh / 2 + 4), '÷3', font=font(84), fill=INK + (int(255 * a * lab),), anchor='mm')
        img.alpha_composite(lay)
        paste(img, big_num('3X', 360, VOLT), 540, 1480, 0.85 + 0.15 * eback(k(t, 14.16, 0.4)), a * eo(k(t, 14.16, 0.3)))
        if t >= 14.66:
            dim = math.sin(math.pi * clamp((t - 14.66) / 1.05)) * 0.45
            img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim))))
    # F: CTA 15.76 -> end
    if t >= 15.6:
        e = eback(k(t, 15.7, 0.55), 1.0)
        paste(img, HERO_D, 420, 1130 + (1 - e) * 500 + math.sin(t * 1.4) * 6, 0.62, min(1, e * 1.4))
        pointer(img, t, 15.96)
        pb = eback(k(t, 16.64, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1640, pb, min(1, pb))


def render(t):
    dark = t >= DARK_T
    img = (BG_D if dark else BG_L).copy()
    (scene_dark if dark else scene_light)(img, t)
    if DARK_T - 0.45 <= t < DARK_T:
        p = eio(k(t, DARK_T - 0.45, 0.45))
        img.alpha_composite(Image.new('RGBA', (W, int(H * p) + 1), NIGHT + (255,)), (0, H - int(H * p) - 1))
    dv.headline(img, t, dark)
    img.alpha_composite(GRAIN[int(t * FPS) % 4])
    if t < 0.1: img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - t / 0.1)))))
    return img.convert('RGB')


def sfx_track():
    n = int(DUR * SR); out = np.zeros(n)
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    tt = lambda d: np.arange(int(d * SR)) / SR
    def whoosh(d=0.5):
        x = np.random.default_rng(1).standard_normal(int(d * SR))
        y = np.convolve(x, np.ones(40) / 40, 'same')
        return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 3
    def impact():
        x = tt(0.6); return np.sin(2 * np.pi * (55 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 7)
    def tick():
        x = tt(0.03); return np.sin(2 * np.pi * 2200 * x) * np.exp(-x * 160)
    add(0.0, impact(), 0.55)
    add(2.84, tick(), 0.25)
    add(3.6, whoosh(0.5), 0.3)
    add(6.36, tick(), 0.2)
    add(7.76, impact(), 0.4)
    for i in range(8): add(7.8 + i * 0.12 * (1 + i * 0.07), tick(), 0.1)
    add(DARK_T - 0.5, whoosh(0.6), 0.35)
    add(11.04, impact(), 0.3)
    add(13.76, tick(), 0.22); add(13.96, whoosh(0.4), 0.22)
    add(15.5, whoosh(0.5), 0.28)
    add(15.96, tick(), 0.22)
    return out


def main():
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_tokyo.jpg'); sh.save(p); print('preview', p); return
    wav = os.path.join(SCR, 'tokyo_sfx.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(sfx_track(), -1, 1) * 32767).astype(np.int16).tobytes())
    af = ('[1:a]volume=0.5[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-i', VO, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(DUR),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-movflags', '+faststart', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', OUT)


if __name__ == '__main__':
    main()
