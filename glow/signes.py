"""Video 31: '3 signes que t'as achete un floco' - glow style + real footage."""
import math, os, sys
from PIL import ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo6')
NAME = 'signes'
DUR = 15.5
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['red', 'green'])
HL = {'FLOCO.': RED, "L'ENVERS.": RED, 'DÉTEINT': RED, 'DÉCOLLE.': RED, 'VRAI,': GRN, 'MAGASINS.': GRN,
      'SCORE,': YEL, 'FILS': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FC = fake_card(470)
FCM = FC.transpose(Image.FLIP_LEFT_RIGHT)
FCW = ImageEnhance.Brightness(ImageEnhance.Color(FC.convert('RGB')).enhance(0)).enhance(1.25).convert('RGBA')
FCW.putalpha(FC.getchannel('A'))
FLOCO = PX.char_img('floco', 'idle', 16)
SIGNS = [(2.08, '1', FCM, "SWOOSH À L'ENVERS", 2.8), (4.12, '2', FCW, 'DÉTEINT AU LAVAGE', 4.8),
         (6.88, '3', FC, 'LOGO QUI SE DÉCOLLE', 7.6)]


def render(t):
    sh = (0, 0)
    if t < 2.08:
        img, d = G.frame('red', t)
        big(img, '3 SIGNES', 540, 900, 210, WHT, RED, scale=pop(t, 0.08, 0.25, 0.3))
        tag(img, "T'AS ACHETÉ UN FLOCO", 540, 1180, 62, YEL, BLK, scale=pop(t, 0.9), angle=-3)
        glowc = RED
    elif t < 9.0:
        st, n, card_im, lab, ta = [s for s in SIGNS if t >= s[0]][-1]
        img, d = G.frame('red', t)
        glowc = RED
        tag(img, 'SIGNE ' + n, 540, 640, 70, YEL, BLK, scale=pop(t, st, 0.2, 0.4), angle=-4)
        paste(img, card_im, 540, 1150, scale=pop(t, st + 0.1, 0.25), angle=-3 if n != '2' else 3)
        if t >= ta:
            tag(img, lab, 540, 1640, 62, RED, WHT, scale=pop(t, ta), angle=2)
            if n == '1':
                annotation(img, d, 'À L\'ENVERS', 500, 1240, 760, 1460, (t - ta) / 0.4)
            if n == '3':
                for i in range(3):
                    x = 470 + i * 50; y = 1180 + int(((t - ta) * 200 + i * 40) % 260)
                    d.rectangle([x, y, x + 26, y + 26], fill=(230, 230, 230))
    elif t < 11.04:
        img, d = G.frame('red', t)
        glowc = RED
        for i, (st, n, ci, lab, ta) in enumerate(SIGNS):
            paste(img, ci, 220 + i * 320, 1000, scale=0.55, angle=[-5, 3, 6][i])
            cross(img, 220 + i * 320, 1000, 240, (t - 9.0 - i * 0.15) / 0.3)
        if t >= 10.03:
            paste(img, FLOCO, 540, 1500, scale=pop(t, 10.03, 0.2))
            big(img, 'FLOCO', 540, 1780, 120, WHT, RED, scale=pop(t, 10.32, 0.2, 0.4))
    else:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8a', t, 11.04, start=40), zoom=1.04)
        d = ImageDraw.Draw(img, 'RGBA'); shade_top_bottom(img)
        glowc = GRN
        tag(img, 'NOUS : DU VRAI', 540, 640, 70, GRN, BLK, scale=pop(t, 11.04, 0.2, 0.4), angle=-3)
        if t >= 13.32:
            tag(img, 'TON SCORE : 0, 1, 2 OU 3 ?', 540, 1520, 58, YEL, BLK, scale=pop(t, 13.32), angle=2)
        if t >= 14.9: sh = bip(img, t, 14.9)

    captions(img, t, PH, 300, 92, glowc, HL)
    for st, *_ in SIGNS: flash(img, t, st)
    flash(img, t, 11.04)
    return finish(img, sh)


def plan():
    ev(0.08, 'slam'); ev(0.9, 'pop')
    for st, n, ci, lab, ta in SIGNS:
        ev(st - 0.1, 'whoosh'); ev(st, 'menu'); ev(ta, 'slam')
    for i in range(3): ev(9.0 + i * 0.15, 'cut')
    ev(10.03, 'ko'); ev(11.04, 'sparkle'); ev(13.32, 'pop')
    ev(14.9, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
