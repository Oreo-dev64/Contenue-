"""Video 30: reply to '« c'est surement des faux »' - glow style + real footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo6')
NAME = 'faux'
DUR = 13.6
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'gold', 'red'])
HL = {'FAUX': RED, 'FAUX,': RED, 'ÉTIQUETTES,': GRN, 'ATTACHÉES.': GRN, 'ENTIERS,': YEL, 'MAGASINS.': GRN,
      'DESTOCKAGE.': YEL, 'FLOCO,': RED, 'JAMAIS': RED}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FLOCO = PX.char_img('floco', 'idle', 18)


def comment_card(img, t, t0):
    k = pop(t, t0, 0.25, 0.25)
    if k <= 0: return
    c = Image.new('RGBA', (920, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 919, 229], 40, fill=(255, 255, 255, 245))
    av = PX.char_img('floco', 'idle', 6)
    d.ellipse([30, 40, 170, 180], fill=(230, 230, 240))
    c.alpha_composite(av.crop((0, 0, av.width, min(av.height, 120))), (100 - av.width // 2, 50))
    d.text((200, 36), 'un_inconnu', font=font(42), fill=(120, 120, 130))
    d.text((200, 96), "c'est sûrement des faux", font=font(70), fill=(15, 15, 20))
    paste(img, c, 540, 1000, scale=k, angle=-2)


def render(t):
    sh = (0, 0)
    if t < 2.72:
        img, d = G.frame('blue', t)
        tag(img, 'RÉPONSE À UN COMMENTAIRE', 540, 680, 50, WHT, BLK, scale=pop(t, 0.1), angle=-2)
        comment_card(img, t, 0.4)
        glowc = BLU
    elif t < 5.64:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v6vest', t, 2.72, start=120), zoom=1.15 + 0.04 * (t - 2.72))
        d = ImageDraw.Draw(img, 'RGBA'); shade_top_bottom(img)
        tag(img, 'ALORS REGARDE', 540, 640, 66, YEL, BLK, scale=pop(t, 2.72, 0.2, 0.4), angle=-3)
        if t >= 3.92:
            annotation(img, d, 'ÉTIQUETTES', 520, 1150, 700, 1480, (t - 3.92) / 0.4)
        glowc = GRN
    elif t < 7.8:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v2lot', t, 5.64, start=150), zoom=1.05)
        d = ImageDraw.Draw(img, 'RGBA'); shade_top_bottom(img)
        tag(img, 'LOTS ENTIERS', 540, 640, 70, YEL, BLK, scale=pop(t, 5.84), angle=-3)
        if t >= 6.76:
            tag(img, 'SORTIS DES MAGASINS', 540, 1560, 60, GRN, BLK, scale=pop(t, 6.76), angle=2)
        glowc = YEL
    elif t < 8.88:
        img, d = G.frame('gold', t)
        big(img, 'DESTOCKAGE', 540, 1050, 160, WHT, YEL, scale=pop(t, 7.92, 0.2, 0.4))
        sh = PX.shake_amt(t, 7.92, 0.25, 12)
        glowc = YEL
    elif t < 11.17:
        img, d = G.frame('red', t)
        paste(img, FLOCO, 540, 1150, scale=pop(t, 8.88, 0.2))
        tag(img, 'FLOCO', 540, 760, 56, RED, WHT, scale=pop(t, 9.04))
        if t >= 10.04:
            tag(img, 'VÉRIFIE JAMAIS RIEN', 540, 1560, 62, WHT, BLK, scale=pop(t, 10.04), angle=-3)
        glowc = RED
    else:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8b', t, 11.17, start=60), zoom=1.06, dim=0.35)
        shade_top_bottom(img)
        big(img, 'DES FAUX ?', 540, 1050, 170, WHT, GRN, scale=pop(t, 11.71, 0.2, 0.4))
        if t >= 12.32:
            tag(img, 'TU CROIS ?', 540, 1320, 70, YEL, BLK, scale=pop(t, 12.32, 0.2, 0.4), angle=-4)
        glowc = GRN

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (2.72, 5.64, 7.8, 11.17): flash(img, t, s_)
    flash(img, t, 8.88, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.1, 'pop'); ev(0.4, 'blip', pitch=0.8); ev(2.72, 'whoosh'); ev(3.92, 'tick'); ev(5.64, 'whoosh')
    ev(5.84, 'pop'); ev(6.76, 'pop'); ev(7.92, 'slam'); ev(8.88, 'drain'); ev(10.04, 'pop'); ev(11.17, 'whoosh')
    ev(11.71, 'crit'); ev(12.32, 'pop')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
