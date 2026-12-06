"""Video 40 (~21 s): 'Ton pote : tu les trouves ou tes Nike ?' - glow + pixel + real footage, discreet profile pointer."""
import math, os, sys
from PIL import ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *
from pointer import pointer
from carton2 import rec, GRID

gengine.VO_DIR = os.path.join(SCR, 'dl_vo9')
NAME = 'profil'
DUR = 20.9
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['gold', 'red', 'green', 'purple'])
HL = {'NIKE ?': YEL, 'ICI.': RED, 'TRAIL,': YEL, 'ÉTIQUETÉE.': GRN, 'RUNNING,': YEL, 'NEUF.': GRN,
      'MANCHES,': YEL, 'MAGASINS.': GRN, 'FLOCO.': RED, '1:1.': RED, 'INVENDUS,': YEL, 'AUTHENTIQUES.': GRN,
      'OÙ ?': YEL, 'PROFIL...': YEL, 'CHERCHENT,': YEL, 'TROUVENT.': GRN}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
PX.PALETTES['pote'] = {'k': (20, 18, 30), 'H': (30, 30, 40), 's': (170, 120, 90), 'e': (20, 18, 30),
                       'm': (150, 70, 60), 'W': (60, 120, 200), 'n': (255, 214, 64)}
POTE = PX.char_img('pote', 'point', 18)
MOI = PX.char_img('moi', 'idle', 18)
CUTS = [(4.85, 'v1box', 50, 'REGARDE'), (5.68, None, 'v8_27.jpg', 'VESTE TRAIL'), (7.8, 'v8a', 10, 'JOGGING RUNNING'),
        (9.6, 'v6vest', 0, 'DOUDOUNES SANS MANCHES')]
FC = fake_card(420)


