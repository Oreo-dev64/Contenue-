"""Monkey batch N12-N21: kit28 look plus real-photo scenes (customer haul photo, cut-out set), a zoom on a
cut-out, numbered lists, a 2x2 wardrobe grid, a price-guess card, a year flip, snowfall, and the
"tape Sidorf Plug" browser outro from n_tuto (with its key and click sounds)."""
import functools
import math
import os
import numpy as np
from PIL import Image, ImageDraw
from kit28 import *
from kit28 import mixer, SR
from kit24 import CUTS
from n_tuto import browser, packs, cursor, ripple, QUERY, inter

HAUL = os.path.join(SCR, 'haul')
ITEMS = os.path.join(SCR, 'items')
CUTS['kset'] = os.path.join(HAUL, 'kr_set2.png')
CUTS['jog_old'] = os.path.join(HAUL, 'jog_old.png')
for _n in ('jog_graphique', 'jog_gris', 'jog_quadrille', 'jog_running', 'veste_motifs', 'veste_trail', 'ua_holo'):
    CUTS[_n] = os.path.join(ITEMS, _n + '.png')

NAMES = {'aero': 'AEROSWIFT', 'tokyo': 'TOKYO', 'berlin': 'BERLIN', 'rd_top': 'LA VESTE', 'rd': 'RUNNING DIVISION',
         'kset': "L'ENSEMBLE", 'jog_graphique': 'JOGGING', 'veste_trail': 'VESTE TRAIL'}


@functools.lru_cache(None)
def photo_card(path, w, crop=None):
    im = Image.open(path).convert('RGB')
    if crop: im = im.crop(crop)
    h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    pad = 26
    card = rrect(w + 2 * pad, h + 2 * pad + 70, WHITE, 30).copy()
    card.paste(im, (pad, pad))
    return card


@functools.lru_cache(None)
def zoom_cut(key, box, h):
    p = Image.open(CUTS[key]).convert('RGBA')
    W0, H0 = p.size
    c = p.crop((int(box[0] * W0), int(box[1] * H0), int(box[2] * W0), int(box[3] * H0)))
    s = h / c.height
    return c.resize((round(c.width * s), h), Image.LANCZOS)


# ------------------------------------------------------------------ new kinds
def k_photo(self, img, t, t0, a, th):
    bg, acc, tx = th
    if a.get('tag'):
        put(img, tag(a['tag'], tx, bg, 40), 540, 210, spring(t - t0 - 0.05, 12, 7))
    card = photo_card(a['path'], a.get('w', 760), a.get('crop'))
    s = spring(t - t0 - 0.1, 8, 5)
    rot = a.get('rot', -3) * (1 - 0.3 * math.sin(t * 1.2))
    put(img, card, 540, a.get('cy', 860), s * (1 + 0.02 * (t - t0)), rot)
    if a.get('stamp') and t >= a['st']:
        p = spring(t - a['st'], 12, 6)
        put(img, tag(a['stamp'], acc if acc != bg else INK, bg if acc != bg else CREAM, 56), 760, 1330, p * 1.0, 8)


def k_zoom(self, img, t, t0, a, th):
    bg, acc, tx = th
    put(img, tag(a['tag'], tx, bg, 50), 540, 230, spring(t - t0 - 0.05, 12, 7))
    s = spring(t - t0 - 0.05, 8, 6)
    disc(img, 540, 820, 420 * s, a.get('dcol', acc))
    ring(img, 540, 820, 470 * s, 8, tx, dashes=26, rot=t * 0.05, a=0.6)
    z = 0.92 + 0.08 * eo(k(t, t0, 1.2))
    im = zoom_cut(a['key'], tuple(a['box']), a.get('h', 860))
    put(img, im, 540, 820 + 8 * math.sin(2 * t), spring(t - t0 - 0.15, 9, 6) * z, a.get('rot', 0))


