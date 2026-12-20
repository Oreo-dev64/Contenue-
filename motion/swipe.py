"""Video 91 (~12.9 s): 'SWIPE TON PROCHAIN FIT.' A stack of swipe cards: '1:1' and 'FLOCO' text cards are swiped
left (NON), the authentic Aeroswift, Tokyo and Berlin cards are swiped right (OUI). The three kept cards fan out,
DÉSTOCKAGE pill, Discord CTA."""
from kit24 import *

NAME = 'swipe'
DUR = 12.9
WS = words(NAME)
T_IN = [at(WS, 'DU'), at(WS, 'DU', 3.0), at(WS, 'UN'), at(WS, 'LE', 6.5), at(WS, 'LE', 8.0)]
T_OUT = [at(WS, 'NON.'), at(WS, 'NON.', 3.5), at(WS, 'OUI.'), at(WS, 'OUI.', 7.0), at(WS, 'OUI.', 8.5)]
RIGHT = [False, False, True, True, True]
T_END = at(WS, 'QUE')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BREAKS = [0.0] + T_IN + [T_END, T_CTA - 0.05]
ACC = {'FIT.': GREEN, 'NON.': RED, 'OUI.': GREEN, 'VRAI,': GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN,
       'BIO.': GREEN, '1:1 ?': RED, 'FLOCO ?': RED}
HL = WS
CW, CH = 700, 900
CY = 1010
PROD = [None, None, 'aero', 'tokyo', 'berlin']
TXT = ['1:1', 'FLOCO']


@functools.lru_cache(None)
def card(i):
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if PROD[i] is None:
        d.rounded_rectangle([0, 0, CW - 1, CH - 1], 48, fill=(30, 30, 36, 255), outline=(255, 255, 255, 50), width=4)
        f = font(250 if len(TXT[i]) < 4 else 170, 'InterDisplay-Black')
        d.text((CW / 2, CH / 2 - 40), TXT[i], font=f, fill=(225, 225, 232), anchor='mm')
        d.text((CW / 2, CH / 2 + 130), 'PAS CHEZ MOI', font=font(44, 'InterDisplay-Bold'), fill=(130, 130, 140), anchor='mm')
        return im
    d.rounded_rectangle([0, 0, CW - 1, CH - 1], 48, fill=(16, 24, 19, 255), outline=GREEN + (200,), width=5)
    p = flat(PROD[i], 640, GREEN, 0.35)
    if p.width > CW - 20:
        p = p.resize((CW - 20, round(p.height * (CW - 20) / p.width)), Image.LANCZOS)
    im.alpha_composite(p, ((CW - p.width) // 2, 330 - p.height // 2 + 40))
    d = ImageDraw.Draw(im)
    d.text((48, CH - 150), NAMES[PROD[i]], font=font(64, 'InterDisplay-Black'), fill=WHITE, anchor='lm')
    d.text((48, CH - 80), 'Nike · authentique', font=font(40, 'InterDisplay-SemiBold'), fill=GREEN, anchor='lm')
    return im


@functools.lru_cache(None)
def blank():
    im = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, CW - 1, CH - 1], 48, fill=(24, 24, 29, 255), outline=(255, 255, 255, 30), width=3)
    return im


STAMP_N = stamp('NON', 110, RED)
STAMP_Y = stamp('OUI', 110, GREEN)
P_DEST = pill('DÉSTOCKAGE', 70, WHITE, INK, check=True)


def button(img, cx, cy, kind, pulse, a):
    if a <= 0: return
    r = 78 * (1 + 0.18 * pulse)
    col = RED if kind == 'x' else GREEN
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(26, 26, 32, int(240 * a)),
              outline=col + (int(255 * a),), width=6)
    if pulse > 0:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (int(120 * pulse * a),))
    s = 30
    if kind == 'x':
        d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=col + (int(255 * a),), width=12)
        d.line([(cx + s, cy - s), (cx - s, cy + s)], fill=col + (int(255 * a),), width=12)
    else:
        d.line([(cx - s, cy), (cx - s * 0.25, cy + s * 0.75), (cx + s, cy - s * 0.7)], fill=col + (int(255 * a),), width=12)
    glow_layer(img, lay, 10)


def render(t):
    end = t >= T_END - 0.1
    last = None
    for i in range(5):
        if t >= T_OUT[i]: last = i
    col = GREEN if end or (last is not None and RIGHT[last]) else ((90, 30, 34) if last is not None else (60, 60, 72))
    img = stage2(t, col, 0.55)
    if not end:
        active = [i for i in range(5) if T_IN[i] - 0.05 <= t < T_OUT[i] + 0.45]
        # card waiting behind
        nxt = [i for i in range(5) if t < T_IN[i]]
        if t >= T_IN[0] - 0.3 and (nxt or active):
            if nxt or any(t < T_OUT[i] for i in active):
                q = eo(k(t, T_IN[0] - 0.3, 0.3))
                if nxt: paste(img, blank(), 540, CY + 40, 0.93, q * 0.9)
        for i in active:
            p_in = eo(k(t, T_IN[i] - 0.05, 0.3))
            sc = 0.93 + 0.07 * p_in
            y = CY + 40 * (1 - p_in)
            lean = k(t, T_OUT[i] - 0.35, 0.35)
            go = eio(k(t, T_OUT[i], 0.42))
            sgn = 1 if RIGHT[i] else -1
            x = 540 + sgn * (40 * lean + 1000 * go)
            rot = -sgn * (5 * lean + 20 * go)
            im = card(i).copy()
            if lean > 0:
                st = STAMP_Y if RIGHT[i] else STAMP_N
                st = st.rotate(14 * sgn, resample=Image.BICUBIC, expand=True)
                lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
                sx = 60 if RIGHT[i] else CW - st.width - 60
                lay.alpha_composite(st, (max(0, sx), 60))
                lay.putalpha(lay.getchannel('A').point(lambda v: int(v * min(1, lean * 1.6))))
                im.alpha_composite(lay)
            paste(img, im, x, y, sc, 1 - 0.6 * go, rot)
        ba = eo(k(t, T_IN[0] - 0.2, 0.3)) * (1 - eio(k(t, T_END - 0.3, 0.3)))
        px = max([1 - k(t, T_OUT[i] - 0.05, 0.35) for i in range(5) if not RIGHT[i] and t >= T_OUT[i] - 0.05] + [0])
        py = max([1 - k(t, T_OUT[i] - 0.05, 0.35) for i in range(5) if RIGHT[i] and t >= T_OUT[i] - 0.05] + [0])
        button(img, 360, 1640, 'x', px if px < 1 else 0, ba)
        button(img, 720, 1640, 'v', py if py < 1 else 0, ba)
    else:
        for j, i in enumerate((2, 3, 4)):
            q = eback(k(t, T_END + 0.1 * j, 0.45), 1.4)
            x = 540 + (j - 1) * 300
            paste(img, card(i), x, CY + 30 + abs(j - 1) * 40, 0.46 * min(1.1, q), min(1, q * 2), (1 - j) * 9)
        pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1360, rot=-3, s=1.8)
    headline(img, t, HL, BREAKS, ACC, y_top=290)
    cta(img, t, T_CTA, GREEN, y=1600)
    cues = T_OUT + [T_END, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_OUT[i] for i in (2, 3, 4)], whooshes=T_OUT + [T_CTA],
                     ticks=[T_OUT[0], T_OUT[1]], pops=[T_END, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
