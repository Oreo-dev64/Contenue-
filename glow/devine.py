"""Video 24: 'Devine combien de pieces il y a dans ce lot' - comment bait, glow style + real lot footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'devine'
DUR = 15.3
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME, {'UN UN': '1:1'}))
G = Glow(['red'])
HL = {'COMBIEN': YEL, 'LOT.': YEL, 'NIKE,': GRN, 'AUTHENTIQUE.': GRN, 'CHIFFRE': YEL, "L'ÉPINGLE.": YEL,
      'FLOCO': RED, '1:1...': RED, 'FILS': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FLOCO = PX.char_img('floco', 'idle', 9)


def comment(img, t, t0, who, text, y, col=WHT):
    k = pop(t, t0, 0.22, 0.2)
    if k <= 0: return
    c = Image.new('RGBA', (900, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 899, 169], 34, fill=(255, 255, 255, 235))
    av = FLOCO.resize((110, int(FLOCO.height * 110 / FLOCO.width)), Image.NEAREST)
    d.ellipse([24, 26, 144, 146], fill=(255, 220, 220))
    c.alpha_composite(av.crop((0, 0, 110, 110)), (29, 30))
    d.text((170, 28), who, font=font(40), fill=(120, 120, 130))
    d.text((170, 76), text, font=font(62), fill=(15, 15, 20))
    paste(img, c, 540, y, scale=k)


def render(t):
    sh = (0, 0)
    if t < 10.56:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v2lot', t, 0, start=0, speed=0.9), zoom=1.0 + 0.012 * t)
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        glowc = YEL
        if t < 3.04:
            big(img, '???', 540, 1500, 220, WHT, YEL, scale=pop(t, 0.2, 0.25, 0.4))
        for s_, lab, x, y, a in ((3.04, 'JOGGINGS', 300, 700, -6), (4.08, 'VESTES', 790, 900, 5),
                                 (4.84, 'DOUDOUNES', 330, 1150, -3)):
            if t >= s_ and t < 7.48:
                tag(img, lab, x, y, 62, WHT, BLK, scale=pop(t, s_), angle=a)
        if 5.76 <= t < 7.48:
            tag(img, 'TOUT NIKE', 540, 1450, 72, YEL, BLK, scale=pop(t, 5.76), angle=-3)
            if t >= 6.64:
                tag(img, 'AUTHENTIQUE', 540, 1600, 66, GRN, BLK, scale=pop(t, 6.64), angle=2)
        if t >= 7.48:
            # spinning counter
            if t < 8.92:
                n = str(int(t * 37) % 90 + 10)
            else:
                n = '??'
            big(img, n, 540, 1150, 300, WHT, YEL, scale=1.0 + 0.05 * math.sin(t * 20))
            tag(img, 'TON CHIFFRE EN COMMENTAIRE', 540, 1480, 56, YEL, BLK, scale=pop(t, 7.48), angle=-2)
        if t >= 8.92:
            tag(img, 'LE PLUS PROCHE = ÉPINGLÉ', 540, 1620, 56, WHT, BLK, scale=pop(t, 8.92), angle=2)
    else:
        img, d = G.frame('red', t)
        glowc = RED
        comment(img, t, 10.8, 'toi', '43 ?', 760)
        comment(img, t, 11.1, 'ton_pote', '60 au moins', 960)
        comment(img, t, 12.36, 'gros_floco', '1:1 ?', 1160)
        if t >= 13.23:
            tag(img, "T'AS RIEN COMPRIS", 540, 1420, 70, RED, WHT, scale=pop(t, 13.23, 0.2, 0.4), angle=-4)
            if t < 13.5: sh = PX.shake_amt(t, 13.23, 0.25, 12)
        if t >= 14.62: sh = bip(img, t, 14.62)

    captions(img, t, PH, 300, 92, glowc, HL)
    flash(img, t, 10.56, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.2, 'slam')
    for s_ in (3.04, 4.08, 4.84): ev(s_, 'pop')
    ev(5.76, 'pop'); ev(6.64, 'sparkle'); ev(7.48, 'menu')
    for i in range(10): ev(7.5 + i * 0.14, 'tick')
    ev(8.92, 'pop'); ev(10.56, 'whoosh'); ev(10.8, 'blip'); ev(11.1, 'blip'); ev(12.36, 'blip', pitch=0.6)
    ev(13.23, 'slam'); ev(14.62, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