def k_list(self, img, t, t0, a, th):
    bg, acc, tx = th
    line(img, t, t0 + 0.05, a['title'], a.get('tsz', 96), tx, 260, a.get('hl'))
    for j, (txt, tj) in enumerate(a['rows']):
        s = spring(t - tj, 10, 6)
        if s <= 0: continue
        y = a.get('y0', 520) + j * a.get('gap', 270)
        last = j == len(a['rows']) - 1
        col = acc if last and acc != bg else mix(bg, tx, 0.1)
        fg = (bg if last and acc != bg else tx)
        if last and acc in (bg,): fg = tx
        x = 540 + (1 - min(1, s)) * 800
        card = rrect(960, 220, col, 50).copy()
        num = word_im(str(j + 1), 110, fg)
        dd = ImageDraw.Draw(card)
        dd.ellipse([24, 24, 196, 196], fill=fg)
        n2 = word_im(str(j + 1), 110, col)
        card.alpha_composite(n2, (110 - n2.width // 2, 110 - n2.height // 2))
        lab = word_im(txt, fit_size(txt, 56, 600), fg)
        card.alpha_composite(lab, (230, 110 - lab.height // 2))
        put(img, card, x, y)
        if not last and not a.get('nocross') and t >= tj + 0.45:                              # red cross on the mistakes
            p = eo(k(t, tj + 0.45, 0.2))
            d = ImageDraw.Draw(img)
            cx, cy, r = 960, y, 44 * p
            d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=RED, width=16)
            d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=RED, width=16)


def k_grid(self, img, t, t0, a, th):
    bg, acc, tx = th
    line(img, t, t0 + 0.05, a['title'], a.get('tsz', 88), tx, 230, a.get('hl'))
    slots = [(285, 640), (795, 640), (285, 1150), (795, 1150)]
    cols = [acc, PINK, ORANGE, LIME]
    for j, (key, tj) in enumerate(zip(a['keys'], a['times'])):
        x, y = slots[j]
        s = spring(t - tj, 9, 6)
        if s <= 0: continue
        put(img, rrect(460, 460, cols[j % 4] if cols[j % 4] != bg else CREAM, 50), x, y, s)
        put(img, product(key, 360), x, y - 10 + 6 * math.sin(2 * t + j), spring(t - tj - 0.08, 9, 6))
        nm = a.get('names', {}).get(key, NAMES.get(key, key.upper()))
        put(img, tag(nm, INK, CREAM, 30), x, y + 200, spring(t - tj - 0.2, 12, 7))


def k_guess(self, img, t, t0, a, th):
    bg, acc, tx = th
    line(img, t, t0 + 0.05, a.get('title', 'DEVINE COMBIEN'), 96, tx, 300, a.get('hl'))
    s = spring(t - t0 - 0.15, 8, 5)
    put(img, product(a['key'], 620), 540, 840 + 10 * math.sin(2 * t), s, -4)
    q = '?? €' if (t * 2.5) % 1 < 0.7 else '   €'
    st = price_sticker(q, 'CHEZ LE SINGE', INK, LIME)
    put(img, st, 700, 1200, spring(t - t0 - 0.35, 11, 6), -6)


def k_comment(self, img, t, t0, a, th):
    bg, acc, tx = th
    line(img, t, t0 + 0.05, a.get('title', 'TON PRIX'), 110, tx, 320)
    line(img, t, t0 + 0.2, a.get('sub', 'EN COMMENTAIRE'), 84, INK, 450, LIME)
    s = spring(t - t0 - 0.25, 9, 6)
    w, h = 900, 250
    b = rrect(w, h, WHITE, 60).copy()
    d = ImageDraw.Draw(b)
    d.ellipse([30, 50, 180, 200], fill=mix(acc, WHITE, 0.3) if acc != WHITE else PINK)
    d.text((215, 52), 'toi', font=inter(36, 'SemiBold'), fill=(100, 100, 110))
    msg = a.get('msg', 'Je dis .. €')
    txt = msg[:int(k(t, t0 + 0.5, a.get('td', 0.8)) * len(msg))]
    d.text((215, 110), txt + ('|' if (t * 2) % 1 < 0.5 else ''), font=inter(58, 'Bold'), fill=INK)
    put(img, b, 540, 820, s)
    hp = spring(t - t0 - 1.1, 12, 5)
    if hp > 0:                                                   # heart pop
        hx, hy = 880, 720
        disc(img, hx - 26 * hp, hy, 34 * hp, RED)
        disc(img, hx + 26 * hp, hy, 34 * hp, RED)
        ImageDraw.Draw(img).polygon([(hx - 60 * hp, hy + 10 * hp), (hx + 60 * hp, hy + 10 * hp), (hx, hy + 78 * hp)], fill=RED)


def k_year(self, img, t, t0, a, th):
    bg, acc, tx = th
    tf = a.get('tf', t0 + 0.8)
    s = spring(t - t0 - 0.05, 9, 6)
    disc(img, 540, 640, 380 * s, mix(bg, tx, 0.1))
    ring(img, 540, 640, 420 * s, 10, acc, dashes=30, rot=t * 0.08)
    base = word_im('202', 230, tx)
    p = eio(k(t, tf, 0.35))
    d6 = word_im('6', 230, tx)
    d7 = word_im('7', 230, acc)
    tw = base.width + d7.width
    x0 = 540 - tw // 2
    lay = Image.new('RGBA', (W, 400), (0, 0, 0, 0))
    lay.alpha_composite(base, (x0, 100))
    hh = d6.height
    lay.alpha_composite(d6, (x0 + base.width, int(100 - p * hh)))
    lay.alpha_composite(d7, (x0 + base.width, int(100 + (1 - p) * hh)))
    m = Image.new('L', (W, 400), 0)
    ImageDraw.Draw(m).rectangle([0, 100, W, 100 + hh], fill=255)
    lay.putalpha(Image.fromarray(np.minimum(np.array(lay.getchannel('A')), np.array(m))))
    put(img, lay, 540, 640, s)
    if t >= tf:                                                   # confetti burst
        rng = np.random.default_rng(5)
        q = t - tf
        d = ImageDraw.Draw(img)
        for j in range(70):
            ang = rng.uniform(0, 2 * math.pi); sp = rng.uniform(300, 900)
            x = 540 + math.cos(ang) * sp * q
            y = 640 + math.sin(ang) * sp * q + 600 * q * q
            c = [LIME, PINK, ORANGE, CREAM, BLUE][j % 5]
            r = 10
            d.rectangle([x - r, y - r / 2, x + r, y + r / 2], fill=c)
    y = 1120
    for j, ln in enumerate(a.get('lines', [])):
        hh2 = word_im('A', fit_size(ln[0], ln[1]), tx).height
        line(img, t, a.get('lt', t0 + 0.2) + 0.5 * j, ln[0], ln[1], (ln[2] if len(ln) > 2 else None) or tx,
             y + hh2 // 2, ln[3] if len(ln) > 3 else None)
        y += int(hh2 * 1.1)


def k_score(self, img, t, t0, a, th):
    bg, acc, tx = th
    put(img, tag(a['tag'], tx, bg, 40), 540, 230, spring(t - t0 - 0.05, 12, 7))
    s = spring(t - t0 - 0.05, 8, 6)
    disc(img, 540, 820, 380 * s, a.get('dcol', acc))
    if a.get('key'):
        put(img, product(a['key'], a.get('ph', 700)), 540, 820 + 8 * math.sin(2 * t), spring(t - t0 - 0.15, 9, 6), -3)
    elif a.get('smeme'):
        put(img, sticker(a['smeme'], 600), 540, 820 + 8 * math.sin(2 * t), spring(t - t0 - 0.15, 9, 6), 4)
    if t >= a['ts']:
        p = spring(t - a['ts'], 11, 5)
        put(img, price_sticker(a['score'], 'NOTE DU SINGE', a.get('scol', RED)), 760, 1200, p * 1.15, -7)


def k_duel(self, img, t, t0, a, th):
    bg, acc, tx = th
    line(img, t, t0 + 0.05, a.get('q', 'IL MET QUOI ?'), 100, tx, 240)
    sel = a['tsel']
    for j, (x, tj) in enumerate([(285, a['t1']), (795, a['t2'])]):
        s = spring(t - tj, 9, 6)
        if s <= 0: continue
        won = j == 1 and t >= sel
        lost = j == 0 and t >= sel
        card = rrect(470, 820, (LIME if won else mix(bg, tx, 0.12)), 50)
        put(img, card, x, 860, s * (1 + 0.04 * math.sin(math.pi * k(t, sel, 0.25)) if won else s))
        if j == 0:
            st = sticker(a['left'], 560)
            if lost:
                g = st.convert('LA').convert('RGBA'); g.putalpha(st.getchannel('A')); st = g
            put(img, st, x, 830, spring(t - tj - 0.08, 9, 6))
        else:
            put(img, product(a['right'], 560), x, 830, spring(t - tj - 0.08, 9, 6))
        put(img, tag(a['labels'][j], INK, CREAM, 30), x, 1210, spring(t - tj - 0.2, 12, 7))
        if lost:
            p = eo(k(t, sel, 0.25)); d = ImageDraw.Draw(img); r = 150 * p
            d.line([(x - r, 860 - r), (x + r, 860 + r)], fill=RED, width=22)
            d.line([(x - r, 860 + r), (x + r, 860 - r)], fill=RED, width=22)
        if won:
            put(img, tag('CHOIX DU SINGE', PINK, INK, 34), x, 450, spring(t - sel, 12, 6), 5)


Motion.k_score = k_score
Motion.k_duel = k_duel
Motion.k_photo = k_photo
Motion.k_zoom = k_zoom
Motion.k_list = k_list
Motion.k_grid = k_grid
Motion.k_guess = k_guess
Motion.k_comment = k_comment
Motion.k_year = k_year
Motion.k_browser = browser
Motion.k_packs = packs


def snow(img, t, seed=2):
    rng = np.random.default_rng(seed)
    d = ImageDraw.Draw(img)
    for j in range(90):
        x0 = rng.uniform(0, W); sp = rng.uniform(90, 260); r = rng.uniform(4, 11); ph = rng.uniform(0, H)
        y = (ph + sp * t) % (H + 40) - 20
        x = x0 + 30 * math.sin(t * 1.3 + j)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 230))


def rain(img, t, seed=4):
    rng = np.random.default_rng(seed)
    d = ImageDraw.Draw(img)
    for j in range(110):
        x0 = rng.uniform(-200, W); sp = rng.uniform(1400, 2200); ph = rng.uniform(0, H)
        y = (ph + sp * t) % (H + 100) - 50
        x = x0 + 0.25 * y % W
        d.line([(x, y), (x - 14, y + 56)], fill=(210, 225, 255, 200), width=4)


class _NoCaps:
    def draw(self, *a): pass


class M29(Motion):
    def render(self, t):
        i = 0
        for j, sc in enumerate(self.scenes):
            if t >= sc[0]: i = j
        if self.scenes[i][2].get('nocaps'):
            c, self.caps = self.caps, _NoCaps()
            try:
                return Motion.render(self, t)
            finally:
                self.caps = c
        return Motion.render(self, t)

    def scene_img(self, i, t):
        img = Motion.scene_img(self, i, t)
        if self.scenes[i][2].get('snow'):
            snow(img, t)
        if self.scenes[i][2].get('rain'):
            rain(img, t)
        return img

    def sfx(self):
        out = Motion.sfx(self)
        n = len(out)
        rng = np.random.default_rng(3)

        def put_sig(t0, sig, g):
            i = int(t0 * SR); j = min(n, i + len(sig))
            if j > i: out[i:j] += sig[:j - i] * g

        def key():
            m = int(0.03 * SR); x = np.arange(m) / SR
            return rng.standard_normal(m) * np.exp(-x * 220)

        def click():
            m = int(0.05 * SR); x = np.arange(m) / SR
            return (np.sin(2 * np.pi * 2200 * x) + rng.standard_normal(m) * 0.5) * np.exp(-x * 160)

        def blip(f=1000):
            m = int(0.1 * SR); x = np.arange(m) / SR
            return np.sin(2 * np.pi * (f - 5000 * x) * x) * np.exp(-x * 30)

        for t0, kind, a in self.scenes:
            if kind == 'browser':
                for c in range(len(QUERY)):
                    put_sig(a['t_type'] + c * (a['t_type_end'] - a['t_type']) / len(QUERY), key(), 0.35)
                put_sig(a['t_enter'], click(), 0.35)
                put_sig(a['t_click'], click(), 0.35)
            if kind == 'packs':
                for tj in a['times']: put_sig(tj, blip(), 0.12)
                put_sig(a['t_pick'], click(), 0.35)
            if kind in ('list', 'grid'):
                for tj in [r[1] for r in a['rows']] if kind == 'list' else a['times']:
                    put_sig(tj, blip(900), 0.13)
            if kind == 'year':
                put_sig(a.get('tf', t0 + 0.8), blip(1600), 0.15)
            if kind == 'score':
                put_sig(a['ts'], blip(1400), 0.16)
            if kind == 'duel':
                for tj in (a['t1'], a['t2']): put_sig(tj, blip(900), 0.13)
                put_sig(a['tsel'], click(), 0.4)
            if kind == 'photo' and a.get('stamp'):
                put_sig(a['st'], click(), 0.4)
        return out


def outro(t0, theme='blue', pose='selfie'):
    """'tape Sidorf Plug' browser outro starting at t0 (needs ~2.6 s)."""
    return (t0, 'browser', dict(step='TAPE SIDORF PLUG', theme=theme, t_type=t0 + 0.25, t_type_end=t0 + 1.05,
                                t_enter=t0 + 1.25, t_results=t0 + 1.4, t_click=t0 + 2.2, pose=pose))
