"""Video 80 (~14.9 s): 'COMBIEN T'AURAIS PAYÉ ÇA SUR VINTED ?!' - one delivery photo of six running pants; numbered
markers pop on each pair, turn into red '70 €' Vinted tags, a receipt adds up 6 x 70 € = 420 €, then 'chez mon
fournisseur ?' a giant ÷3 strikes the total, the tags flip to green checks (AUTHENTIQUES, DÉSTOCKAGE), GROS FLOCO
stamp, Discord en bio. Only Vinted prices are shown - never the supplier price."""
from kit22 import *
from vo22 import TOTAL as WORDS

DUR = 14.9
VO = os.path.join(VO22, 'total.mp3')
BREAKS = [0.08, 2.4, 3.76, 5.72, 7.36, 8.507, 9.4, 11.96, 13.64]
AC = {'COMBIEN': RED, 'VINTED ?!': RED, 'SIX': GOLD, '70': RED, 'MINIMUM.': RED, '420': RED, 'EUROS.': RED,
      'FOURNISSEUR ?': GREEN, 'DIVISE': GREEN, 'PAR': GREEN, 'TROIS.': GREEN, 'MÊMES': GREEN, 'AUTHENTIQUES,': GREEN,
      'DÉSTOCKAGE.': GREEN, 'GROS': RED, 'FLOCO.': RED, 'DISCORD': GREEN, 'BIO.': GREEN}
N = '8389'
PANTS = [(420, 470), (120, 720), (640, 520), (850, 640), (450, 900), (330, 1480)]
TAG70 = pill('70 €', 46, RED, WHITE)
CHK = {}
DIV3 = glow_num('÷3', 330, GREEN)
QMARK = glow_num('??? €', 170, RED)
P_AUTH = pill('AUTHENTIQUES', 66, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)
P_3X = pill('3X MOINS CHER', 62, GREEN, INK)
ST = stamp('GROS FLOCO', 120, RED)
REC = card(860, 470, glow_col=RED, glow=0.35)


def marker(i, col):
    key = (i, col)
    if key not in CHK:
        im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([20, 20, 120, 120], fill=col + (255,))
        d.text((70, 72), str(i + 1), font=font(60), fill=INK, anchor='mm')
        g = im.filter(ImageFilter.GaussianBlur(12)); out = Image.new('RGBA', im.size, (0, 0, 0, 0))
        out.alpha_composite(g); out.alpha_composite(im); CHK[key] = out
    return CHK[key]


def okmark():
    if 'ok' not in CHK:
        im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([20, 20, 120, 120], fill=GREEN + (255,))
        d.line([(46, 72), (64, 90), (96, 52)], fill=INK + (255,), width=12, joint='curve')
        g = im.filter(ImageFilter.GaussianBlur(12)); out = Image.new('RGBA', im.size, (0, 0, 0, 0))
        out.alpha_composite(g); out.alpha_composite(im); CHK['ok'] = out
    return CHK['ok']


def photo_layer(img, t):
    p = eback(k(t, 0.2, 0.45), 1.4)
    mv = eio(k(t, 5.72, 0.5))
    cx, cy = 540, lerp(1080, 890, mv)
    sc = min(1, p) * lerp(1.0, 0.64, mv) * (1 + 0.01 * math.sin(t * 2))
    green = t >= 9.4
    paste(img, pcard(N, 720, GREEN if green else RED, 0.55), cx, cy, sc, min(1, p * 2))
    s = 720 / 1080 * sc
    for i, (x, y) in enumerate(PANTS):
        px, py = cx + (x - 540) * s, cy + (y - 960) * s
        t_num, t_tag, t_ok = 2.45 + 0.17 * i, 3.76 + 0.08 * i, 9.45 + 0.07 * i
        if t >= t_ok:
            pop_in(img, okmark(), t, t_ok, px, py, sc=0.9 * sc / 0.7 if sc < 0.95 else 0.9, s=2.0)
        elif t >= t_tag:
            pop_in(img, TAG70, t, t_tag, px, py, sc=max(0.75, sc), s=2.0)
        elif t >= t_num:
            pop_in(img, marker(i, GOLD), t, t_num, px, py, s=2.2)
    if t < 2.4:
        a = eo(k(t, 0.9, 0.3)) * (1 - k(t, 2.25, 0.15))
        paste(img, QMARK, 540 + math.sin(t * 30) * 3, 1700, 1 + 0.04 * math.sin(t * 9), a)


