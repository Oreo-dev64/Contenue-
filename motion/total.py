"""Video 80 (~17.0 s): 'COMBIEN T'AURAIS PAYÉ ÇA SUR VINTED ?!' - one delivery photo of six running pants; numbered
markers pop on each pair, turn into red '70 €' Vinted tags, a receipt adds up 6 x 70 € = 420 €; 'chez mon
fournisseur ?' each tag flips to a green '-30 €', the 420 € is struck and an ÉCONOMIE line counts up to -180 €.
Tags become green checks (AUTHENTIQUES, DÉSTOCKAGE), GROS FLOCO stamp, Discord en bio.
Only Vinted prices and the saving are shown, never the supplier price itself."""
from kit22 import *
from vo22 import TOTAL as WORDS

DUR = 17.0
VO = os.path.join(VO22, 'total2.mp3')
BREAKS = [0.08, 2.64, 3.92, 5.227, 6.72, 7.813, 9.4, 11.2, 13.88, 15.72]
AC = {'COMBIEN': RED, 'VINTED ?!': RED, 'SIX': GOLD, '70': RED, '420': RED, 'EUROS.': RED,
      'FOURNISSEUR ?': GREEN, '30': GREEN, 'MOINS': GREEN, '180': GREEN, 'EUROS': GREEN, "D'ÉCONOMISÉS.": GREEN,
      'MÊMES': GREEN, 'AUTHENTIQUES,': GREEN, 'DÉSTOCKAGE.': GREEN, 'GROS': RED, 'FLOCO.': RED, 'DISCORD': GREEN,
      'BIO.': GREEN}
N = '8389'
PANTS = [(420, 470), (120, 720), (640, 520), (850, 640), (450, 900), (330, 1480)]
TAG70 = pill('70 €', 46, RED, WHITE)
TAG30 = pill('−30 €', 46, GREEN, INK)
CHK = {}
QMARK = glow_num('??? €', 170, RED)
P_AUTH = pill('AUTHENTIQUES', 66, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)
P_SAVE = pill('−30 € PAR PANTALON', 56, GREEN, INK)
ST = stamp('GROS FLOCO', 120, RED)
REC = card(860, 560, glow_col=RED, glow=0.35)
REC_G = card(860, 560, glow_col=GREEN, glow=0.4)
T_NUM, T_TAG, T_30, T_OK = 2.7, 3.92, 7.85, 11.25


def disc(key, col, draw):
    if key not in CHK:
        im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([20, 20, 120, 120], fill=col + (255,)); draw(d)
        g = im.filter(ImageFilter.GaussianBlur(12)); out = Image.new('RGBA', im.size, (0, 0, 0, 0))
        out.alpha_composite(g); out.alpha_composite(im); CHK[key] = out
    return CHK[key]


def marker(i):
    return disc(i, GOLD, lambda d: d.text((70, 72), str(i + 1), font=font(60), fill=INK, anchor='mm'))


def okmark():
    return disc('ok', GREEN, lambda d: d.line([(46, 72), (64, 90), (96, 52)], fill=INK + (255,), width=12, joint='curve'))


def photo_layer(img, t):
    p = eback(k(t, 0.2, 0.45), 1.4)
    mv = eio(k(t, 5.227, 0.5))
    cx, cy = 540, lerp(1080, 860, mv)
    sc = min(1, p) * lerp(1.0, 0.6, mv) * (1 + 0.01 * math.sin(t * 2))
    paste(img, pcard(N, 720, GREEN if t >= T_30 else RED, 0.55), cx, cy, sc, min(1, p * 2))
    s = 720 / 1080 * sc
    tag_sc = max(0.58, sc)
    for i, (x, y) in enumerate(PANTS):
        px, py = cx + (x - 540) * s, cy + (y - 960) * s
        t_num, t_tag, t_30, t_ok = T_NUM + 0.17 * i, T_TAG + 0.08 * i, T_30 + 0.1 * i, T_OK + 0.07 * i
        if t >= t_ok:
            pop_in(img, okmark(), t, t_ok, px, py, sc=0.75, s=2.0)
        elif t >= t_30:
            pop_in(img, TAG30, t, t_30, px, py, sc=tag_sc, s=2.2)
        elif t >= t_tag:
            pop_in(img, TAG70, t, t_tag, px, py, sc=tag_sc, s=2.0)
        elif t >= t_num:
            pop_in(img, marker(i), t, t_num, px, py, s=2.2)
    if t < 2.64:
        a = eo(k(t, 0.9, 0.3)) * (1 - k(t, 2.45, 0.15))
        paste(img, QMARK, 540 + math.sin(t * 30) * 3, 1700, 1 + 0.04 * math.sin(t * 9), a)


