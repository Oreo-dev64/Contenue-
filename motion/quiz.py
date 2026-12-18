"""Video 64 (~16.3 s): 'DEVINE COMBIEN LES GROS FLOCOS PAIENT ÇA SUR VINTED.' - game-show quiz on the Poumon set:
three answer cards A 60 / B 120 / C 250, a 3-2-1 ring timer, B lights up green (the real Vinted price), the supplier
answer is ÷3, comment prompt + Discord en bio."""
from kit20 import *
from vo20 import QUIZ as WORDS

DUR = 16.3
COL = PURPLE
POU = product('POUMON', 560, COL)
QM = glow_num('?', 260, COL)
BREAKS = [0.2, 3.12, 9.12, 11.253, 13.6, 15.24]
AC = {'COMBIEN': COL, 'FLOCOS': RED, 'VINTED.': RED, 'A :': COL, 'B :': COL, 'C :': COL, 'RÉPONSE': GREEN,
      '120': GREEN, 'BALLES !': GREEN, 'FOURNISSEUR :': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN,
      'CHER.': GREEN, 'COMMENTAIRE': COL, 'DISCORD': COL, 'BIO.': COL}
OPTS = [('A', '60 €', 3.12), ('B', '120 €', 4.84), ('C', '250 €', 6.36)]
ANS = 9.6
DIV3 = glow_num('÷3', 210, GREEN)
P_FOUR = pill('AUTHENTIQUE', 54, GREEN, INK, check=True)
P_COM = pill('A, B OU C ?', 90, COL, INK)
P_COM2 = pill('EN COMMENTAIRE', 54, WHITE, INK)
OY = [1290, 1470, 1650]


def opt_card(letter, price, state):
    """state: 0 neutral, 1 right, -1 wrong."""
    col = GREEN if state == 1 else (GREY if state == -1 else COL)
    im = card(760, 140, fill=(16, 14, 24), outline=col, oa=200 if state >= 0 else 80, r=70,
              glow_col=col if state == 1 else None, glow=0.6)
    d = ImageDraw.Draw(im); o = 70
    d.ellipse([o + 18, o + 18, o + 122, o + 122], fill=col + (255,))
    if state == 0: d.text((o + 70, o + 72), letter, font=font(62), fill=INK + (255,), anchor='mm')
    d.text((o + 420, o + 72), price, font=font(78), fill=(WHITE if state >= 0 else GREY) + (255,), anchor='mm')
    return im


CARDS = {(l, s): opt_card(l, p, s) for l, p, _ in OPTS for s in (0, 1, -1)}


def timer(img, t):
    if not (7.3 <= t < 9.2): return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy, r = 880, 760, 92
    p = k(t, 7.4, 1.65)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 50, 80, 255), width=16)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * (1 - p), fill=COL + (255,), width=16)
    n = max(1, 3 - int((t - 7.4) / 0.55))
    d.text((cx, cy + 4), str(n), font=font(110), fill=WHITE + (255,), anchor='mm')
    g = lay.filter(ImageFilter.GaussianBlur(12)); img.alpha_composite(g); img.alpha_composite(lay)


def render(t):
    img = stage2(t, GREEN if t >= ANS else COL, 0.7)
    # product: big in hook, then up top while cards show
    up = eio(k(t, 2.7, 0.5)); out = eio(k(t, 13.4, 0.4))
    if t < 13.8:
        p = eback(k(t, 0, 0.45), 1.2)
        mid = eio(k(t, 11.1, 0.4))
        place_product(img, POU, 540 - 170 * up + 30 * mid, 1500 - 380 * up + 400 * mid, (1.05 - 0.4 * up) * (0.85 + 0.15 * p), min(1, p) * (1 - out))
        pop_in(img, QM, t, 0.5, 830 - 0 * up, 900 - 120 * up, 0.9 - 0.3 * up, t_out=7.1, rot=-8)
    timer(img, t)
    # option cards
    for i, (l, pr, t0) in enumerate(OPTS):
        if t < t0 or t >= 11.4: continue
        st = 0 if t < ANS else (1 if l == 'B' else -1)
        sh = math.sin((t - 7.4) * 40) * 6 if 7.4 <= t < 9.1 else 0
        sc = 1.0 + (0.08 * eback(k(t, ANS, 0.35), 2) if st == 1 else 0)
        slide_in(img, CARDS[(l, st)], t, t0, 540 + sh, OY[i], frm=(-900, 0), sc=sc, t_out=11.1, to=(0, 600))
        if st == -1: xmark(img, 230, OY[i], 34, eo(k(t, ANS + 0.1, 0.25)), RED, 14)
    if t >= ANS and t < 11.4:
        check(img, 230, OY[1], 40, eo(k(t, ANS, 0.25)), INK, 14)
    # supplier ÷3
    if 11.25 <= t < 13.8:
        pop_in(img, P_FOUR, t, 11.3, 540, 1700, t_out=13.4)
        pop_in(img, DIV3, t, 12.35, 800, 1150, t_out=13.4, rot=-8, s=2.2)
    # comment prompt + CTA
    if t >= 13.6:
        pop_in(img, P_COM, t, 13.65, 540, 900, t_out=15.1)
        pop_in(img, P_COM2, t, 13.9, 540, 1060, t_out=15.1)
    cta(img, t, 15.24, COL, extra=(P_FOUR,))
    headline(img, t, WORDS, BREAKS, AC)
    flashes(img, t, [ANS], GREEN, 0.4)
    cues = [0.0, 3.12, 4.84, 6.36, ANS, 12.35, 15.24]
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.0, ANS], whooshes=[3.12, 4.84, 6.36, 11.1],
                     ticks=[7.4, 7.95, 8.5], pops=[0.5, 11.3, 12.35, 13.65, 15.3])


if __name__ == '__main__':
    run('quiz', render, sfx, vo('quiz'), DUR)
