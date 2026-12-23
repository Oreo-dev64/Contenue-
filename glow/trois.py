"""Video 38 (~30 s): 'Stop. 3 facons de s'habiller' - glow + pixel + real footage, comment CTA."""
import math, os, random, sys
from PIL import ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo8')
NAME = 'trois'
DUR = 30.0
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['red', 'blue', 'gold', 'purple', 'green'])
HL = {'STOP.': RED, 'NIKE,': YEL, 'MAGASIN.': BLU, 'VRAI...': GRN, 'MÊME.': RED, 'FLOCO.': RED, 'NIKE...': YEL,
      'LAVAGE.': RED, 'DESTOCKAGE.': GRN, 'INVENDUS': YEL, 'LOTS.': YEL, 'PIÈCES.': GRN, 'ÉTIQUETTES.': GRN,
      'RAYONS.': GRN, 'DIFFÉRENCE ?': YEL, 'PERSONNE': RED, 'COMMENTAIRE.': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

O1, O2, O3 = 4.8, 8.72, 13.76
DIFF, WHISP, CTA = 21.16, 23.54, 26.24
FC = fake_card(460)
CLONE = PX.char_img('moi', 'idle', 7)
FLOCO = PX.char_img('floco', 'idle', 14)
CUTS3 = [(15.52, 'v2lot', 40, 'LES INVENDUS DES MAGASINS'), (17.6, 'v8c', 30, 'MÊMES PIÈCES'),
         (18.6, 'v6vest', 30, 'MÊMES ÉTIQUETTES'), (19.84, 'v8b', 20, 'MÊMES RAYONS')]


def faded(c, k):
    rgb = ImageEnhance.Color(c.convert('RGB')).enhance(1 - 0.9 * k)
    rgb = Image.blend(rgb, Image.new('RGB', c.size, (210, 200, 180)), 0.5 * k)
    out = rgb.convert('RGBA'); out.putalpha(c.getchannel('A'))
    return out


def stop_sign(img, cx, cy, r, scale):
    if scale <= 0: return
    r = int(r * scale)
    c = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    pts = [(r + 10 + r * math.cos(math.pi / 8 + i * math.pi / 4), r + 10 + r * math.sin(math.pi / 8 + i * math.pi / 4))
           for i in range(8)]
    d.polygon(pts, fill=WHT)
    pts2 = [(r + 10 + (r - 16) * math.cos(math.pi / 8 + i * math.pi / 4),
             r + 10 + (r - 16) * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    d.polygon(pts2, fill=(220, 30, 45))
    f = font(int(r * 0.62))
    w = d.textlength('STOP', font=f)
    d.text((r + 10 - w / 2, r + 10 - r * 0.42), 'STOP', font=f, fill=WHT)
    paste(img, c, cx, cy)


def num(img, t, n, t0, col):
    tag(img, n, 140, 640, 90, col, BLK if col != RED else WHT, scale=pop(t, t0, 0.2, 0.4))


def comment_box(img, t, t0):
    if t < t0: return
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    txt = 'team 3 sans hesiter'
    n = int(max(0, t - t0 - 0.2) * 15)
    d.text((60, 36), txt[:n] + ('|' if int(t * 3) % 2 == 0 else ''), font=font(62), fill=(20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=WHT)
    paste(img, c, 540, 1700, scale=pop(t, t0, 0.25, 0.15))


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < 3.2:
        img, d = G.frame('red', t)
        stop_sign(img, 540, 1050, 300, pop(t, 0.06, 0.15, 0.5))
        sh = PX.shake_amt(t, 0.08, 0.3, 22)
        if t >= 1.6:
            tag(img, 'TON PROCHAIN NIKE', 540, 1480, 70, YEL, BLK, scale=pop(t, 1.6), angle=-3)
        if t >= 2.48:
            tag(img, 'ÉCOUTE ÇA', 540, 1630, 60, WHT, BLK, scale=pop(t, 2.48), angle=3)
        glowc = RED
    elif t < O1:
        img, d = G.frame('purple', t)
        big(img, '3 FAÇONS', 540, 820, 170, WHT, YEL, scale=pop(t, 3.44, 0.2, 0.4), angle=-3)
        for i, (n, col) in enumerate((('1', BLU), ('2', RED), ('3', GRN))):
            tag(img, n, 240 + i * 300, 1250, 150, col, WHT, scale=pop(t, 3.7 + i * 0.18, 0.2, 0.5))
        glowc = YEL
    elif t < O2:
        img, d = G.frame('blue', t)
        num(img, t, '1', O1, BLU)
        # shop facade
        d.rectangle([140, 760, 940, 880], fill=(30, 60, 140), outline=WHT, width=6)
        for i in range(8):
            d.polygon([(140 + i * 100, 880), (240 + i * 100, 880), (190 + i * 100, 950)],
                      fill=WHT if i % 2 == 0 else (60, 110, 220))
        f = font(80); w = ImageDraw.Draw(img).textlength('MAGASIN', font=f)
        ImageDraw.Draw(img).text((540 - w / 2, 772), 'MAGASIN', font=f, fill=WHT)
        if t < 7.24:
            paste(img, card_c('v8_17.jpg', 420), 540, 1300, scale=pop(t, 5.52, 0.2), angle=-3)
            if t >= 6.44:
                tag(img, 'DU VRAI', 540, 1650, 70, GRN, BLK, scale=pop(t, 6.44), angle=3)
        else:
            # everybody wears the same thing
            for r in range(3):
                for c in range(5):
                    s0 = 7.24 + (r * 5 + c) * 0.03
                    paste(img, CLONE, 150 + c * 195, 1040 + r * 260 + int(math.sin(t * 5 + c) * 6),
                          scale=pop(t, s0, 0.15))
            tag(img, 'TOUT LE MONDE A LE MÊME', 540, 1800, 56, RED, WHT, scale=pop(t, 7.6), angle=-2)
        glowc = BLU
    elif t < O3:
        img, d = G.frame('red', t)
        num(img, t, '2', O2, RED)
        tag(img, 'FLOCO', 540, 760, 80, RED, WHT, scale=pop(t, 9.44, 0.2, 0.4), angle=-3)
        if t < 11.56:
            paste(img, FC, 540, 1250, scale=pop(t, 9.44, 0.2), angle=-3)
            if t >= 10.92:
                tag(img, 'NIKE ?', 760, 1560, 70, YEL, BLK, scale=pop(t, 10.92), angle=6)
        elif t < 12.21:
            ang = (t - 11.56) * 900
            for j in range(10):
                a = t * 7 + j * 0.628
                d.ellipse([540 + math.cos(a) * 330 - 20, 1250 + math.sin(a) * 330 - 20,
                           540 + math.cos(a) * 330 + 20, 1250 + math.sin(a) * 330 + 20], outline=(170, 220, 255), width=6)
            paste(img, FC, 540, 1250, scale=0.85, angle=ang)
            tag(img, '1ER LAVAGE', 540, 1650, 66, (120, 200, 255), BLK, scale=pop(t, 11.84))
        else:
            k = min(1.0, (t - 12.21) / 0.5)
            paste(img, faded(FC, k), 380, 1250, scale=0.8, angle=-4)
            paste(img, FLOCO, 810, 1500, scale=pop(t, 12.8, 0.2))
            tag(img, 'DÉTEINT', 380, 1650, 66, (180, 180, 180), BLK, scale=pop(t, 12.3), angle=-4)
            if t >= 12.8:
                tag(img, '...', 810, 1060, 80, WHT, BLK, scale=pop(t, 12.8))
        glowc = RED
    elif t < DIFF:
        if t < 15.52:
            img, d = G.frame('gold', t)
            big(img, 'DESTOCKAGE', 540, 1150, 170, WHT, GRN, scale=pop(t, 14.56, 0.2, 0.4), angle=-3)
            paste(img, PX.box(12), 540, 1480, scale=pop(t, 14.0, 0.2))
        else:
            img = Image.new('RGBA', (W, H))
            s0, cl, st, lab = [c for c in CUTS3 if t >= c[0]][-1]
            fullscreen(img, clip(cl, t, s0, start=st), zoom=1.06 + 0.05 * (t - s0))
            d = ImageDraw.Draw(img, 'RGBA')
            shade_top_bottom(img)
            tag(img, lab, 540, 1560, 60, GRN if s0 > 16 else YEL, BLK, scale=pop(t, s0 + 0.05, 0.2, 0.4),
                angle=[-3, 3, -2, 2][CUTS3.index((s0, cl, st, lab))])
            if 17.04 <= t < 17.6:
                big(img, 'EN LOTS', 540, 1150, 170, WHT, YEL, scale=pop(t, 17.04, 0.15, 0.4), angle=-4)
        num(img, t, '3', O3, GRN)
        glowc = GRN
    elif t < WHISP:
        img, d = G.frame('purple', t)
        random.seed(3)
        lit = 12
        for i in range(25):
            r, c = divmod(i, 5)
            x, y = 160 + c * 190, 900 + r * 190
            col = (255, 214, 64) if (i == lit and t >= 22.56) else (80, 80, 95)
            d.ellipse([x - 55, y - 55, x + 55, y + 55], fill=col)
            d.ellipse([x - 30, y + 70, x + 30, y + 100], fill=col)
        if t < 22.24:
            big(img, 'LA DIFFÉRENCE ?', 540, 700, 130, WHT, YEL, scale=pop(t, 21.28, 0.2, 0.4))
        else:
            tag(img, 'PRESQUE PERSONNE CONNAÎT', 540, 700, 62, RED, WHT, scale=pop(t, 22.24), angle=-3)
        glowc = YEL
    elif t < CTA:
        img = Image.new('RGBA', (W, H))
        fr = clip('v8c', t, WHISP, start=120).filter(ImageFilter.GaussianBlur(5))
        fullscreen(img, fr, zoom=1.15, dim=0.6)
        big(img, 'CHUT...', 540, 1050, 220, WHT, RED, scale=pop(t, 23.72, 0.3, 0.2))
        tag(img, 'QUE ÇA RESTE ENTRE NOUS', 540, 1350, 60, RED, WHT, scale=pop(t, 24.8), angle=-4)
        glowc = RED
    else:
        img, d = G.frame('green', t)
        items = [(FC, '1', BLU, card_c('v8_17.jpg', 300)), (None, '2', RED, None), (None, '3', GRN, None)]
        cards = [card_c('v8_17.jpg', 290), faded(fake_card(290), 0.7), card_c('v6_4.jpg', 290)]
        sel = None
        if 27.12 <= t < 27.56: sel = 0
        elif 27.56 <= t < 27.96: sel = 1
        elif t >= 27.96: sel = 2
        for i in range(3):
            s = pop(t, CTA + i * 0.1, 0.2) * (1.12 if sel == i else 0.95)
            paste(img, cards[i], 200 + i * 340, 1130, scale=s, angle=[-4, 2, 5][i])
            tag(img, str(i + 1), 200 + i * 340, 820, 90, [BLU, RED, GRN][i], WHT, scale=s)
        tag(img, 'TEAM 1, 2 OU 3 ?', 540, 1460, 72, YEL, BLK, scale=pop(t, 26.92, 0.2, 0.4), angle=-3)
        comment_box(img, t, 28.5)
        glowc = GRN

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (3.2, O1, O2, O3, 15.52, 17.6, 18.6, 19.84, DIFF, CTA):
        flash(img, t, s_, dur=0.1)
    flash(img, t, 0.06, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.06, 'slam'); ev(0.08, 'hit'); ev(1.6, 'pop'); ev(2.48, 'pop'); ev(3.2, 'whoosh'); ev(3.44, 'slam')
    for i in range(3): ev(3.7 + i * 0.18, 'blip', pitch=0.8 + i * 0.25)
    ev(O1, 'whoosh'); ev(O1 + 0.02, 'menu'); ev(5.52, 'pop'); ev(6.44, 'sparkle')
    for i in range(15): ev(7.24 + i * 0.03, 'tick')
    ev(7.6, 'blip', pitch=0.6)
    ev(O2, 'whoosh'); ev(O2 + 0.02, 'menu'); ev(9.44, 'pop'); ev(10.92, 'pop'); ev(11.56, 'drain'); ev(12.3, 'blip', pitch=0.5)
    ev(12.8, 'fall')
    ev(O3, 'whoosh'); ev(O3 + 0.02, 'menu'); ev(14.0, 'pop'); ev(14.56, 'crit'); ev(14.6, 'sparkle')
    for s_, *_ in CUTS3: ev(s_ - 0.05, 'whoosh'); ev(s_ + 0.05, 'pop')
    ev(17.04, 'slam')
    ev(DIFF, 'whoosh'); ev(21.28, 'slam')
    for i in range(10): ev(21.4 + i * 0.08, 'tick')
    ev(22.56, 'sparkle'); ev(WHISP, 'drain'); ev(23.72, 'thud'); ev(24.8, 'pop')
    ev(CTA, 'sparkle'); ev(26.92, 'slam'); ev(27.12, 'blip', pitch=0.8); ev(27.56, 'blip', pitch=1.0)
    ev(27.96, 'blip', pitch=1.3); ev(28.5, 'menu')
    for i in range(18): ev(28.7 + i * 0.066, 'tick')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
