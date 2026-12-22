"""Monkey tutorial: open a browser, search "Sidorf Plug", click the first result, pick a pack.
No voice-over yet (ElevenLabs down): on-screen text, keyboard and click SFX."""
import functools
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit28 import *
from kit28 import mixer, SR

QUERY = 'sidorf plug'
FD = '/usr/share/fonts/opentype/inter/'
GREY = (95, 99, 104)
LINK = (26, 13, 171)
LINE = (218, 220, 224)


@functools.lru_cache(None)
def inter(sz, w='Regular'):
    return ImageFont.truetype(FD + f'Inter-{w}.otf', sz)


def cursor(img, x, y, press=0.0):
    s = 1 - 0.15 * press
    pts = [(0, 0), (0, 62), (16, 48), (28, 74), (40, 68), (28, 43), (48, 43)]
    big = [(x + px * 1.3 * s, y + py * 1.3 * s) for px, py in pts]
    d = ImageDraw.Draw(img)
    d.polygon(big, fill=WHITE, outline=INK, width=4)


def ripple(img, x, y, t, tc):
    if tc <= t < tc + 0.6:
        p = eo(k(t, tc, 0.6))
        ring(img, x, y, 20 + 90 * p, 8, BLUE, a=1 - p)


def step_tag(img, t, t0, txt, bg, fg):
    put(img, tag(txt, bg, fg, 40), 540, 150, spring(t - t0 - 0.05, 12, 7))


