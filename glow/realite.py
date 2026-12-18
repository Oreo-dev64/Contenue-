"""Video 18: 'Quand je dis destockage...' - attente vs realite, glow style + real footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'realite'
DUR = 16.6
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['red', 'blue', 'gold'])
HL = {'DESTOCKAGE,': YEL, 'ABÎMÉS.': RED, 'RÉALITÉ.': GRN, 'NIKE.': YEL, 'RUNNING.': YEL, 'ÉTIQUETTES.': GRN,
      'ENTIERS,': YEL, 'MAGASINS.': GRN, 'RESTES,': RED}
events = []
ev = lambda t, n, **k: events.append((t, n, k))


def render(t):
    sh = (0, 0)
    if t < 3.72:
        img, d = G.frame('red', t)
        paste(img, fake_card(470), 540, 1120, scale=pop(t, 1.6, 0.25), angle=-4)
        if t >= 0.4:
            tag(img, 'CE QUE LES GENS IMAGINENT', 540, 640, 52, WHT, BLK, scale=pop(t, 0.4), angle=-2)
        if t >= 2.8:
            tag(img, 'RESTES ABÎMÉS', 540, 1590, 64, RED, WHT, scale=pop(t, 2.8), angle=3)
        glowc = RED
    elif t < 9.12:
        name, t0 = ('v6vest', 3.72) if t < 6.2 else ('v6jog', 6.2)
        fullscreen(img := Image.new('RGBA', (W, H)), clip(name, t, t0, start=10), zoom=1.0 + 0.03 * (t - t0))
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        tag(img, 'LA RÉALITÉ', 540, 620, 64, GRN, BLK, scale=pop(t, 3.72, 0.2, 0.4), angle=-3)
        if 5.12 <= t < 6.2:
            tag(img, 'DOUDOUNES NIKE', 540, 1500, 70, YEL, BLK, scale=pop(t, 5.12), angle=2)
        if 6.32 <= t < 8.3:
            tag(img, 'JOGGINGS RUNNING', 540, 1500, 70, YEL, BLK, scale=pop(t, 6.32), angle=-2)
        if t >= 8.32:
            annotation(img, d, 'ÉTIQUETÉS', 430, 1150, 640, 1450, (t - 8.32) / 0.4)
        glowc = GRN
    elif t < 13.96:
        fullscreen(img := Image.new('RGBA', (W, H)), clip('v2lot', t, 9.12, start=20), zoom=1.05 + 0.02 * (t - 9.12))
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        if t >= 9.36:
            tag(img, 'LOTS ENTIERS', 540, 640, 66, YEL, BLK, scale=pop(t, 9.36), angle=-3)
        if t >= 10.36:
            tag(img, 'SORTIS DES MAGASINS', 540, 1520, 60, GRN, BLK, scale=pop(t, 10.36), angle=2)
        if t >= 11.32:
            # mini flow: marques -> trop produit -> nous
            steps = [(11.44, 'MARQUES'), (12.08, 'SURPLUS'), (12.72, 'NOUS')]
            for i, (s_, lab) in enumerate(steps):
                if t >= s_:
                    x = 200 + i * 340
                    tag(img, lab, x, 1700, 50, WHT, BLK, scale=pop(t, s_))
                    if i:
                        k = ease_out((t - s_) / 0.25)
                        d.line([(x - 340 + 110, 1700), (x - 340 + 110 + 120 * k, 1700)], fill=WHT, width=8)
        glowc = YEL
    else:
        img, d = G.frame('red', t)
        paste(img, hero_cut(), 540, 1150, scale=pop(t, 13.96, 0.25) * 0.85, angle=-3)
        big(img, 'DES RESTES ?', 540, 640, 130, WHT, RED, scale=pop(t, 14.61, 0.2, 0.3))
        if t >= 15.44:
            tag(img, 'NEUF, ÉTIQUETÉ', 540, 1700, 70, GRN, BLK, scale=pop(t, 15.44, 0.2, 0.4), angle=-4)
        if 13.96 <= t < 14.3:
            sh = PX.shake_amt(t, 13.96, 0.3, 10)
        glowc = RED

    captions(img, t, PH, 300, 92, glowc, HL)
    flash(img, t, 3.72)
    flash(img, t, 13.96, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.0, 'whoosh'); ev(0.4, 'pop'); ev(1.6, 'pop'); ev(2.8, 'slam')
    ev(3.72, 'crit'); ev(5.12, 'pop'); ev(6.2, 'whoosh'); ev(6.32, 'pop'); ev(8.32, 'tick')
    ev(9.12, 'whoosh'); ev(9.36, 'pop'); ev(10.36, 'pop')
    for s_ in (11.44, 12.08, 12.72): ev(s_, 'blip', pitch=1.2)
    ev(13.96, 'slam'); ev(14.61, 'pop'); ev(15.44, 'pop')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