def receipt(img, t):
    if t < 5.72 or t >= 9.7: return
    out = eio(k(t, 9.4, 0.3))
    p = eo(k(t, 5.72, 0.4))
    y = 1570 + 300 * (1 - p) + 120 * out
    paste(img, REC, 540, y, 1, p * (1 - out))
    if p < 0.5: return
    a = (1 - out) * min(1, (p - 0.5) * 2)
    paste(img, text('6  ×  70 €', 58, WHITE, 'InterDisplay-Bold'), 330, y - 150, 1, a * eo(k(t, 5.84, 0.3)))
    paste(img, text('PRIX VINTED', 40, (255, 150, 150)), 760, y - 150, 1, a * eo(k(t, 5.84, 0.3)))
    d = ImageDraw.Draw(img)
    d.line([(150, y - 85), (930, y - 85)], fill=(255, 255, 255, int(70 * a)), width=3)
    v = int(round(420 * eo(k(t, 6.0, 0.8))))
    num = glow_num(f'{v} €', 190, RED)
    dimk = eo(k(t, 8.7, 0.3))
    paste(img, text('TOTAL', 44, WHITE), 230, y + 40, 1, a * eo(k(t, 6.0, 0.2)))
    paste(img, num, 650, y + 40, 1, a * (1 - 0.6 * dimk) * eo(k(t, 6.0, 0.2)))
    strike(img, 650, y + 40, 520, eo(k(t, 8.6, 0.25)), RED, 16)
    if t >= 8.507:
        q = eback(k(t, 8.507, 0.3), 2.2)
        paste(img, DIV3, 540, y - 40, 1.7 - 0.8 * min(1, q), min(1, q * 2) * (1 - out))


def render(t):
    img = stage2(t, RED if t < 7.36 else GREEN, 0.7)
    photo_layer(img, t)
    receipt(img, t)
    if t < 11.96:
        pop_in(img, P_AUTH, t, 10.32, 540, 1430, s=1.8, t_out=11.8)
        pop_in(img, P_DEST, t, 11.12, 540, 1580, s=1.8, t_out=11.8)
    if t >= 13.04 and t < 13.64:
        q = eback(k(t, 13.04, 0.25), 2.4)
        paste(img, ST, 540, 1450, 1.8 - 0.8 * min(1, q), min(1, q * 2), -8)
    if t >= 13.64:
        paste(img, ST, 540, 1450, 1.0, 1 - eo(k(t, 13.64, 0.25)), -8)
    headline(img, t, WORDS, BREAKS, AC, y_top=230)
    cta(img, t, 13.64, GREEN, extra=(P_3X,))
    flashes(img, t, [3.76, 6.32, 8.507, 13.04], WHITE, 0.2)
    flashes(img, t, [13.06], RED, 0.25)
    cues = [0.08, 2.4, 3.76, 5.72, 6.32, 8.507, 9.4, 10.32, 11.12, 13.04, 13.64]
    z = punch(t, cues, 0.03)
    img = zoom(img, z)
    if 13.04 <= t < 13.4:
        img = zoom(img, 1.0, 540 + math.sin(t * 90) * 14, 960 + math.cos(t * 80) * 10) if False else img.transform(
            (W, H), Image.AFFINE, (1, 0, math.sin(t * 90) * 14 * (13.4 - t) / 0.36, 0, 1, 0), Image.BILINEAR)
    return finish(img, t)


def sfx():
    return light_sfx(DUR, impacts=[0.2, 6.32, 8.507, 13.04], whooshes=[2.4, 5.72, 7.36, 9.4, 13.64],
                     ticks=[2.45 + 0.17 * i for i in range(6)] + [3.76 + 0.08 * i for i in range(6)] + [6.0 + 0.09 * i for i in range(9)],
                     pops=[10.32, 11.12, 13.72])


if __name__ == '__main__':
    run('total', render, sfx, VO, DUR)