def browser(self, img, t, t0, a, th):
    bg, acc, tx = th
    step_tag(img, t, t0, a['step'], INK, LIME)
    s = spring(t - t0 - 0.05, 8, 6)
    X0, Y0, BW, BH = 70, 260, 940, 1100
    win = Image.new('RGBA', (BW, BH), (0, 0, 0, 0))
    d = ImageDraw.Draw(win)
    d.rounded_rectangle([0, 0, BW - 1, BH - 1], 36, fill=WHITE)
    d.rounded_rectangle([0, 0, BW - 1, 150], 36, fill=(232, 234, 237))
    d.rectangle([0, 110, BW - 1, 150], fill=(232, 234, 237))
    for j, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse([34 + j * 40, 26, 58 + j * 40, 50], fill=c)
    d.rounded_rectangle([170, 14, 470, 62], 14, fill=WHITE)
    d.text((192, 24), 'Nouvel onglet', font=inter(24, 'Medium'), fill=(60, 64, 67))
    d.rounded_rectangle([30, 78, BW - 30, 136], 29, fill=WHITE)
    typed_n = int(len(QUERY) * k(t, a['t_type'], a['t_type_end'] - a['t_type']))
    typed = QUERY[:typed_n]
    res = t >= a['t_results']
    d.text((60, 92), (typed if res else 'Rechercher ou saisir une adresse'), font=inter(26),
           fill=(32, 33, 36) if res else (128, 134, 139))
    if not res:
        # home page: logo word + big search box
        lw = inter(92, 'Bold')
        d.text((BW // 2, 400), 'Recherche', font=lw, fill=BLUE, anchor='mm')
        d.rounded_rectangle([70, 500, BW - 70, 610], 55, fill=WHITE, outline=LINE, width=3)
        mx, my = 130, 555
        d.ellipse([mx - 18, my - 18, mx + 10, my + 10], outline=GREY, width=5)
        d.line([mx + 6, my + 6, mx + 22, my + 22], fill=GREY, width=6)
        ft = inter(44, 'Medium')
        d.text((175, 555), typed, font=ft, fill=(32, 33, 36), anchor='lm')
        if a['t_type'] - 0.4 <= t and (t * 2.2) % 1 < 0.6:
            cx = 175 + (ft.getlength(typed) if typed else 0) + 4
            d.rectangle([cx, 527, cx + 4, 583], fill=(32, 33, 36))
        bt = t >= a['t_enter'] - 0.15 and t < a['t_results']
        d.rounded_rectangle([BW // 2 - 170, 680, BW // 2 + 170, 760], 14,
                            fill=(210, 216, 255) if bt else (241, 243, 244))
        d.text((BW // 2, 720), 'Rechercher', font=inter(32, 'Medium'), fill=(60, 64, 67), anchor='mm')
    else:
        d.rounded_rectangle([40, 180, BW - 40, 270], 45, fill=WHITE, outline=LINE, width=3)
        d.text((90, 225), QUERY, font=inter(38, 'Medium'), fill=(32, 33, 36), anchor='lm')
        d.line([40, 300, BW - 40, 300], fill=LINE, width=2)
        hov = t >= a['t_click'] - 0.5
        rows = [('Sidorf Plug', 'Choisis ton pack : Running, Essentiel, Luxe, Premium.', True),
                (None, None, False), (None, None, False)]
        y = 340
        for j, (ttl, sn, real) in enumerate(rows):
            p = eo(k(t, a['t_results'] + 0.12 * j, 0.35))
            if p <= 0:
                y += 250; continue
            yy = y + int((1 - p) * 40)
            if real:
                if hov:
                    d.rounded_rectangle([30, yy - 20, BW - 30, yy + 220], 24, fill=(238, 242, 255))
                d.ellipse([60, yy, 116, yy + 56], fill=INK)
                d.text((88, yy + 28), 'S', font=inter(32, 'Bold'), fill=LIME, anchor='mm')
                d.text((136, yy + 2), 'Sidorf Plug', font=inter(28, 'Medium'), fill=(32, 33, 36))
                d.text((136, yy + 36), 'Site du pack', font=inter(22), fill=GREY)
                d.text((60, yy + 80), ttl, font=inter(52, 'SemiBold'), fill=LINK)
                if hov:
                    d.line([60, yy + 146, 60 + inter(52, 'SemiBold').getlength(ttl), yy + 146], fill=LINK, width=3)
                d.text((60, yy + 160), sn, font=inter(27), fill=GREY)
            else:
                d.ellipse([60, yy, 116, yy + 56], fill=LINE)
                d.rounded_rectangle([136, yy + 10, 420, yy + 36], 13, fill=LINE)
                d.rounded_rectangle([60, yy + 86, 640, yy + 130], 22, fill=(225, 228, 240))
                d.rounded_rectangle([60, yy + 156, 820, yy + 180], 12, fill=(236, 237, 240))
            y += 250
    sc = 0.6 + 0.4 * s
    put(img, win, 540, Y0 + BH // 2 + 30, sc)
    # pointer path
    if t >= a['t_results']:
        p = eio(k(t, a['t_results'] + 0.3, a['t_click'] - a['t_results'] - 0.4))
        x = 900 + (330 - 900) * p
        y = 1350 + (Y0 + 30 + 420 + 110 - 1350) * p
        cursor(img, x, y, float(a['t_click'] <= t < a['t_click'] + 0.15))
        ripple(img, x, y, t, a['t_click'])
    elif t >= a['t_enter'] - 0.7:
        p = eio(k(t, a['t_enter'] - 0.7, 0.55))
        x = 880 + (560 - 880) * p
        y = 1500 + (Y0 + 30 + 720 - 1500) * p
        cursor(img, x, y, float(a['t_enter'] <= t < a['t_enter'] + 0.15))
        ripple(img, x, y, t, a['t_enter'])
    if a.get('label') and t >= a['t_label']:
        put(img, tag(a["label"], INK, LIME, 44), 600, 1525, spring(t - a['t_label'], 11, 6))


PACKS = [('PACK RUNNING', ORANGE, INK, ['Contact running', 'Site d\'achat running', 'Groupe privé']),
         ('PACK ESSENTIEL', BLUE, CREAM, ['Contact essentiel', 'Groupe privé']),
         ('PACK LUXE', INK, CREAM, ['Plateforme d\'achat luxe', 'Contact luxe', 'Groupe privé']),
         ('PACK PREMIUM', LIME, INK, ['Les 3 packs réunis', 'Groupe privé'])]


@functools.lru_cache(None)
def pack_card(j, on):
    name, col, fg, items = PACKS[j]
    w, h = 940, 262
    c = rrect(w, h, col, 44).copy()
    d = ImageDraw.Draw(c)
    if on:
        d.rounded_rectangle([3, 3, w - 4, h - 4], 42, outline=PINK, width=8)
    nm = word_im(name, 50, fg)
    c.alpha_composite(nm, (44, 26))
    fi = inter(34, 'SemiBold')
    y = 106
    for it in items:
        d.ellipse([48, y + 10, 66, y + 28], fill=fg)
        d.text((86, y), it, font=fi, fill=fg)
        y += 48
    return c


def packs(self, img, t, t0, a, th):
    bg, acc, tx = th
    step_tag(img, t, t0, a['step'], INK, LIME)
    line(img, t, t0 + 0.1, 'CHOISIS TON PACK', 80, tx, 270)
    for j in range(4):
        tj = a['times'][j]
        s = spring(t - tj, 9, 6)
        if s <= 0: continue
        on = j == 3 and t >= a['t_pick']
        pr = 1 - 0.05 * math.sin(math.pi * k(t, a['t_pick'], 0.2)) if j == 3 else 1
        x = 540 + (1 - min(1, s)) * (700 if j % 2 else -700)
        put(img, pack_card(j, on), x, 500 + j * 290, pr)
        if j == 3 and t >= a['t_pick']:
            put(img, tag('LE + COMPLET', PINK, INK, 30), 820, 500 + j * 290 - 125, spring(t - a['t_pick'], 12, 6), 6)
    if t >= a['times'][3] + 0.4:
        p = eio(k(t, a['times'][3] + 0.4, a['t_pick'] - a['times'][3] - 0.5))
        x, y = 980 + (760 - 980) * p, 1620 + (1400 - 1620) * p
        cursor(img, x, y, float(a['t_pick'] <= t < a['t_pick'] + 0.15))
        ripple(img, x, y, t, a['t_pick'])


Motion.k_browser = browser
Motion.k_packs = packs

S_BROWSER = dict(step='ÉTAPE 1 · TAPE SIDORF PLUG', theme='blue', t_type=3.4, t_type_end=4.4, t_enter=4.6,
                 t_results=4.75, t_click=5.6, label='CLIQUE SUR LE 1ER LIEN', t_label=4.8, pose='selfie')
S_PACKS = dict(step='ÉTAPE 2', theme='cream', times=[7.36, 8.24, 9.28, 10.4], t_pick=11.4, pose='suit')

V = Motion('tuto_plug', 16.4, [
    (0, 'head', {'theme': 'ink', 'y': 560, 'pose': 'shaka',
                 'lines': [('TU VEUX', 120), ('MES CONTACTS ?', 120, INK, LIME), ('TUTO EN 2 ÉTAPES', 60)]}),
    (1.3, 'browser', S_BROWSER),
    (6.1, 'packs', S_PACKS),
    (14.2, 'cta', {'theme': 'lime', 'lines': [('TAPE', 110), ('SIDORF PLUG', 120, LIME, INK)], 'key': 'aero',
                   'pose': 'rock'}),
])


def sfx():
    out = Motion.sfx(V)
    _, add = None, None
    n = len(out)

    def put_sig(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g

    rng = np.random.default_rng(3)

    def key():
        m = int(0.03 * SR)
        x = np.arange(m) / SR
        return rng.standard_normal(m) * np.exp(-x * 220)

    def click():
        m = int(0.05 * SR)
        x = np.arange(m) / SR
        return (np.sin(2 * np.pi * 2200 * x) + rng.standard_normal(m) * 0.5) * np.exp(-x * 160)

    a = S_BROWSER
    for c in range(len(QUERY)):
        put_sig(a['t_type'] + c * (a['t_type_end'] - a['t_type']) / len(QUERY), key(), 0.35)
    put_sig(a['t_enter'], click(), 0.35)
    put_sig(a['t_click'], click(), 0.35)
    put_sig(S_PACKS['t_pick'], click(), 0.35)
    for tj in S_PACKS['times']:
        m = int(0.1 * SR); x = np.arange(m) / SR
        put_sig(tj, np.sin(2 * np.pi * (1000 - 5000 * x) * x) * np.exp(-x * 30), 0.12)
    return out


V.sfx = sfx

if __name__ == '__main__':
    V.run()
