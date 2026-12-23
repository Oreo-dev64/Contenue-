"""Video 49 v2 (~19.4 s): serious cinematic product-ad cut for the Nike Running Zabuza set - spotlight snap-on hook
('Tu me donnes combien pour ca ?'), editorial left-aligned type, macro detail pans with numbered labels, Vinted card,
clean side-by-side price comparison (Vinted vs fournisseur /3), comment-field CTA + Discord en bio.
Ice-blue accent, distinct from the AeroSwift video."""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import (stage2, rimlit, vin_card, glow_num, pointer, place_product, VIGN, GRAIN, BASE, SCR, RED, WHITE)
from division import (W, H, FPS, SR, INK, font, clamp, eo, eio, eback, k, paste, draw_ring_box, pill, word_img)

ICE = (140, 210, 255)
DUR = 19.4
VO = os.path.join(SCR, 'dl_vo15', 'zab2.mp3')
CUT = Image.open(os.path.join(SCR, 'zab', 'cut.png')).convert('RGBA')
PROD = rimlit(CUT, 760, ICE)
PROD_R = rimlit(CUT, 760, RED)
CARD, CPAD, CS = vin_card(os.path.join(SCR, 'zab', 'vinted.png'), (0, 535, 1170, 2030))
PRICE_BOX = (70, 1340, 660, 1475)
BIG = CUT.resize((CUT.width * 2, CUT.height * 2), Image.LANCZOS)

# macro shots: (start, end, anchor in CUT coords, label)
MACRO = [(3.44, 4.24, (70, 390), '01', 'MANCHES CÔTELÉES'),
         (4.24, 5.36, (315, 205), '02', 'SWOOSH RÉFLÉCHISSANT'),
         (5.36, 6.3, (560, 470), '03', 'COUPE RUNNING')]

WORDS = [(0.08, 'TU'), (0.2, 'ME'), (0.28, 'DONNES'), (0.56, 'COMBIEN'), (0.88, 'POUR'), (1.04, 'ÇA ?'),
         (6.373, 'SUR'), (6.48, 'VINTED,'), (7.04, 'LES'), (7.2, 'GROS'), (7.44, 'FLOCOS'), (7.8, 'LE'),
         (7.92, 'PAIENT'), (8.24, '180'), (8.88, 'BALLES.'),
         (10.48, 'BANDE'), (10.72, 'DE'), (10.88, 'GROS'), (11.16, 'FILS'), (11.36, 'DE'), (11.83, '#BIP'),
         (12.613, 'MON'), (12.72, 'FOURNISSEUR ?'), (13.493, 'TROIS'), (13.68, 'FOIS'), (13.84, 'MOINS'), (14.24, 'CHER.'),
         (14.587, 'AUTHENTIQUE.'), (15.253, 'EN'), (15.36, 'DÉSTOCKAGE.'),
         (16.24, 'ÉCRIS'), (16.48, 'TON'), (16.64, 'PRIX'), (16.76, 'EN'), (16.88, 'COMMENTAIRE.'),
         (17.6, 'LE'), (17.84, 'DISCORD'), (18.24, 'EST'), (18.36, 'EN'), (18.52, 'BIO.')]
BREAKS = [0.08, 1.84, 6.373, 10.48, 12.613, 13.493, 14.587, 16.24, 17.6]
ACC = {'COMBIEN': ICE, 'ÇA ?': ICE, 'VINTED,': RED, 'FLOCOS': RED, '180': RED, 'BALLES.': RED, '#BIP': RED,
       'FOURNISSEUR ?': ICE, 'CHER.': ICE, 'AUTHENTIQUE.': ICE, 'DÉSTOCKAGE.': ICE, 'PRIX': ICE, 'DISCORD': ICE, 'BIO.': ICE}


def headline(img, t, y=250):
    """Left-aligned editorial headline."""
    seg = None
    for i, b in enumerate(BREAKS):
        if t >= b - 0.05: seg = i
    if seg is None: return
    t0 = BREAKS[seg]; t1 = BREAKS[seg + 1] if seg + 1 < len(BREAKS) else 99
    ws = [(ts, w) for ts, w in WORDS if t0 - 0.01 <= ts < t1 - 0.01]
    if not ws: return
    sz = 96
    lay = Image.new('RGBA', (W, 700), (0, 0, 0, 0))
    x0, x, yy, lh, gap = 80, 80, y, sz * 1.08, sz * 0.24
    out_k = eo(k(t, t1 - 0.16, 0.16)) if t1 < 99 else 0
    # accent rule
    d = ImageDraw.Draw(lay)
    rl = eo(k(t, t0, 0.4))
    d.rectangle([x0, y - 70, x0 + 90 * rl, y - 64], fill=ICE + (int(255 * (1 - out_k)),))
    for ts, w in ws:
        im = word_img(w, sz, ACC.get(w, WHITE))
        if x > x0 and x + im.width > 1000:
            x = x0; yy += lh
        p = eo(k(t, ts - 0.04, 0.22))
        if p > 0:
            paste(lay, im, x + im.width / 2 - (1 - p) * 18, yy + im.height / 2, 1.0, p * (1 - out_k))
        x += im.width + gap
    g = lay.filter(ImageFilter.GaussianBlur(16))
    img.alpha_composite(g); img.alpha_composite(lay)


