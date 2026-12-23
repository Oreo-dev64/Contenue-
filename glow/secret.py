"""Video 34 (premium, ~30 s): 'Les magasins veulent pas que tu saches ca' - glow + real footage, fast cuts."""
import math, os, random, sys
from PIL import ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo7')
NAME = 'secret'
DUR = 29.8
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME, {'UN UN': '1:1'}))
G = Glow(['red', 'blue', 'gold', 'green'])
HL = {'ÇA.': RED, 'TROP.': RED, 'INVENDUS,': YEL, 'ENTIERS,': YEL, 'EUROPE...': YEL, 'CARTON.': YEL,
      'ÉTIQUETÉES.': GRN, 'RUNNING.': YEL, 'TRAIL.': YEL, 'MAGASINS.': GRN, 'AUTHENTIQUE.': GRN, 'FLOCO,': RED,
      '1:1': RED, 'DÉTEINT': RED, 'DESTOCKAGE...': GRN, 'FLOCO': RED, 'COMMENTAIRE,': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

STILLS_ALL = ['v8_20.jpg', 'v8_27.jpg', 'v8_25.5.jpg', 'v8_13.jpg', 'v6_4.jpg', 'v6_6.jpg', 'v8_9.jpg', 'v8_17.jpg',
              'v8_30.5.jpg', 'v8_32.jpg', 'v6_11.jpg', 'v8_22.5.jpg']
random.seed(7)
RAIN = [(random.choice(STILLS_ALL), random.randrange(80, 1000), random.uniform(0, 1.6), random.uniform(-14, 14))
        for _ in range(22)]
NODES = [(140, 620), (920, 560), (110, 1500), (960, 1450), (300, 1820), (820, 1840), (540, 520)]
FLOCO = PX.char_img('floco', 'idle', 18)


def still_full(img, name, t, t0, z0=1.0, z1=1.12, dim=0.0, pan=0):
    k = max(0.0, min(1.0, (t - t0) / 2.0))
    im = still(name)
    fullscreen(img, im, zoom=z0 + (z1 - z0) * k, dim=dim)


def faded_card(k):
    c = card_c('v8_13.jpg', 440)
    if k <= 0: return c
    rgb = ImageEnhance.Color(c.convert('RGB')).enhance(1 - k)
    rgb = Image.blend(rgb, Image.new('RGB', c.size, (205, 195, 170)), 0.45 * k)
    out = rgb.convert('RGBA'); out.putalpha(c.getchannel('A'))
    return out


def comment_box(img, t, t0):
    if t < t0: return
    k = pop(t, t0, 0.25, 0.15)
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    txt = 'team destockage'
    n = int(max(0, t - t0 - 0.3) * 14)
    d.text((60, 36), txt[:n] + ('|' if int(t * 3) % 2 == 0 else ''), font=font(66), fill=(20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=WHT)
    paste(img, c, 540, 1600, scale=k)


def render(t):
    sh = (0, 0)
    glowc = BLU
    # ---------------- HOOK (whisper)
    if t < 2.16:
        img = Image.new('RGBA', (W, H))
        fr = clip('v2lot', t, 0, start=100).filter(ImageFilter.GaussianBlur(6))
        fullscreen(img, fr, zoom=1.15 - 0.04 * t, dim=0.55)
        d = ImageDraw.Draw(img, 'RGBA')
        big(img, 'CHUT...', 540, 1000, 230, WHT, RED, scale=pop(t, 0.05, 0.3, 0.2))
        tag(img, 'CONFIDENTIEL', 540, 1300, 70, RED, WHT, scale=pop(t, 0.7, 0.18, 0.5), angle=-8)
        if t >= 1.68: sh = PX.shake_amt(t, 1.68, 0.25, 14)
        glowc = RED
    # ---------------- overproduction: cards raining
    elif t < 4.36:
        img, d = G.frame('blue', t)
        for nm, x, dl, a in RAIN:
            y = -300 + (t - 2.16 - dl * 0.6) * 1400
            if y > -300:
                paste(img, card_c(nm, 200), x, min(y, 1500 + (x % 5) * 60), angle=a)
        big(img, 'TROP PRODUIT', 540, 760, 140, WHT, RED, scale=pop(t, 3.84, 0.2, 0.4), angle=-3) if t >= 3.84 else None
        glowc = BLU
    # ---------------- where do unsold go
    elif t < 6.21:
        img, d = G.frame('blue', t)
        big(img, 'INVENDUS', 540, 880, 170, WHT, YEL, scale=pop(t, 4.56, 0.2, 0.3))
        big(img, '?', 540, 1240, 260, YEL, YEL, scale=1 + 0.08 * math.sin(t * 9)) if t < 5.36 else None
        if t >= 5.36:
            tag(img, 'DISPARAISSENT PAS', 540, 1240, 70, GRN, BLK, scale=pop(t, 5.36, 0.2, 0.4), angle=-4)
        glowc = YEL
    # ---------------- lots across Europe -> us
    elif t < 10.0:
        img, d = G.frame('gold', t)
        cx, cy = 540, 1150
        for i, (x, y) in enumerate(NODES):
            s0 = 6.4 + i * 0.22
            if t < s0: continue
            k = ease_out((t - s0) / 0.5)
            d.line([(x, y), (x + (cx - x) * k, y + (cy - y) * k)], fill=(255, 220, 120, 200), width=8)
            d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=YEL)
            # packet travelling
            p = ((t - s0) * 0.9) % 1
            px_, py_ = x + (cx - x) * p, y + (cy - y) * p
            d.rectangle([px_ - 18, py_ - 14, px_ + 18, py_ + 14], fill=(170, 110, 60), outline=BLK, width=3)
        tag(img, 'LOTS ENTIERS', 540, 640, 66, YEL, BLK, scale=pop(t, 6.72), angle=-3)
        if t >= 7.72:
            tag(img, 'PARTOUT EN EUROPE', 540, 760, 50, WHT, BLK, scale=pop(t, 7.72), angle=2)
        if t >= 9.04:
            d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], fill=GRN)
            big(img, 'NOUS', cx, cy, 120, BLK, None, scale=pop(t, 9.04, 0.2, 0.5))
            sh = PX.shake_amt(t, 9.04, 0.25, 12)
        glowc = YEL
    # ---------------- the carton: fast real-footage cuts
    elif t < 15.49:
        img = Image.new('RGBA', (W, H))
        if t < 11.04:
            fullscreen(img, clip('v1box', t, 10.0, start=30), zoom=1.06)
            tag_ = ('REGARDE', YEL)
        elif t < 13.2:
            fullscreen(img, clip('v6vest', t, 11.04, start=0), zoom=1.08 + 0.05 * (t - 11.04))
            tag_ = ('DOUDOUNES SANS MANCHES', YEL)
        elif t < 14.4:
            fullscreen(img, clip('v8a', t, 13.2, start=60), zoom=1.05 + 0.05 * (t - 13.2))
            tag_ = ('JOGGINGS RUNNING', YEL)
        else:
            still_full(img, 'v8_27.jpg', t, 14.4, 1.0, 1.15)
            tag_ = ('VESTES TRAIL', YEL)
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        cut = max([s for s in (10.0, 11.04, 13.2, 14.4) if t >= s])
        tag(img, tag_[0], 540, 1560, 66, tag_[1], BLK, scale=pop(t, cut + 0.05, 0.2, 0.4), angle=-3 if cut != 13.2 else 3)
        if 12.56 <= t < 13.2:
            annotation(img, d, 'ÉTIQUETÉES', 480, 1100, 720, 1380, (t - 12.56) / 0.35)
        glowc = YEL
    # ---------------- all real: grid slam
    elif t < 18.08:
        img, d = G.frame('gold', t)
        for i, nm in enumerate(STILLS_ALL[:9]):
            r, c = divmod(i, 3)
            s0 = 15.49 + i * 0.07
            paste(img, card_c(nm, 270), 200 + c * 340, 700 + r * 430, scale=pop(t, s0, 0.18, 0.3),
                  angle=[-4, 3, -2, 5, -3, 2, -5, 4, -1][i])
        if t >= 16.28:
            tag(img, 'SORTI DES MAGASINS', 540, 1630, 62, WHT, BLK, scale=pop(t, 16.28), angle=-2)
        if t >= 17.12:
            big(img, 'AUTHENTIQUE', 540, 1150, 150, WHT, GRN, scale=pop(t, 17.12, 0.2, 0.4), angle=-4)
            sh = PX.shake_amt(t, 17.12, 0.25, 12)
        glowc = GRN
    # ---------------- meanwhile the floco
    elif t < 23.72:
        img, d = G.frame('red', t)
        paste(img, FLOCO, 270, 1250, scale=pop(t, 18.8, 0.2))
        tag(img, 'GROS FLOCO', 270, 870, 52, RED, WHT, scale=pop(t, 19.68))
        k = max(0.0, min(1.0, (t - 22.24) / 0.9))
        paste(img, faded_card(k), 730, 1150, scale=pop(t, 20.96, 0.25), angle=4)
        if t >= 21.56:
            tag(img, '1:1', 860, 860, 80, RED, WHT, scale=pop(t, 21.56, 0.15, 0.5), angle=10)
        if t >= 22.24:
            tag(img, 'DÉTEINT AU 1ER LAVAGE', 540, 1650, 60, WHT, BLK, scale=pop(t, 22.4), angle=-3)
        glowc = RED
    # ---------------- team destockage vs team floco
    elif t < 27.47:
        img, d = G.frame('blue', t)
        hl = 'l' if 25.52 <= t < 26.44 else ('r' if t >= 26.56 else None)
        d.rectangle([0, 520, 540, 1800], fill=(20, 140, 70, 200 if hl == 'l' else 110))
        d.rectangle([540, 520, W, 1800], fill=(180, 20, 50, 200 if hl == 'r' else 110))
        paste(img, card_c('v6_4.jpg', 330), 270, 1100, scale=pop(t, 23.8, 0.2) * (1.08 if hl == 'l' else 1), angle=-4)
        paste(img, faded_card(1), 810, 1100, scale=pop(t, 23.9, 0.2) * 0.75 * (1.08 if hl == 'r' else 1), angle=4)
        tag(img, 'TEAM DESTOCKAGE', 270, 1530, 44, GRN, BLK, scale=pop(t, 25.32))
        tag(img, 'TEAM FLOCO', 810, 1530, 44, RED, WHT, scale=pop(t, 26.56))
        big(img, 'VS', 540, 1100, 170, YEL, RED, scale=pop(t, 24.6, 0.2, 0.5) * (1 + 0.06 * math.sin(t * 10)))
        glowc = YEL
    # ---------------- CTA comment
    else:
        img, d = G.frame('green', t)
        paste(img, card_c('v6_4.jpg', 360), 540, 1050, angle=-3)
        tag(img, 'JE LIS TOUT', 540, 1380, 66, YEL, BLK, scale=pop(t, 28.48, 0.2, 0.4), angle=3)
        comment_box(img, t, 27.47)
        glowc = GRN

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (2.16, 6.21, 10.0, 11.04, 13.2, 14.4, 15.49, 23.72, 27.47):
        flash(img, t, s_, dur=0.1)
    flash(img, t, 18.08, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.05, 'drain'); ev(0.7, 'slam'); ev(1.68, 'hit')
    ev(2.16, 'whoosh')
    for i in range(10): ev(2.3 + i * 0.15, 'pop')
    ev(3.84, 'slam'); ev(4.56, 'blip', pitch=0.8); ev(5.36, 'crit'); ev(6.21, 'whoosh')
    for i in range(len(NODES)): ev(6.4 + i * 0.22, 'tick')
    ev(9.04, 'slam'); ev(9.06, 'sparkle')
    for s_ in (10.0, 11.04, 13.2, 14.4): ev(s_ - 0.05, 'whoosh'); ev(s_ + 0.05, 'pop')
    ev(12.56, 'tick')
    for i in range(9): ev(15.49 + i * 0.07, 'pop')
    ev(16.28, 'pop'); ev(17.12, 'crit'); ev(18.08, 'ko'); ev(18.8, 'pop'); ev(20.96, 'pop'); ev(21.56, 'slam')
    ev(22.24, 'drain'); ev(23.72, 'whoosh'); ev(24.6, 'slam'); ev(25.32, 'blip', pitch=1.4); ev(26.56, 'blip', pitch=0.6)
    ev(27.47, 'menu')
    for i in range(15): ev(27.8 + i * 0.07, 'tick')
    ev(28.48, 'sparkle')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