def speech(img, text, cx, cy, sz, scale, tail_x):
    if scale <= 0: return
    f = font(sz)
    tw = ImageDraw.Draw(img).textlength(text, font=f)
    c = Image.new('RGBA', (int(tw) + 100, sz + 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, c.width - 1, sz + 70], 40, fill=WHT)
    tx = int(tail_x * c.width)
    d.polygon([(tx - 30, sz + 68), (tx + 30, sz + 68), (tx - 10, sz + 118)], fill=WHT)
    d.text((50, 25), text, font=f, fill=(20, 20, 25))
    paste(img, c, cx, cy, scale=scale)


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < 2.77:
        img, d = G.frame('gold', t)
        paste(img, POTE, 300, 1400, scale=pop(t, 0.05, 0.2))
        tag(img, 'TON POTE', 300, 960, 56, WHT, BLK, scale=pop(t, 0.1))
        speech(img, 'Tu les trouves où ?', 600, 760, 82, pop(t, 0.93, 0.2, 0.3), 0.3)
        paste(img, card_c('v8_20.jpg', 330), 790, 1350, scale=pop(t, 2.24, 0.2), angle=6) if t >= 2.24 else None
        glowc = YEL
    elif t < 4.85:
        img, d = G.frame('red', t)
        paste(img, MOI, 540, 1450, scale=1.0)
        tag(img, 'PAS ICI', 540, 860, 110, RED, WHT, scale=pop(t, 3.84, 0.15, 0.5), angle=-6) if t >= 3.84 else None
        if t >= 3.84: sh = PX.shake_amt(t, 3.84, 0.2, 10)
        glowc = RED
    elif t < 11.8:
        img = Image.new('RGBA', (W, H))
        s0, cl, st, lab = [c for c in CUTS if t >= c[0]][-1]
        if cl:
            fullscreen(img, clip(cl, t, s0, start=st), zoom=1.06 + 0.05 * (t - s0))
        else:
            fullscreen(img, still(st), zoom=1.0 + 0.08 * (t - s0))
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        rec(img, t)
        tag(img, lab, 540, 1560, 64, YEL, BLK, scale=pop(t, s0 + 0.05, 0.2, 0.4), angle=-3 if s0 != 7.8 else 3)
        if 7.04 <= t < 7.8:
            annotation(img, d, 'ÉTIQUETÉE', 520, 1080, 760, 1340, (t - 7.04) / 0.35)
        if 8.88 <= t < 9.6:
            tag(img, 'NEUF', 540, 1150, 90, GRN, BLK, scale=pop(t, 8.88), angle=-4)
        if t >= 10.76:
            tag(img, 'SORTIES DES MAGASINS', 540, 1150, 62, GRN, BLK, scale=pop(t, 10.76), angle=4)
        glowc = YEL
    elif t < 13.6:
        img, d = G.frame('red', t)
        paste(img, FC, 540, 1180, scale=pop(t, 11.8, 0.2) * 0.9, angle=-3)
        tag(img, 'PAS DE FLOCO', 540, 760, 76, RED, WHT, scale=pop(t, 12.0, 0.2, 0.4), angle=-3)
        cross(img, 540, 1180, 330, (t - 12.0) / 0.3)
        if t >= 12.88:
            tag(img, 'PAS DE 1:1', 540, 1620, 76, RED, WHT, scale=pop(t, 12.88, 0.2, 0.4), angle=3)
        glowc = RED
    elif t < 15.6:
        img, d = G.frame('green', t)
        for i, nm in enumerate(GRID):
            r, c = divmod(i, 3)
            paste(img, card_c(nm, 270), 200 + c * 340, 780 + r * 420, scale=pop(t, 13.6 + i * 0.05, 0.18, 0.3),
                  angle=[-4, 3, -2, 5, -3, 2, -5, 4, -1][i])
        if t >= 14.08:
            tag(img, 'QUE DES INVENDUS', 540, 640, 62, YEL, BLK, scale=pop(t, 14.08), angle=-2)
        if t >= 14.76:
            big(img, 'AUTHENTIQUE', 540, 1200, 150, WHT, GRN, scale=pop(t, 14.76, 0.2, 0.4), angle=-4)
            sh = PX.shake_amt(t, 14.76, 0.25, 12)
        glowc = GRN
    else:
        img = Image.new('RGBA', (W, H))
        fr = clip('v8c', t, 15.6, start=60).filter(ImageFilter.GaussianBlur(8))
        fullscreen(img, fr, zoom=1.1, dim=0.6)
        tag(img, 'TU VEUX SAVOIR OÙ ?', 450, 760, 66, YEL, BLK, scale=pop(t, 15.76, 0.2, 0.4), angle=-3)
        if t >= 17.44:
            tag(img, 'EN HAUT DE MON PROFIL', 450, 1330, 56, WHT, BLK, scale=pop(t, 17.44), angle=2)
        if t >= 18.72:
            big(img, 'CEUX QUI CHERCHENT', 540, 1560, 96, WHT, YEL, scale=pop(t, 18.72, 0.2, 0.4), angle=-3)
            big(img, 'TROUVENT', 540, 1710, 130, WHT, GRN, scale=pop(t, 19.6, 0.2, 0.5), angle=-3) if t >= 19.6 else None
        pointer(img, t, 16.8)
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (2.77, 4.85, 5.68, 7.8, 9.6, 11.8, 13.6, 15.6):
        flash(img, t, s_, dur=0.1)
    return finish(img, sh)


def plan():
    ev(0.05, 'pop'); ev(0.1, 'pop'); ev(0.93, 'blip', pitch=1.1); ev(2.24, 'pop'); ev(2.77, 'whoosh')
    ev(3.2, 'cut'); ev(3.84, 'slam')
    for s_, *_ in CUTS: ev(s_ - 0.05, 'whoosh'); ev(s_ + 0.05, 'pop')
    ev(7.04, 'tick'); ev(8.88, 'sparkle'); ev(10.76, 'pop'); ev(11.8, 'whoosh'); ev(12.0, 'cut'); ev(12.02, 'slam')
    ev(12.88, 'slam'); ev(13.6, 'whoosh')
    for i in range(9): ev(13.6 + i * 0.05, 'pop')
    ev(14.08, 'pop'); ev(14.76, 'crit'); ev(15.6, 'drain'); ev(15.76, 'pop'); ev(16.8, 'sparkle'); ev(16.84, 'menu')
    for i in range(5): ev(17.2 + i * 0.7, 'blip', pitch=1.2)
    ev(17.44, 'pop'); ev(18.72, 'slam'); ev(19.6, 'crit')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