def receipt(img, t):
    if t < 5.227 or t >= 11.5: return
    out = eio(k(t, 11.2, 0.3))
    p = eo(k(t, 5.227, 0.4))
    y = 1540 + 300 * (1 - p) + 120 * out
    paste(img, REC_G if t >= 9.4 else REC, 540, y, 1, p * (1 - out))
    if p < 0.5: return
    a = (1 - out) * min(1, (p - 0.5) * 2)
    fi = eo(k(t, 5.36, 0.3))
    paste(img, text('6  ×  70 €', 56, WHITE, 'InterDisplay-Bold'), 330, y - 210, 1, a * fi)
    paste(img, text('PRIX VINTED', 38, (255, 150, 150)), 760, y - 210, 1, a * fi)
    d = ImageDraw.Draw(img)
    d.line([(150, y - 150), (930, y - 150)], fill=(255, 255, 255, int(70 * a)), width=3)
    v = int(round(420 * eo(k(t, 5.6, 0.6))))
    dimk = eo(k(t, 8.0, 0.3))
    paste(img, text('TOTAL', 42, WHITE), 230, y - 60, 1, a * eo(k(t, 5.6, 0.2)))
    paste(img, glow_num(f'{v} €', 140, RED), 660, y - 60, 1, a * (1 - 0.55 * dimk) * eo(k(t, 5.6, 0.2)))
    strike(img, 660, y - 60, 400, eo(k(t, 8.0, 0.25)), RED, 14)
    if t >= 9.3:
        q = eo(k(t, 9.3, 0.3))
        sv = int(round(180 * eo(k(t, 9.4, 0.7))))
        paste(img, text('ÉCONOMIE', 42, GREEN), 250, y + 120, 1, a * q)
        pop_in(img, glow_num(f'−{sv} €', 170, GREEN), t, 9.4, 650, y + 120, s=1.8)


def render(t):
    img = stage2(t, RED if t < 6.72 else GREEN, 0.7)
    photo_layer(img, t)
    receipt(img, t)
    if t < 13.88:
        pop_in(img, P_AUTH, t, 12.12, 540, 1440, s=1.8, t_out=13.7)
        pop_in(img, P_DEST, t, 13.0, 540, 1590, s=1.8, t_out=13.7)
    if 15.04 <= t < 15.72:
        q = eback(k(t, 15.04, 0.25), 2.4)
        paste(img, ST, 540, 1450, 1.8 - 0.8 * min(1, q), min(1, q * 2), -8)
    if t >= 15.72:
        paste(img, ST, 540, 1450, 1.0, 1 - eo(k(t, 15.72, 0.25)), -8)
    headline(img, t, WORDS, BREAKS, AC, y_top=230)
    cta(img, t, 15.72, GREEN, extra=(P_SAVE,))
    flashes(img, t, [3.92, 5.6, 7.813, 9.4], WHITE, 0.2)
    flashes(img, t, [15.06], RED, 0.25)
    cues = [0.08, 2.64, 3.92, 5.227, 5.6, 7.813, 9.4, 11.2, 12.12, 13.0, 15.04, 15.72]
    img = zoom(img, punch(t, cues, 0.03))
    if 15.04 <= t < 15.4:
        img = img.transform((W, H), Image.AFFINE, (1, 0, math.sin(t * 90) * 14 * (15.4 - t) / 0.36, 0, 1, 0),
                            Image.BILINEAR)
    return finish(img, t)


def sfx():
    return light_sfx(DUR, impacts=[0.2, 5.6, 8.0, 15.04], whooshes=[2.64, 5.227, 6.72, 11.2, 15.72],
                     ticks=[T_NUM + 0.17 * i for i in range(6)] + [T_TAG + 0.08 * i for i in range(6)]
                     + [T_30 + 0.1 * i for i in range(6)] + [9.4 + 0.08 * i for i in range(9)],
                     pops=[12.12, 13.0, 15.8])


if __name__ == '__main__':
    run('total', render, sfx, VO, DUR)
