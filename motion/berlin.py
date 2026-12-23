"""Video 51 (~21 s): Nike Berlin - dark 'airport departures board' concept. A split-flap board flaps to
'BERLIN 250 €' on the screamed hook, macro pans on the print and the orange swoosh, Vinted card, 'BANDE DE GROS
FLOCOS', then the board re-flaps: destination MON FOURNISSEUR, prix ÷3, authentique, déstockage, embarquement
immédiat -> porte : DISCORD EN BIO."""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import (stage2, rimlit, vin_card, glow_num, pointer, place_product, headline, VIGN, GRAIN, SCR, RED, WHITE,
                  PILL_AUTH, PILL_DEST)
from division import (W, H, FPS, SR, INK, font, clamp, eo, eio, eback, k, paste, draw_ring_box, pill, rounded)

ORG = (255, 140, 40)
AMB = (255, 196, 70)
DUR = 21.0
VO = os.path.join(SCR, 'dl_vo16', 'berlin.mp3')
D = os.path.join(SCR, 'berlin')
CUT = Image.open(os.path.join(D, 'cut.png')).convert('RGBA')
PROD = rimlit(CUT, 1000, ORG)
PROD_S = rimlit(CUT, 620, ORG)
CARD, CPAD, CS = vin_card(os.path.join(D, 'vinted.png'), (0, 535, 1170, 2040))
PRICE_BOX = (70, 1335, 600, 1470)
PILL_BIO = pill('DISCORD EN BIO', 54, ORG, INK)

WORDS = [(0.16, 'DEUX'), (0.4, 'CENT'), (0.64, 'CINQUANTE'), (1.04, 'BALLES ?!'),
         (2.187, 'NON'), (2.28, 'MAIS'), (2.44, "T'ES"), (2.72, 'SÉRIEUX'), (3.12, 'LÀ ?!'),
         (3.68, 'LE'), (3.84, 'JOGGING'), (4.24, 'NIKE'), (4.68, 'BERLIN.'),
         (5.2, "L'IMPRIMÉ..."), (6.0, 'LE'), (6.16, 'GROS'), (6.48, 'SWOOSH'), (6.8, 'ORANGE...'),
         (7.6, 'SUR'), (7.84, 'VINTED,'), (8.48, "Y'A"), (8.64, 'DES'), (8.8, 'ESPÈCES'), (9.12, 'DE'), (9.28, 'GROS'),
         (9.6, 'FILS'), (9.84, 'DE'), (10.0, '#BIP'), (10.377, 'QUI'), (10.427, "L'ACHÈTENT"), (10.92, '250'),
         (11.68, 'EUROS !'), (12.373, 'BANDE'), (12.64, 'DE'), (12.76, 'GROS'), (13.04, 'FLOCOS !'),
         (13.92, 'MON'), (14.08, 'FOURNISSEUR ?'), (14.907, 'TROIS'), (15.12, 'FOIS'), (15.28, 'MOINS'), (15.68, 'CHER.'),
         (16.08, 'AUTHENTIQUE.'), (16.72, 'EN'), (16.88, 'DÉSTOCKAGE.'), (17.76, 'EMBARQUEMENT'), (18.4, 'IMMÉDIAT...'),
         (19.2, 'LE'), (19.36, 'DISCORD'), (19.76, 'EST'), (19.92, 'EN'), (20.12, 'BIO.')]
BREAKS = [0.16, 2.187, 3.68, 5.2, 6.0, 7.6, 8.48, 9.6, 10.377, 12.373, 13.92, 14.907, 16.08, 16.72, 17.76, 19.2]
ACC = {'CINQUANTE': ORG, 'BALLES ?!': ORG, 'SÉRIEUX': ORG, 'BERLIN.': ORG, 'SWOOSH': ORG, 'ORANGE...': ORG,
       'VINTED,': RED, '#BIP': RED, '250': RED, 'EUROS !': RED, 'FLOCOS !': ORG, 'FOURNISSEUR ?': AMB, 'CHER.': AMB,
       'AUTHENTIQUE.': AMB, 'DÉSTOCKAGE.': AMB, 'EMBARQUEMENT': AMB, 'DISCORD': ORG, 'BIO.': ORG}

# ---------- split-flap board ----------
CH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789€÷'
CELL_W, CELL_H, GAP = 50, 76, 6
FL = font(56)
_cell_cache = {}