def mono(sz): return font(sz, 'InterDisplay-SemiBold')


def macro(img, t, m):
    t0, t1, (ax, ay), num, label = m
    p = clamp((t - t0) / (t1 - t0))
    a = eo(k(t, t0, 0.25)) * (1 - eo(k(t, t1 - 0.12, 0.12)))
    sc = 1.0 + 0.12 * p
    im = BIG
    # anchor centred, drifting slightly
    cx = 540 - (ax * 2 - im.width / 2) * sc + (p - 0.5) * 60
    cy = 1020 - (ay * 2 - im.height / 2) * sc
    tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(tmp, im, cx, cy, sc, 1.0)
    tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * a)))
    img.alpha_composite(tmp)
    # thin frame corners + label
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    c = ICE + (int(220 * a),)
    for (x, y, sx, sy) in ((70, 560, 1, 1), (1010, 560, -1, 1), (70, 1500, 1, -1), (1010, 1500, -1, -1)):
        d.line([(x, y), (x + 60 * sx, y)], fill=c, width=4); d.line([(x, y), (x, y + 60 * sy)], fill=c, width=4)
    d.text((80, 1580), num, font=font(64), fill=ICE + (int(255 * a),))
    d.line([(180, 1618), (180 + 70 * eo(k(t, t0 + 0.05, 0.3)), 1618)], fill=WHITE + (int(200 * a),), width=3)
    d.text((270, 1618), label, font=mono(50), fill=WHITE + (int(255 * a),), anchor='lm')
    img.alpha_composite(lay)


def compare(img, t):
    """Side-by-side: VINTED 180 € (struck) | FOURNISSEUR /3."""
    a = eo(k(t, 12.62, 0.35)) * (1 - eo(k(t, 16.1, 0.2)))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # divider
    dl = eio(k(t, 12.7, 0.5))
    d.line([(540, 760), (540, 760 + 620 * dl)], fill=(255, 255, 255, int(90 * a)), width=2)
    d.text((290, 800), 'VINTED', font=mono(40), fill=(200, 200, 205, int(255 * a)), anchor='mm')
    d.text((790, 800), 'MON FOURNISSEUR', font=mono(40), fill=ICE + (int(255 * a),), anchor='mm')
    d.text((290, 960), '180 €', font=font(120), fill=RED + (int(255 * a),), anchor='mm')
    st = eio(k(t, 13.9, 0.35))
    if st > 0:
        d.line([(150, 975), (150 + 280 * st, 945)], fill=(255, 255, 255, int(230 * a)), width=8)
    r = eback(k(t, 13.493, 0.45), 1.6)
    if t >= 13.493:
        f = font(int(170 * min(1.2, r)))
        d.text((790, 960), '÷3', font=f, fill=ICE + (int(255 * a * min(1, r)),), anchor='mm')
    for i, (ts, txt) in enumerate(((14.587, 'Authentique'), (15.36, 'En déstockage'))):
        if t >= ts:
            p = eo(k(t, ts, 0.3))
            y = 1180 + i * 100
            x = 640 + (1 - p) * 30
            d.ellipse([x, y - 26, x + 52, y + 26], fill=ICE + (int(255 * a * p),))
            d.line([(x + 14, y), (x + 24, y + 11), (x + 40, y - 11)], fill=INK + (int(255 * a * p),), width=6)
            d.text((x + 76, y), txt, font=mono(48), fill=WHITE + (int(255 * a * p),), anchor='lm')
    g = lay.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(g); img.alpha_composite(lay)
    # product small, left-bottom of the left column
    e = eo(k(t, 12.7, 0.5))
    place_product(img, PROD_R, 290, 1620, 0.42 * e + 0.01, a * 0.8)


