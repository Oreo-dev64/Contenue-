"""Video 12: 'Loot box : j'ai ouvert un lot destockage' - pixel + real footage, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 20.5
VO = os.path.join(SCR, 'dl_vo5', 'loot.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'loot.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ST = os.path.join(SCR, 'stills')
def still(name, w):
    return polaroid(Image.open(os.path.join(ST, name)).convert('RGBA'), w)

CARDS = {'c': still('v8_20.jpg', 380), 'r': still('v8_27.jpg', 380), 'e': still('v8_25.5.jpg', 380)}
FAKE = polaroid(fake_photo(), 240)
V6 = sorted(os.listdir(os.path.join(SCR, 'clips2', 'v6vest')))
RAR = {'c': ('COMMUN', (170, 176, 190)), 'r': ('RARE', (70, 150, 255)), 'e': ('EPIQUE', (190, 90, 255)),
       'l': ('LEGENDAIRE', (255, 200, 40))}


def chest(img, d, cx, cy, t, open_k=0.0, col=(150, 90, 40), shake=0.0):
    ox = int(math.sin(t * 50) * shake)
    x0, y0 = cx - 200 + ox, cy - 60
    d.rectangle([x0 - 8, y0 - 8, x0 + 408, y0 + 228], fill=BLK)
    d.rectangle([x0, y0, x0 + 400, y0 + 220], fill=col)
    d.rectangle([x0, y0 + 90, x0 + 400, y0 + 110], fill=(230, 180, 60))
    d.rectangle([x0 + 170, y0 + 60, x0 + 230, y0 + 140], fill=(230, 180, 60))
    d.rectangle([x0 + 188, y0 + 86, x0 + 212, y0 + 114], fill=BLK)
    # lid
    lh = 120
    ly = y0 - lh - open_k * 160
    d.rectangle([x0 - 8, ly - 8, x0 + 408, ly + lh + 8], fill=BLK)
    d.rectangle([x0, ly, x0 + 400, ly + lh], fill=tuple(min(255, c + 30) for c in col))
    d.rectangle([x0, ly + lh - 20, x0 + 400, ly + lh], fill=(230, 180, 60))
    if open_k > 0.3:
        d.polygon([(x0 + 40, y0), (x0 + 360, y0), (x0 + 520, y0 - 900), (x0 - 120, y0 - 900)],
                  fill=(255, 240, 160, int(90 * open_k)))


def stars_around(d, t, cx, cy, col, r=330):
    for i in range(8):
        a = t * 2 + i * math.pi / 4
        x = cx + math.cos(a) * r; y = cy + math.sin(a) * r * 1.2
        s = 8 + 6 * abs(math.sin(t * 6 + i))
        d.rectangle([x - s, y - 2, x + s, y + 2], fill=col)
        d.rectangle([x - 2, y - s, x + 2, y + s], fill=col)


def reveal(img, d, t, t0, key, card=None):
    name, col = RAR[key]
    k = pop(t, t0, 0.25, 0.3)
    sunburst(img, t, 540, 900, 0.45, tint=col)
    stars_around(d, t, 540, 900, col)
    sticker(img, name, 540, 470, 10, col, BLK if key in 'cl' else WHT, angle=-3, scale=pop(t, t0 - 0.3, 0.2, 0.4))
    if card is not None:
        d.rectangle([540 - card.width // 2 - 14, 900 - card.height // 2 - 14,
                     540 + card.width // 2 + 14, 900 + card.height // 2 + 14], fill=col) if k >= 1 else None
        paste(img, card, 540, 900, scale=k, angle=-3 + 6 * (key == 'r'))


def render(t):
    theme = 'gold' if 10.0 <= t < 13.32 else ('red' if 13.32 <= t < 18.24 else 'purple')
    img, d = S.frame(theme, t)
    sh = (0, 0)

    if t < 3.12:
        open_k = ease_out((t - 1.84) / 0.5) if t >= 1.84 else 0
        chest(img, d, 540, 1300, t, open_k, shake=14 if t < 1.84 else 0)
        sticker(img, 'LOT DESTOCKAGE', 540, 1600, 7, YEL, BLK, scale=pop(t, 0.1, 0.2, 0.4))
        big3d(img, 'LOOT BOX', 540, 560, 14, YEL, scale=pop(t, 0.0, 0.18, 0.4))
        if t >= 1.84:
            sticker(img, '?', 540, 900, 16, WHT, BLK, angle=8 * math.sin(t * 8), scale=pop(t, 1.9, 0.2, 0.5))
    elif t < 5.44:
        reveal(img, d, t, 3.79, 'c', CARDS['c'])
    elif t < 7.6:
        reveal(img, d, t, 6.21, 'r', CARDS['r'])
    elif t < 10.0:
        reveal(img, d, t, 8.45, 'e', CARDS['e'])
    elif t < 13.32:
        if t < 11.8:
            chest(img, d, 540, 1300, t, 0 if t < 11.08 else ease_out((t - 11.08) / 0.4), col=(200, 150, 30),
                  shake=18 if t < 11.08 else 0)
            sticker(img, 'LEGENDAIRE', 540, 470, 10, (255, 200, 40), BLK, angle=-3, scale=pop(t, 10.16, 0.2, 0.4))
        else:
            fr = Image.open(os.path.join(SCR, 'clips2', 'v6vest', V6[min(len(V6) - 1, int((t - 11.8) * 30) + 20)]))
            reveal(img, d, t, 11.8, 'l', polaroid(fr, 380))
            sticker(img, 'LE LOT ENTIER', 540, 1420, 9, WHT, BLK, angle=3, scale=pop(t, 12.0))
            sh = shake_amt(t, 11.8, 0.3, 16)
    elif t < 18.24:
        place(img, char_img('floco', 'idle', 12), 230, 1700, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 230, 1700 - 330)
        chest(img, d, 680, 1500, t, ease_out((t - 14.4) / 0.4) if t >= 14.4 else 0, col=(90, 90, 100))
        sticker(img, 'SA BOX', 680, 1780, 6, GREY, BLK)
        for i, s_ in enumerate((15.44, 16.2, 16.92)):
            if t >= s_:
                x = 240 + i * 300
                paste(img, FAKE, x, 800, scale=pop(t, s_, 0.2, 0.3), angle=(-6, 4, -2)[i])
                sticker(img, '1:1', x + 60, 980, 9, RED, WHT, angle=-10, scale=pop(t, s_ + 0.08))
        if t >= 15.44:
            sticker(img, 'COMMUN', 540, 470, 8, GREY, BLK, scale=pop(t, 15.44))
    else:
        for i, (k_, c) in enumerate(CARDS.items()):
            paste(img, c, 200 + i * 340, 860, scale=0.62, angle=(-5, 3, -2)[i])
            sticker(img, RAR[k_][0], 200 + i * 340, 1100, 5, RAR[k_][1], BLK if k_ == 'c' else WHT)
        sticker(img, "T'AURAIS PRIS QUOI ?", 540, 1330, 8, YEL, BLK, angle=-3, scale=pop(t, 18.24, 0.2, 0.4))
        sticker(img, 'COMMENTE', 540, 1480, 7, WHT, BLK, scale=pop(t, 18.6))
        if t >= 19.86:
            sticker(img, 'BIP', 540, 1680, 16, BLK, WHT, angle=-4, scale=pop(t, 19.86, 0.12, 0.4))
            sh = shake_amt(t, 19.86, 0.25, 10)

    caption(img, d, t, 0.0, "J'AI OUVERT UN LOT DESTOCKAGE", 8, 196, {'DESTOCKAGE': YEL}, cps=60, end=1.82)
    caption(img, d, t, 1.84, 'VOILA CE QUI EST TOMBE', 9, 196, end=3.1)
    caption(img, d, t, 3.12, 'COMMUN : JOGGING NIKE RUNNING', 8, 196, {'COMMUN': GREY}, end=5.42)
    caption(img, d, t, 5.44, 'RARE : LA VESTE DE TRAIL', 9, 196, {'RARE': (70, 150, 255)}, end=7.58)
    caption(img, d, t, 7.6, 'EPIQUE : LE T-SHIRT TOKYO', 9, 196, {'EPIQUE': (190, 90, 255)}, end=9.98)
    caption(img, d, t, 10.0, 'ET LEGENDAIRE...', 10, 196, {'LEGENDAIRE...': YEL}, end=11.78)
    caption(img, d, t, 11.8, 'LE LOT ENTIER !', 10, 196, {'ENTIER': YEL}, end=13.3)
    caption(img, d, t, 13.32, 'LE FLOCO A OUVERT SA BOX : 1:1, 1:1, 1:1', 8, 196, {'1:1': RED, '1:1,': RED}, end=18.22)
    caption(img, d, t, 18.24, "DIS-MOI CE QUE T'AURAIS PRIS, FILS DE", 8, 196, {'FILS': YEL})

    for s_ in (3.79, 6.21, 8.45, 11.8):
        if s_ <= t < s_ + 0.12: overlay(img, WHT, 170)
    return finish(img, sh)


def plan():
    ev(0.0, 'slam')
    for i in range(6): ev(0.2 + i * 0.27, 'tick')
    ev(1.84, 'sparkle'); ev(3.5, 'drain'); ev(3.79, 'pop'); ev(5.9, 'drain'); ev(6.21, 'crit')
    ev(8.1, 'drain'); ev(8.45, 'crit'); ev(10.0, 'alarm')
    for i in range(4): ev(10.2 + i * 0.22, 'tick')
    ev(11.08, 'sparkle'); ev(11.8, 'crit'); ev(12.0, 'pop')
    ev(13.32, 'whoosh'); ev(14.4, 'thud')
    for s_ in (15.44, 16.2, 16.92): ev(s_, 'blip', pitch=0.6)
    ev(18.24, 'menu'); ev(18.6, 'pop')
    ev(19.86, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