def cell(ch, col):
    key = (ch, col)
    if key not in _cell_cache:
        im = Image.new('RGBA', (CELL_W, CELL_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, CELL_W - 1, CELL_H - 1], 7, fill=(26, 26, 30, 255))
        d.rounded_rectangle([0, 0, CELL_W - 1, CELL_H // 2], 7, fill=(32, 32, 37, 255))
        if ch.strip():
            d.text((CELL_W / 2, CELL_H / 2 + 2), ch, font=FL, fill=col + (255,), anchor='mm')
        d.line([(0, CELL_H // 2), (CELL_W, CELL_H // 2)], fill=(0, 0, 0, 255), width=3)
        _cell_cache[key] = im
    return _cell_cache[key]


def flap_row(img, t, t0, text, x, y, col=WHITE, n=None, stagger=0.035, spin=0.32, a=1.0):
    """Flaps from random characters to `text`; each cell settles a bit after the previous one."""
    n = n or len(text)
    text = text.ljust(n)
    for i, ch in enumerate(text):
        settle = t0 + spin + i * stagger
        if t < t0:
            c = ' '
        elif t < settle:
            r = random.Random(int(t * 30) * 131 + i * 7)
            c = r.choice(CH)
        else:
            c = ch
        im = cell(c, col if t >= settle else (150, 150, 160))
        if t0 <= t < settle:  # mid-flip squash
            ph = (t * 30) % 1
            hh = max(4, int(CELL_H * (0.55 + 0.45 * abs(math.cos(ph * math.pi)))))
            im = im.resize((CELL_W, hh))
        if a < 0.999:
            im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
        img.alpha_composite(im, (int(x + i * (CELL_W + GAP)), int(y + (CELL_H - im.height) / 2)))


def row_w(n):
    return n * (CELL_W + GAP) - GAP


def board_frame(img, x0, y0, x1, y1, title, a=1.0, col=AMB):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(8, 8, 10, int(240 * a)), outline=(60, 60, 66, int(255 * a)), width=3)
    d.text((x0 + 36, y0 + 28), title, font=font(40, 'InterDisplay-SemiBold'), fill=col + (int(255 * a),))
    d.line([(x0 + 30, y0 + 92), (x1 - 30, y0 + 92)], fill=(60, 60, 66, int(255 * a)), width=2)
    g = lay.filter(ImageFilter.GaussianBlur(24))
    img.alpha_composite(g); img.alpha_composite(lay)


def small(img, txt, x, y, a=1.0, col=(150, 150, 160)):
    d = ImageDraw.Draw(img)
    d.text((x, y), txt, font=font(28, 'InterDisplay-SemiBold'), fill=col + (int(255 * a),))


def macro(img, t, t0, box, cx, cy, size, label, a=1.0):
    """Rounded zoom window on a region of the cutout with a slow push-in."""
    p = eback(k(t, t0, 0.45), 1.2)
    z = 1 + 0.12 * k(t, t0, 1.2)
    x0, y0, x1, y1 = box
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    hw, hh = (x1 - x0) / 2 / z, (y1 - y0) / 2 / z
    reg = Image.new('RGBA', (int(2 * hw), int(2 * hh)), (14, 14, 16, 255))
    reg.alpha_composite(CUT.crop((int(mx - hw), int(my - hh), int(mx + hw), int(my + hh))).resize(reg.size))
    reg = rounded(reg.resize((size, int(size * hh / hw))).convert('RGBA'), 34)
    fr = Image.new('RGBA', (reg.width + 60, reg.height + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle([30, 30, 30 + reg.width, 30 + reg.height], 34, outline=ORG + (255,), width=5)
    fr = Image.alpha_composite(fr.filter(ImageFilter.GaussianBlur(14)), fr)
    fr.alpha_composite(reg, (30, 30))
    paste(img, fr, cx, cy, 0.85 + 0.15 * p, min(1, p * 1.6) * a)
    if p > 0.5:
        paste(img, pill(label, 40, ORG, INK), cx, cy + fr.height / 2 * (0.85 + 0.15 * p) + 10, 1, a * clamp((p - 0.5) * 2))


def render(t):
    col = ORG if t < 7.5 or t >= 13.9 else RED
    img = stage2(t, col, 0.8)
    # S1 hook board + product (0 - 3.68)
    if t < 3.8:
        out = eio(k(t, 3.6, 0.2))
        sh = math.sin(t * 60) * 12 * (1 - k(t, 2.7, 0.5)) if 2.6 <= t < 3.3 else 0
        z = 1 + 0.03 * t
        place_product(img, PROD, 540 + sh, 1890, 0.8 * z, 1 - out)
        n = 7
        a = (1 - out) * eo(k(t, 0.0, 0.15))
        tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        bx = (W - row_w(n)) / 2
        board_frame(tmp, bx - 40, 700, bx + row_w(n) + 40, 1020, 'DÉPARTS', 1.0)
        flap_row(tmp, t, 0.0, 'BERLIN', bx, 820, WHITE, n, spin=0.2)
        flap_row(tmp, t, 0.3, '250 €', bx, 920, ORG, n, spin=0.5, stagger=0.06)
        crop = tmp.crop((int(bx - 80), 660, int(bx + row_w(n) + 80), 1060))
        pz = 1.55 * (1 + 0.06 * math.sin(math.pi * k(t, 0.64, 0.4)))
        paste(img, crop, 540 + sh * 0.5, 775, pz, a)
        if 2.187 <= t < 3.68:
            p = eback(k(t, 2.44, 0.3), 2.0)
            paste(img, glow_num("T'ES SÉRIEUX ?!", 120, WHITE), 540 + sh, 1300, p, min(1, p * 2) * (1 - out), rot=-5)
    # S2 showcase (3.68 - 7.6)
    if 3.6 <= t < 7.7:
        e = eback(k(t, 3.68, 0.5), 1.0)
        out = eio(k(t, 7.5, 0.2))
        dim = 1 - 0.45 * k(t, 5.1, 0.3)
        place_product(img, PROD, 540, 1860 + (1 - e) * 250, 0.95, min(1, e * 1.4) * (1 - out) * dim)
        if t >= 5.2:
            a = (1 - out) * (1 - eo(k(t, 6.3, 0.2)))
            if a > 0.01:
                macro(img, t, 5.2, (520, 360, 1040, 820), 540, 1140, 760, "L'IMPRIMÉ", a)
        if t >= 6.4:
            macro(img, t, 6.4, (90, 1080, 600, 1440), 540, 1140, 800, 'SWOOSH ORANGE', 1 - out)
    # S3 Vinted (7.6 - 12.37)
    if 7.5 <= t < 12.5:
        e = eback(k(t, 7.6, 0.55), 1.0)
        out = eio(k(t, 12.3, 0.2))
        sc = (0.78 + 0.08 * e) * (1 + 0.04 * math.sin(math.pi * k(t, 10.92, 0.35)))
        cy = 1200 + (1 - e) * 500
        paste(img, CARD, 540, cy, sc, min(1, e * 1.5) * (1 - out))
        if out < 0.02 and e > 0.98:
            s = CS * sc
            ox = 540 - CARD.width * sc / 2 + CPAD * sc
            oy = cy - CARD.height * sc / 2 + CPAD * sc
            x0, y0, x1, y1 = PRICE_BOX
            draw_ring_box(img, t, ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s, t0=10.92)
    # S4 bande de gros flocos (12.37 - 13.92)
    if 12.3 <= t < 14.0:
        out = eio(k(t, 13.85, 0.15))
        place_product(img, PROD, 540, 1860, 0.9, 0.55 * (1 - out))
        p = eback(k(t, 12.37, 0.3), 2.2)
        sh = math.sin(t * 70) * 10 * (1 - k(t, 13.04, 0.5)) if t >= 13.04 else 0
        paste(img, glow_num('BANDE DE', 120, WHITE), 540 + sh, 900, p, min(1, p * 2) * (1 - out), rot=-4)
        if t >= 12.76:
            q = eback(k(t, 12.76, 0.3), 2.2)
            paste(img, glow_num('GROS FLOCOS', 150, ORG), 540 + sh, 1060, q, min(1, q * 2) * (1 - out), rot=-4)
    # S5 board re-flaps (13.92 - 21)
    if t >= 13.9:
        n = 15
        bx = (W - row_w(n)) / 2
        a = eo(k(t, 13.92, 0.25))
        cta = t >= 19.0
        y0 = 520 if not cta else 520 - 60 * eio(k(t, 19.0, 0.4))
        board_frame(img, bx - 40, y0, bx + row_w(n) + 40, y0 + 860, 'DÉPARTS  ·  DEPARTURES', a)
        rows = [(13.92, 'DESTINATION', 'MON FOURNISSEUR', WHITE), (14.907, 'PRIX', '÷3', AMB),
                (16.08, 'STATUT', 'AUTHENTIQUE', WHITE), (16.88, 'ORIGINE', 'DESTOCKAGE', WHITE),
                (17.76, 'EMBARQUEMENT', 'IMMEDIAT', ORG)]
        for i, (t0, lab, val, c) in enumerate(rows):
            ry = y0 + 130 + i * 140
            if t >= t0:
                small(img, lab, bx, ry, a)
                blink = 1.0
                if lab == 'EMBARQUEMENT' and t >= 18.4:
                    blink = 0.45 + 0.55 * (math.sin(t * 9) > -0.3)
                flap_row(img, t, t0 + 0.05, val, bx, ry + 38, c, n, a=a * blink)
        if t >= 19.2:
            ry = y0 + 130 + 5 * 140
            small(img, 'PORTE', bx, ry, 1, ORG)
            flap_row(img, t, 19.2, 'DISCORD EN BIO', bx, ry + 38, ORG, n)
        # small product + pills under the board
        if not cta:
            place_product(img, PROD_S, 540, 1900, 0.75, a * 0.9)
        if 16.08 <= t < 19.2:
            y = 1500
            tw = PILL_AUTH.width + PILL_DEST.width + 24
            pa = eback(k(t, 16.08, 0.4), 1.4)
            xa = 540 if t < 16.88 else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, 16.88, 0.3))
            fade = 1 - eio(k(t, 19.0, 0.2))
            paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * fade)
            if t >= 16.88:
                pd = eback(k(t, 16.88, 0.4), 1.4)
                paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * fade)
        if cta:
            e = eback(k(t, 19.05, 0.5), 1.0)
            place_product(img, PROD_S, 360, 1900 + (1 - e) * 300, 0.62, min(1, e * 1.4))
            pointer(img, t, 19.3, ORG)
            pb = eback(k(t, 19.6, 0.4), 1.4)
            paste(img, PILL_BIO, 640, 1640, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, ACC)
    img.alpha_composite(VIGN)
    img.alpha_composite(GRAIN[int(t * FPS) % 4])
    return img.convert('RGB')


def sfx():
    n = int(DUR * SR); out = np.zeros(n)
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    tt = lambda d: np.arange(int(d * SR)) / SR
    rng = np.random.default_rng(3)
    def whoosh(d=0.5):
        x = rng.standard_normal(int(d * SR)); y = np.convolve(x, np.ones(40) / 40, 'same')
        return y * np.sin(np.pi * np.linspace(0, 1, len(y))) ** 2 * 3
    def impact():
        x = tt(0.8); return np.sin(2 * np.pi * (48 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 5)
    def rattle(d=0.6):  # soft split-flap clatter
        s = np.zeros(int(d * SR))
        for j in range(int(d * 45)):
            i = int(rng.uniform(0, d - 0.01) * SR)
            c = rng.standard_normal(200) * np.exp(-np.arange(200) / 30)
            s[i:i + 200] += c
        return s * 0.5
    def bleep(d=0.4, f=1000):
        x = tt(d); e = np.minimum(1, np.minimum(x / 0.005, (d - x) / 0.005)); return np.sin(2 * np.pi * f * x) * e
    add(0.1, impact(), 0.55); add(0.05, rattle(0.9), 0.18)
    add(3.6, whoosh(0.45), 0.25)
    add(5.15, whoosh(0.35), 0.15); add(6.35, whoosh(0.35), 0.15)
    add(7.5, whoosh(0.45), 0.25)
    add(10.0, bleep(0.38), 0.26)
    add(12.37, impact(), 0.4)
    add(13.9, rattle(0.5), 0.15)
    for t0 in (14.907, 16.08, 16.88, 17.76, 19.2): add(t0, rattle(0.4), 0.12)
    # airport chime on 'embarquement'
    x = tt(1.2); ch = np.concatenate([np.sin(2 * np.pi * 784 * x[:SR // 3]) * np.exp(-x[:SR // 3] * 6),
                                      np.sin(2 * np.pi * 523 * x) * np.exp(-x * 4)])
    add(17.7, ch, 0.12)
    add(19.0, whoosh(0.45), 0.2)
    return out


def main():
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_berlin.jpg'); sh.save(p); print('preview', p); return
    out = os.environ.get('OUT', os.path.join(SCR, 'berlin.mp4'))
    wav = os.path.join(SCR, 'berlin_sfx.wav')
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