def comment_box(img, t):
    a = eback(k(t, 16.3, 0.45), 1.2)
    if a <= 0: return
    box = Image.new('RGBA', (900, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
    d.rounded_rectangle([0, 0, 899, 139], 70, fill=(28, 28, 34, 245), outline=(255, 255, 255, 60), width=2)
    txt = 'Ton prix : '
    d.text((50, 70), txt, font=mono(46), fill=(170, 170, 180), anchor='lm')
    x = 50 + mono(46).getlength(txt)
    if int(t * 2.4) % 2 == 0:
        d.rectangle([x + 4, 44, x + 10, 96], fill=ICE)
    d.ellipse([790, 20, 890, 120], fill=ICE)
    d.polygon([(825, 46), (825, 94), (866, 70)], fill=INK)
    paste(img, box, 540, 1560, 0.9 + 0.1 * min(1, a), min(1, a))


PILL_BIO = pill('DISCORD EN BIO', 54, ICE, INK)


def render(t):
    vinted = 6.24 <= t < 12.62
    img = stage2(t, RED if vinted else ICE, 1.0) if t >= 0.12 else BASE.copy()
    # S1 hook: spotlight snap-on
    if t < 0.25:
        img.alpha_composite(stage2(t, ICE, 1.0).point(lambda v: v) if False else Image.new('RGBA', (W, H), (0, 0, 0, 0)))
    if t < 3.44:
        on = eo(k(t, 0.0, 0.12))
        if t < 0.12:  # blackout -> light snap
            img = Image.blend(BASE.copy(), stage2(t, ICE, 1.0), on)
        e = eo(k(t, 0.12, 0.6))
        out = eio(k(t, 3.3, 0.2))
        place_product(img, PROD, 540, 1600 - out * 0, 1.0 + 0.04 * t / 3.4, on * (1 - out))
        if t >= 1.84:  # model title, bottom-left editorial
            p = eo(k(t, 1.84, 0.35))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.text((80, 1740), 'NIKE RUNNING', font=mono(46), fill=(200, 200, 210, int(255 * p * (1 - out))))
            d.text((80, 1790), 'ZABUZA', font=font(120), fill=WHITE + (int(255 * p * (1 - out)),))
            img.alpha_composite(lay)
    # S2 macro details
    for m in MACRO:
        if m[0] <= t < m[1] + 0.02:
            macro(img, t, m)
    # S3 Vinted
    if 6.1 <= t < 12.7:
        e = eback(k(t, 6.24, 0.55), 1.0)
        out = eio(k(t, 12.4, 0.3))
        sc = (0.78 + 0.08 * e) * (1.0 + 0.008 * (t - 6.24)) * (1 + 0.04 * math.sin(math.pi * k(t, 9.36, 0.35)))
        cy = 1200 + (1 - e) * 500 - out * 200
        cx = 540
        paste(img, CARD, cx, cy, sc, min(1, e * 1.5) * (1 - out))
        if out < 0.02:
            s = CS * sc
            ox = cx - CARD.width * sc / 2 + CPAD * sc
            oy = cy - CARD.height * sc / 2 + CPAD * sc
            x0, y0, x1, y1 = PRICE_BOX
            draw_ring_box(img, t, ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s, t0=8.24)
    # S4 comparison
    if 12.6 <= t < 16.3:
        compare(img, t)
    # S5 CTA
    if t >= 16.2:
        e = eback(k(t, 16.24, 0.55), 1.0)
        place_product(img, PROD, 420, 1380 + (1 - e) * 400 + math.sin(t * 1.4) * 6, 0.85, min(1, e * 1.4))
        comment_box(img, t)
        pointer(img, t, 17.84, ICE)
        pb = eback(k(t, 18.2, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1720, pb, min(1, pb))
    headline(img, t)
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
    def click():
        x = tt(0.04); return np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 120)
    def bleep(d=0.45):
        x = tt(d); e = np.minimum(1, np.minimum(x / 0.01, (d - x) / 0.01)); return np.sin(2 * np.pi * 1000 * x) * e
    add(0.12, impact(), 0.6); add(0.12, click(), 0.3)
    for m in MACRO: add(m[0] - 0.05, whoosh(0.35), 0.18)
    add(6.1, whoosh(0.5), 0.3)
    add(8.24, click(), 0.2)
    add(11.83, bleep(), 0.26)
    add(12.5, whoosh(0.5), 0.3)
    add(13.493, impact(), 0.35)
    add(16.15, whoosh(0.45), 0.25)
    add(17.84, click(), 0.2)
    return out


def main():
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_zab2.jpg'); sh.save(p); print('preview', p); return
    out = os.environ.get('OUT', os.path.join(SCR, 'zab2.mp4'))
    wav = os.path.join(SCR, 'zab2_sfx.wav')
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
