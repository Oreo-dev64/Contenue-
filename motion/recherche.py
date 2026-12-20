"""Video 86 (~10.4 s): a search bar. 'Tout le monde tape ça sur Vinted' -> the query 'nike running authentique pas
cher' types itself, results drop in with their real Vinted prices (Drive screenshots: Aeroswift 130 €, Tokyo
120 €, Zabuza 179,90 €, ensemble Running Division 280 €) tagged PLEIN POT; 'il est pas sur Vinted' -> results
struck and swept away; 'il est sur mon Discord' -> one green result card AUTHENTIQUE · DÉSTOCKAGE; CTA."""
from kit24 import *

NAME = 'recherche'
DUR = 10.4
WS = words(NAME)
T_TYPE0, T_TYPE1 = at(WS, 'NIKE') - 0.05, at(WS, 'CHER.') + 0.35
T_RES = at(WS, 'ET')
T_POT = at(WS, 'PLEIN')
T_BON = at(WS, 'LE', 5.5)
T_NOT = at(WS, 'VINTED.', 7.0)
T_DISC = at(WS, 'IL', 8.0)
T_CTA = at(WS, 'LE', 9.0)
QUERY = 'nike running authentique pas cher'
HL = [(a, w) for a, w in WS if a < T_TYPE0 or a >= T_BON]
BREAKS = [0.0, T_TYPE0, T_BON, T_DISC, T_CTA]
ACC = {'VINTED.': RED, 'DISCORD.': GREEN, 'BIO.': GREEN, 'BON': GREEN, 'RÉSULTAT,': GREEN}

BAR_Y = 620
RESULTS = [('aero', 'Nike Aeroswift', '130 €'), ('tokyo', 'Nike Running Tokyo', '120 €'),
           ('zab', 'Ensemble Zabuza', '179,90 €'), ('rd_pants', 'Ensemble Division', '280 €')]
ROW_H, ROW_W = 200, 900
F_Q = font(48, 'InterDisplay-SemiBold') if True else None


@functools.lru_cache(None)
def row(i):
    key, name, price = RESULTS[i]
    im = Image.new('RGBA', (ROW_W, ROW_H - 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, ROW_W - 1, ROW_H - 21], 28, fill=(24, 24, 30, 240), outline=(255, 255, 255, 40), width=2)
    th = cut(key); th = th.resize((round(th.width * 150 / th.height), 150), Image.LANCZOS)
    if th.width > 150: th = th.resize((150, round(th.height * 150 / th.width)), Image.LANCZOS)
    im.alpha_composite(th, (30 + (150 - th.width) // 2, 15 + (150 - th.height) // 2))
    d.text((210, 48), name, font=font(42, 'InterDisplay-Bold'), fill=WHITE)
    d.text((210, 104), 'Neuf · Nike', font=font(32, 'InterDisplay-Medium'), fill=(150, 150, 160))
    tag = pill(price, 44, RED, WHITE)
    im.alpha_composite(tag, (ROW_W - tag.width - 24, (ROW_H - 20 - tag.height) // 2))
    return im


@functools.lru_cache(None)
def good_card():
    w, h = 900, 520
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(14, 30, 20, 250), outline=GREEN + (255,), width=6)
    x = 40
    for key, hh in (('aero', 330), ('tokyo', 330), ('berlin', 330)):
        th = cut(key); th = th.resize((round(th.width * hh / th.height), hh), Image.LANCZOS)
        if th.width > 250: th = th.resize((250, round(th.height * 250 / th.width)), Image.LANCZOS)
        im.alpha_composite(th, (x + (260 - th.width) // 2, 40 + (330 - th.height) // 2)); x += 280
    d.text((w / 2, 420), 'DISCORD · MON FOURNISSEUR', font=font(46, 'InterDisplay-Black'), fill=GREEN, anchor='mm')
    d.text((w / 2, 474), 'Nike authentique · déstockage', font=font(34, 'InterDisplay-SemiBold'), fill=WHITE, anchor='mm')
    return im


P_POT = pill('PLEIN POT', 60, RED, WHITE)
P_TOP = pill('MEILLEUR RÉSULTAT', 46, GREEN, INK, check=True)


def search_bar(img, t, a):
    w, h = 940, 130
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0 = (W - w) / 2, BAR_Y - h / 2
    col = GREEN if t >= T_DISC else WHITE
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], h / 2, fill=(22, 22, 28, int(245 * a)), outline=col + (int(200 * a),), width=4)
    # magnifier
    cx, cy = x0 + 70, BAR_Y
    d.ellipse([cx - 22, cy - 26, cx + 18, cy + 14], outline=(200, 200, 210, int(255 * a)), width=6)
    d.line([(cx + 12, cy + 8), (cx + 30, cy + 28)], fill=(200, 200, 210, int(255 * a)), width=7)
    n = int(len(QUERY) * k(t, T_TYPE0, T_TYPE1 - T_TYPE0 - 0.3))
    txt = QUERY[:n]
    f = font(46, 'InterDisplay-SemiBold')
    if not txt and t < T_TYPE0:
        d.text((x0 + 120, BAR_Y), 'Rechercher', font=f, fill=(110, 110, 120, int(255 * a)), anchor='lm')
    d.text((x0 + 120, BAR_Y), txt, font=f, fill=WHITE + (int(255 * a),), anchor='lm')
    if int(t * 2.5) % 2 == 0 and t < T_RES + 0.5:
        cxr = x0 + 124 + f.getlength(txt)
        d.rectangle([cxr, BAR_Y - 30, cxr + 4, BAR_Y + 30], fill=GREEN + (int(255 * a),))
    img.alpha_composite(lay)


def render(t):
    col = GREEN if t >= T_DISC else (RED if t >= T_POT else (60, 60, 70))
    img = stage2(t, col, 0.6)
    p = eo(k(t, 0.1, 0.4))
    search_bar(img, t, p)
    # results
    if T_RES <= t < T_DISC + 0.4:
        for i in range(4):
            t0 = T_RES + 0.12 * i
            q = eo(k(t, t0, 0.35))
            sweep = eio(k(t, T_NOT + 0.25 + 0.06 * i, 0.35))
            y = BAR_Y + 190 + i * ROW_H + 60 * (1 - q)
            paste(img, row(i), 540 - 1100 * sweep, y, 1, q * (1 - sweep))
            if t >= T_NOT - 0.15 and sweep < 1:
                strike(img, 540 - 1100 * sweep, y, 860, k(t, T_NOT - 0.15 + 0.05 * i, 0.25), RED, 10)
        pop_in(img, P_POT, t, T_POT, 540, BAR_Y + 190 + 4 * ROW_H + 20, rot=-4, s=2.0, t_out=T_NOT + 0.2)
    if t >= T_DISC:
        q = eback(k(t, T_DISC, 0.45), 1.5)
        paste(img, good_card(), 540, 1100 + 120 * (1 - min(1, q)), min(1, q), min(1, q * 2))
        pop_in(img, P_TOP, t, T_DISC + 0.2, 540, 1100 - 260, s=1.8)
    headline(img, t, HL, BREAKS, ACC, y_top=330)
    cta(img, t, T_CTA, GREEN, y=1600)
    cues = [T_TYPE0, T_RES, T_POT, T_NOT, T_DISC, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    keys = [T_TYPE0 + (T_TYPE1 - T_TYPE0 - 0.3) * j / len(QUERY) for j in range(0, len(QUERY), 2)]
    return light_sfx(DUR, impacts=[T_DISC], whooshes=[T_RES, T_NOT + 0.25, T_CTA], ticks=keys, pops=[T_POT])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
