"""Video 39 (~20 s): 'Je te montre un carton... mais pas en entier' - REC look + glow + real footage, discreet profile pointer."""
import math, os, sys
from PIL import ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *
from pointer import pointer
from carton2 import rec, GRID

gengine.VO_DIR = os.path.join(SCR, 'dl_vo9')
NAME = 'reste'
DUR = 20.4
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['gold', 'purple', 'red', 'blue'])
HL = {'CARTON...': YEL, 'ENTIER.': RED, 'DROIT': YEL, 'NIKE,': YEL, 'ÉTIQUETÉS.': GRN, 'TRAIL.': YEL,
      'NEUVES.': GRN, 'INVENDUS': YEL, 'AUTHENTIQUES.': GRN, 'RESTE': YEL, 'CARTON ?': YEL, 'ICI.': RED,
      'SAVENT...': YEL, 'SAVENT': YEL, 'FLOCOS.': RED}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
CUTS = [(4.96, 'v8a', 20, 'JOGGINGS NIKE'), (6.8, None, 'v8_27.jpg', 'VESTES TRAIL'), (7.92, 'v6vest', 0, 'DOUDOUNES')]
FLOCO = PX.char_img('floco', 'idle', 16)
FC = fake_card(360)


def censor(img, t, y0, y1, label='CENSURÉ'):
    box = (0, y0, W, y1)
    region = img.crop(box).convert('RGB').resize((W // 40, (y1 - y0) // 40)).resize((W, y1 - y0), Image.NEAREST)
    img.paste(region.convert('RGBA'), box)
    img.alpha_composite(Image.new('RGBA', (W, y1 - y0), (0, 0, 0, 90)), (0, y0))
    tag(img, label, 540, (y0 + y1) // 2, 70, RED, WHT, angle=-6)


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < 3.04:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v1box', t, 0, start=90), zoom=1.15 - 0.03 * t, dim=0.35)
        if t >= 1.68:
            censor(img, t, 1100, 1900)
        rec(img, t)
        big(img, 'PAS EN ENTIER', 540, 880, 130, WHT, RED, scale=pop(t, 1.68, 0.2, 0.4), angle=-3) if t >= 1.68 else None
        glowc = YEL
    elif t < 4.96:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v1box', t, 3.04, start=40), zoom=1.05)
        shade_top_bottom(img)
        rec(img, t)
        tag(img, "CE QUE J'AI LE DROIT DE MONTRER", 540, 1560, 52, YEL, BLK, scale=pop(t, 3.3), angle=-3)
        glowc = YEL
    elif t < 9.84:
        img = Image.new('RGBA', (W, H))
        s0, cl, st, lab = [c for c in CUTS if t >= c[0]][-1]
        if cl:
            fullscreen(img, clip(cl, t, s0, start=st), zoom=1.06 + 0.05 * (t - s0))
        else:
            fullscreen(img, still(st), zoom=1.0 + 0.08 * (t - s0))
        shade_top_bottom(img)
        rec(img, t)
        tag(img, lab, 540, 1560, 66, YEL, BLK, scale=pop(t, s0 + 0.05, 0.2, 0.4), angle=-3 if s0 != 6.8 else 3)
        if 6.0 <= t < 6.8:
            tag(img, 'ÉTIQUETÉS', 540, 1150, 76, GRN, BLK, scale=pop(t, 6.0), angle=4)
        if t >= 9.16:
            tag(img, 'NEUVES', 540, 1150, 80, GRN, BLK, scale=pop(t, 9.16), angle=-4)
        glowc = YEL
    elif t < 12.12:
        img, d = G.frame('gold', t)
        for i, nm in enumerate(GRID):
            r, c = divmod(i, 3)
            paste(img, card_c(nm, 270), 200 + c * 340, 780 + r * 420, scale=pop(t, 9.84 + i * 0.05, 0.18, 0.3),
                  angle=[-4, 3, -2, 5, -3, 2, -5, 4, -1][i])
        tag(img, 'INVENDUS DE MAGASINS', 540, 640, 60, YEL, BLK, scale=pop(t, 10.16), angle=-2)
        if t >= 11.28:
            big(img, 'AUTHENTIQUE', 540, 1200, 150, WHT, GRN, scale=pop(t, 11.28, 0.2, 0.4), angle=-4)
            sh = PX.shake_amt(t, 11.28, 0.25, 12)
        glowc = GRN
    elif t < 14.72:
        img, d = G.frame('purple', t)
        for i, nm in enumerate(GRID):
            r, c = divmod(i, 3)
            paste(img, card_c(nm, 270), 200 + c * 340, 780 + r * 420, angle=[-4, 3, -2, 5, -3, 2, -5, 4, -1][i])
        img2 = img.filter(ImageFilter.GaussianBlur(int(4 + 22 * min(1, (t - 12.12) / 0.5))))
        img.paste(img2)
        img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 110)))
        big(img, 'LE RESTE ?', 540, 1050, 170, WHT, YEL, scale=pop(t, 12.24, 0.2, 0.4))
        if t >= 13.6:
            tag(img, 'PAS ICI', 540, 1320, 90, RED, WHT, scale=pop(t, 13.6, 0.15, 0.5), angle=-8)
            sh = PX.shake_amt(t, 13.6, 0.2, 10)
        glowc = YEL
    else:
        img = Image.new('RGBA', (W, H))
        fr = clip('v2lot', t, 14.72, start=80).filter(ImageFilter.GaussianBlur(8))
        fullscreen(img, fr, zoom=1.1, dim=0.6)
        if t < 16.88:
            tag(img, 'CEUX QUI SAVENT, SAVENT', 450, 760, 62, YEL, BLK, scale=pop(t, 14.8, 0.2, 0.4), angle=-3)
        else:
            paste(img, FLOCO, 300, 1650, scale=pop(t, 16.88, 0.2))
            paste(img, FC, 640, 1520, scale=pop(t, 17.1, 0.2) * 0.8, angle=6)
            tag(img, 'LES AUTRES', 300, 1250, 56, RED, WHT, scale=pop(t, 17.04), angle=-3)
            tag(img, 'CEUX QUI SAVENT, SAVENT', 450, 760, 62, YEL, BLK, angle=-3)
        pointer(img, t, 15.76)
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (3.04, 4.96, 6.8, 7.92, 9.84, 14.72):
        flash(img, t, s_, dur=0.1)
    flash(img, t, 12.12, (0, 0, 0), dur=0.15)
    return finish(img, sh)


def plan():
    ev(0.05, 'drain'); ev(1.68, 'cut'); ev(1.7, 'slam'); ev(3.04, 'whoosh'); ev(3.3, 'pop')
    for s_, *_ in CUTS: ev(s_ - 0.05, 'whoosh'); ev(s_ + 0.05, 'pop')
    ev(6.0, 'tick'); ev(9.16, 'sparkle'); ev(9.84, 'whoosh')
    for i in range(9): ev(9.84 + i * 0.05, 'pop')
    ev(10.16, 'pop'); ev(11.28, 'crit'); ev(12.12, 'drain'); ev(12.24, 'slam'); ev(13.6, 'thud')
    ev(14.72, 'whoosh'); ev(14.8, 'pop'); ev(15.76, 'sparkle'); ev(15.8, 'menu')
    for i in range(4): ev(16.2 + i * 0.7, 'blip', pitch=1.2)
    ev(16.88, 'pop'); ev(17.04, 'blip', pitch=0.6); ev(17.1, 'pop')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
