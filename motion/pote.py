"""Video 67 (~16.1 s): 'MON POTE M'ENVOIE ÇA.' - a chat thread: the friend proudly sends his Tokyo jacket,
'250 balles sur Vinted', I answer 'espèce de gros fils de [BIP]' (bleeped), 't'as payé 3x trop cher', then the
supplier pitch (authentique, déstockage, ÷3) and Discord en bio."""
from kit20 import *
from vo20 import POTE as WORDS
from PIL import ImageChops

DUR = 16.1
COL = (60, 140, 255)
BREAKS = [0.08, 1.893, 4.16, 6.64, 8.96, 10.88, 13.68, 14.92]
AC = {'POTE': ICE, "M'ENVOIE": ICE, 'TOKYO :': GOLD, '250': RED, 'BALLES': RED, 'VINTED. »': RED, 'GROS': RED,
      '#BIP': RED, 'TROIS': RED, 'FOIS': RED, 'TROP': RED, 'CHER.': RED, 'FOURNISSEUR :': GREEN,
      'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE,': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
VESTE = Image.open(os.path.join(TOKYO, 'veste_cut.png')).convert('RGBA')
VG = rimlit(VESTE, 560, GREEN)
P_AUTH = pill('AUTHENTIQUE', 54, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 54, WHITE, INK, check=True)
DIV3 = glow_num('÷3', 240, GREEN)
BIP_T, BIP_D = 7.95, 0.75


def bubble(lines, me, sz=58, img=None, bleep_word=False):
    f = font(sz, 'InterDisplay-Bold')
    lh = sz * 1.3
    tw = max(f.getlength(l) for l in lines) if lines else 0
    iw, ih = (img.width, img.height) if img else (0, 0)
    w = int(max(tw, iw) + 60); h = int(len(lines) * lh + 40 + (ih + 20 if img else 0))
    bg = COL if me else (44, 46, 54)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=bg + (255,))
    y = 20
    if img:
        im.alpha_composite(img, ((w - iw) // 2, 20)); y += ih + 20
    for l in lines:
        if '[BIP]' in l:
            pre = l.replace('[BIP]', '')
            d.text((30, y + lh / 2), pre, font=f, fill=(255, 255, 255, 255), anchor='lm')
            x = 30 + f.getlength(pre)
            d.rounded_rectangle([x, y + 6, x + 140, y + lh - 6], 16, fill=RED + (255,))
            d.text((x + 70, y + lh / 2), 'BIP', font=font(int(sz * 0.8)), fill=(255, 255, 255, 255), anchor='mm')
        else:
            d.text((30, y + lh / 2), l, font=f, fill=(255, 255, 255, 255), anchor='lm')
        y += lh
    return im


def _photo():
    v = VESTE.copy(); v.thumbnail((470, 520))
    bg = Image.new('RGBA', (540, 560), (230, 230, 232, 255))
    bg.alpha_composite(v, ((540 - v.width) // 2, (560 - v.height) // 2))
    return rounded(bg, 24)


MSGS = [  # (t, bubble, me)
    (0.9, bubble([], False, img=_photo()), False),
    (1.893, bubble(['Frérot regarde ma', 'nouvelle veste Tokyo'], False), False),
    (4.16, bubble(['250 balles sur Vinted'], False), False),
    (7.95, bubble(['espèce de gros', 'fils de [BIP]'], True), True),
    (8.96, bubble(["t'as payé 3x trop cher"], True), True),
]
HEADER = card(900, 110, fill=(20, 22, 28), outline=WHITE, oa=40, r=30)
_d = ImageDraw.Draw(HEADER)
_d.ellipse([100, 92, 166, 158], fill=(90, 94, 110, 255))
_d.text((190, 125), 'Mon pote', font=font(44, 'InterDisplay-Bold'), fill=(255, 255, 255, 255), anchor='lm')
_d.text((900, 125), 'en ligne', font=font(32, 'InterDisplay-Bold'), fill=(110, 220, 140, 255), anchor='rm')


def thread(img, t, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ys = []
    y = 720; yf = 720.0
    for t0, b, me in MSGS:
        if t < t0: break
        ys.append((t0, b, me, y)); y += b.height + 24; yf += (b.height + 24) * eo(k(t, t0, 0.3))
    if 5.6 <= t < 7.95: yf += 110 * eo(k(t, 5.6, 0.3))
    shift = max(0, yf - 1820)
    for t0, b, me, yy in ys:
        p = eback(k(t, t0, 0.3), 1.6)
        x = 1000 - b.width / 2 if me else 80 + b.width / 2
        cy = yy + b.height / 2 - shift
        sh = 0
        if me and t0 == 7.95 and BIP_T <= t < BIP_T + BIP_D: sh = math.sin(t * 90) * 10
        paste(lay, b, x + sh, cy + 30 * (1 - min(1, p)), 0.85 + 0.15 * min(1, p), min(1, p * 2))
    # typing dots before my first reply
    if 5.6 <= t < 7.95:
        d = ImageDraw.Draw(lay)
        bx, by = 900, y + 50 - shift
        d.rounded_rectangle([bx - 90, by - 40, bx + 90, by + 40], 40, fill=COL + (255,))
        for i in range(3):
            o = math.sin(t * 10 - i) * 8
            d.ellipse([bx - 50 + i * 40 - 11, by - 11 + o, bx - 50 + i * 40 + 11, by + 11 + o], fill=(255, 255, 255, 255))
    m = Image.new('L', (W, H), 255); ImageDraw.Draw(m).rectangle([0, 0, W, 690], fill=0)
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    img.alpha_composite(lay)
    paste(img, HEADER, 540, 600, 1, 1)


def render(t):
    img = stage2(t, GREEN if t >= 10.88 else COL, 0.6)
    # hook: phone thread slides up
    a = eo(k(t, 0.0, 0.4)) * (1 - eio(k(t, 10.7, 0.35)))
    if a > 0:
        pp = eo(k(t, 0.0, 0.5))
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        thread(lay, t, 1.0)
        paste(img, lay, 540, 960 + 400 * (1 - pp), 1.0, a)
    if BIP_T <= t < BIP_T + 0.12: flash(img, 0.5, RED)
    # supplier part
    if t >= 10.88:
        out = eio(k(t, 14.8, 0.3))
        p = eback(k(t, 10.9, 0.45), 1.3)
        place_product(img, VG, 540, 1450 - 120 * out, (0.85 + 0.15 * p) * (1 - 0.3 * out), min(1, p) * (1 - out))
        pop_in(img, P_AUTH, t, 12.08, 540, 1620, t_out=14.8)
        pop_in(img, P_DEST, t, 12.84, 540, 1760, t_out=14.8)
        pop_in(img, DIV3, t, 13.68, 820, 860, t_out=14.8, rot=-8, s=2.2)
    cta(img, t, 14.92, GREEN, extra=(P_AUTH,))
    headline(img, t, WORDS, BREAKS, AC, y_top=280)
    cues = [0.0, 4.16, 6.64, BIP_T, 8.96, 10.88, 13.68]
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[6.64, 13.68], whooshes=[0.0, 10.88],
                     pops=[0.9, 1.893, 4.16, 8.96, 12.08, 12.84, 14.95], ticks=[5.7, 5.9, 6.1],
                     bleeps=[(BIP_T, BIP_D)])


if __name__ == '__main__':
    run('pote', render, sfx, vo('pote'), DUR)
