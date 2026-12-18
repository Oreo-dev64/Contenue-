"""Video 41 (~22 s): 'T'aimes le running ? 4 pieces dans ce carton' - software-3D dresser scene, items fly
from the box onto numbered hangers, camera close-ups, counter 1/4..4/4, comment CTA, loops back to the start."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine3d import *

DUR = 22.3
VO = os.path.join(SCR, 'dl_vo10', 'pack.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'pack.mp4'))
events = []
ev = lambda t, n, **k: events.append((t, n, k))

BOX = (-0.7, -0.55)  # cx, cz
CHAR = (0.35, -0.45)
MOI = PX.char_img('moi', 'idle', 12)
MOI_UP = PX.char_img('moi', 'arms_up', 12)
MOI_PT = PX.char_img('moi', 'point', 12)
# name, height (world), launch time, label, tags [(t, text)]
PIECES = [('veste_motifs', 1.05, 2.52, 'VESTE NIKE A MOTIFS', [(5.4, 'AVEC CAPUCHE')]),
          ('jog_running', 1.45, 6.12, 'JOGGING RUNNING', [(8.35, 'BAS COTELE'), (8.88, 'BANDES REFLECHISSANTES')]),
          ('jog_quadrille', 1.4, 10.2, 'JOGGING QUADRILLE', [(12.12, 'MOTIF QUADRILLE')]),
          ('jog_graphique', 1.4, 12.92, 'JOGGING GRAPHIQUE', [(15.36, 'LOGO ORANGE')])]
FLY = 0.8
HANG_TOP = RAIL_Y - 0.17

WIDE = ((0.0, 1.75, 4.6), (0.0, 1.45, -0.6), 52)
INTRO = ((-0.15, 1.35, 2.6), (-0.2, 0.75, -0.6), 52)


def close(i):
    x = HANG_X[i]
    return ((x * 0.7 + 0.12, 1.95, 1.05), (x, 2.12, RAIL_Z), 50)


KEYS = [(0.0,) + INTRO, (2.3,) + INTRO, (2.9,) + WIDE]
for i, (nm, h, t0, lab, tags) in enumerate(PIECES):
    KEYS.append((t0 + FLY * 0.55,) + close(i))
    end = PIECES[i + 1][2] - 0.05 if i < 3 else 16.05
    KEYS.append((end,) + close(i))
KEYS += [(16.9,) + WIDE, (21.5,) + WIDE, (DUR,) + INTRO]


def piece_pos(i, t):
    """Returns (center, yaw, roll, height) or None if not launched yet."""
    nm, h, t0, lab, tags = PIECES[i]
    if t < t0: return None
    k = min(1.0, (t - t0) / FLY)
    e = smooth(k)
    hx = HANG_X[i]
    end = (hx, HANG_TOP - h / 2, RAIL_Z + 0.05)
    start = (BOX[0], 0.35, BOX[1])
    x = start[0] + (end[0] - start[0]) * e
    z = start[2] + (end[2] - start[2]) * e
    y = start[1] + (end[1] - start[1]) * e + math.sin(k * math.pi) * 1.2
    yaw = (1 - e) * 2 * math.pi * 1.0
    sway = math.sin((t - t0 - FLY) * 3.2) * 0.06 * math.exp(-(t - t0 - FLY) * 1.2) if k >= 1 else 0
    return (x, y, z), yaw, sway, h


def render(t):
    cam = cam_at(KEYS, t)
    img = background()
    spotlight(img, cam, 0, 3.7, -2.0, r=1.9, a=120)
    draw_floor_grid(img, cam, t)
    spotlight(img, cam, 0, 0.02, -1.0, col=(40, 120, 255), r=1.6, a=70)
    shadow(img, cam, BOX[0], BOX[1], 0.5, 0.5, 140)
    shadow(img, cam, CHAR[0], CHAR[1], 0.3, 0.2, 120)
    fr = Frame(cam)
    door = smooth((t - 2.3) / 0.6) if t < DUR - 0.6 else smooth((DUR - t) / 0.6)
    dresser(fr, t, door_open=door)
    for i, x in enumerate(HANG_X):
        hanger(fr, x)
    flap = 0.25 + 0.75 * smooth((t - 0.2) / 0.5) if t < DUR - 0.5 else 1.0
    shake = math.sin(t * 60) * 0.02 if 1.0 < t < 2.4 else 0.0
    box(fr, BOX[0], BOX[1], flap=flap, shake=shake)
    # items: in the intro they peek out of the box
    for i in range(4):
        p = piece_pos(i, t)
        nm, h = PIECES[i][0], PIECES[i][1]
        if p is None:
            if t < 2.52:
                bob = 0.04 * math.sin(t * 4 + i)
                fr.sprite(item(nm), (BOX[0] - 0.22 + i * 0.15, 0.82 + bob + (i % 2) * 0.08, BOX[1] - 0.1 + i * 0.02),
                          h * 0.62, roll=(i - 1.5) * 0.25, bias=0.0)
            continue
        c, yaw, roll, hh = p
        fr.sprite(item(nm), c, hh, yaw=yaw, roll=roll, bias=-0.05)
    pose = MOI_UP if (t < 2.4 or 16.9 < t < 19.1) else (MOI_PT if t >= 19.1 else MOI)
    jump = abs(math.sin(t * 7)) * 0.08 if t < 2.4 or 16.9 < t < 19.1 else 0
    fr.sprite(pose, (CHAR[0], jump, CHAR[1]), 0.95, anchor='bottom', bias=-0.02)
    fr.draw(img)
    numbers(img, cam, t)
    dust(img, cam, t)
    img = bloom(img, 0.45)
    vignette(img)
    hud(img, t)
    # glitch on transitions
    g = 0
    for s_ in (2.4, 16.05):
        if s_ <= t < s_ + 0.25: g = 1 - (t - s_) / 0.25
    if t > DUR - 0.25: g = (t - (DUR - 0.25)) / 0.25
    img = glitch(img, g)
    return finish(img)


def active_piece(t):
    idx = None
    for i, (nm, h, t0, lab, tags) in enumerate(PIECES):
        if t >= t0: idx = i
    return idx


def hud(img, t):
    if t < 2.52:
        glow_text(img, "T'AIMES", 540, 190, 13)
        glow_text(img, 'LE RUNNING ?', 540, 310, 13)
        if t >= 1.09:
            tag_box(img, '4 PIECES DEDANS', 540, 470, 6, scale=PX.pop(t, 1.09))
        return
    if t < 16.05:
        i = active_piece(t)
        nm, h, t0, lab, tags = PIECES[i]
        if t >= t0 + 0.5:
            glow_text(img, lab, 540, 190, 9)
        counter(img, i + 1 if t >= t0 + FLY else i, 4, 540, 300)
        cur = [x for x in tags if t >= x[0]]
        for j, (ts, tx) in enumerate(cur):
            tag_box(img, tx, 540, 1500 + j * 110, 6, scale=PX.pop(t, ts))
        return
    if t < 19.12:
        glow_text(img, 'TOUT CA...', 540, 190, 12)
        counter(img, 4, 4, 540, 330)
        if t >= 16.85:
            tag_box(img, 'SORTI DES MAGASINS', 540, 1560, 7, scale=PX.pop(t, 16.85))
        if t >= 18.13:
            tag_box(img, 'AUTHENTIQUE', 540, 1690, 8, bg=(30, 170, 80), scale=PX.pop(t, 18.13))
        return
    glow_text(img, 'TU PRENDS', 540, 190, 12)
    glow_text(img, 'LAQUELLE ?', 540, 310, 12, col=(255, 255, 255))
    if t >= 20.64:
        glow_text(img, 'DONNE-MOI SON NUMERO', 540, 470, 7, col=(90, 240, 130), glowc=(40, 200, 90))


def numbers(img, cam, t):
    if t < 2.9: return
    for i, x in enumerate(HANG_X):
        (sx, sy), z = cam.proj((x, RAIL_Y + 0.17, RAIL_Z))
        if z < 3.2: continue
        px = max(3, min(9, int(26 / z)))
        on = t >= 20.64
        blink = 19.4 + i * 0.25 <= t < 19.65 + i * 0.25
        PX.sticker(img, str(i + 1), sx, sy, px, (40, 200, 90) if on else ((255, 214, 64) if blink else (15, 20, 40)),
                   (255, 255, 255) if not blink else (12, 10, 24))


def plan():
    ev(0.2, 'pop'); ev(1.0, 'tick'); ev(1.09, 'menu'); ev(2.4, 'cut'); ev(2.42, 'whoosh')
    for i, (nm, h, t0, lab, tags) in enumerate(PIECES):
        ev(t0, 'whoosh'); ev(t0 + FLY, 'pop'); ev(t0 + FLY + 0.02, 'thud')
        ev(t0 + 0.5, 'blip', pitch=1.0 + i * 0.15)
        for ts, tx in tags: ev(ts, 'pop')
    ev(16.05, 'cut'); ev(16.1, 'whoosh'); ev(16.85, 'pop'); ev(18.13, 'sparkle'); ev(18.15, 'crit')
    ev(19.12, 'menu')
    for i in range(4): ev(19.4 + i * 0.25, 'blip', pitch=0.9 + i * 0.2)
    ev(20.64, 'sparkle'); ev(DUR - 0.3, 'whoosh')


if __name__ == '__main__':
    plan()
    PX.render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
