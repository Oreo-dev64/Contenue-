"""Pixel sprites: the two characters and props."""
from PIL import Image

HERO = [
    "....kkkkkkkk....",
    "...kHHHHHHHHk...",
    "..kHHHHHHHHHHk..",
    "..kHHsssssHHHk..",
    "..kHssssssssHk..",
    "..ksseesseessk..",
    "..kssssssssssk..",
    "..ksssssmmsssk..",
    "...kssssssssk...",
    ".....kssssk.....",
    "..kkWWWWWWWWkk..",
    ".kWWWWWnnWWWWWk.",
    ".kWWWWWWWWWWWWk.",
    "kWWkWWWWWWWWkWWk",
    "kWWkWWWWWWWWkWWk",
    "kWWkWWWWWWWWkWWk",
    "kssknWWWWWWnkssk",
    ".kk.kWWWWWWk.kk.",
    "....kWWWkWWWk...",
    "....kWWWkWWWk...",
    "....kWWWkWWWk...",
    "....kWWWkWWWk...",
    "...kknnkkknnkk..",
    "...kkkkk.kkkkk..",
]

PALETTES = {
    'moi': {'k': (20, 18, 30), 'H': (92, 58, 34), 's': (236, 186, 140), 'e': (20, 18, 30),
            'm': (170, 80, 70), 'W': (244, 244, 248), 'n': (170, 255, 60)},
    'floco': {'k': (20, 18, 30), 'H': (24, 22, 26), 's': (214, 160, 118), 'e': (20, 18, 30),
              'm': (170, 80, 70), 'W': (140, 146, 158), 'n': (235, 60, 80)},
}


def character(kind, px, pose='idle'):
    """Return RGBA image of a character. pose: idle | point | arms_up."""
    pal = PALETTES[kind]
    rows = [list(r) for r in HERO]
    extra = 6 if pose == 'point' else 0
    w = len(rows[0]) + extra
    h = len(rows)
    img = Image.new('RGBA', (w * px, h * px), (0, 0, 0, 0))
    px_put = img.load()

    def put(x, y, col):
        for dy in range(px):
            for dx in range(px):
                px_put[x * px + dx, y * px + dy] = col + (255,)

    if pose == 'point':
        # remove right arm (cols 13-15, rows 13-17) and draw horizontal arm
        for r in range(13, 18):
            for c in range(13, 16):
                rows[r][c] = '.'
        rows[16][12] = 'k'
    if pose == 'arms_up':
        for r in range(13, 18):
            for c in (0, 1, 2, 3, 12, 13, 14, 15):
                rows[r][c] = '.'
        rows[13][3] = 'k'; rows[13][12] = 'k'
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                put(x, y, pal[ch])
    if pose == 'point':
        k, W, s = pal['k'], pal['W'], pal['s']
        for x in range(12, 21):
            put(x, 11, k); put(x, 14, k)
            put(x, 12, W if x < 19 else s); put(x, 13, W if x < 19 else s)
        put(21, 12, k); put(21, 13, k)
    if pose == 'arms_up':
        k, W, s = pal['k'], pal['W'], pal['s']
        for y in range(4, 11):
            for x in (0, 1, 2):
                put(x, y, W if 0 < x < 3 else k)
            for x in (13, 14, 15):
                put(x, y, W if 13 <= x < 15 else k)
            put(0, y, k); put(3, y, k) if y > 6 else None
            put(15, y, k); put(12, y, k) if y > 6 else None
        for x in (1, 2): put(x, 3, s); put(x, 2, k)
        for x in (13, 14): put(x, 3, s); put(x, 2, k)
    return img


BOX = [
    "kkkkkkkkkkkkkkkkkk",
    "kbbbbbbbbbbbbbbbbk",
    "kbbbbbbbttbbbbbbbk",
    "kkkkkkkkttkkkkkkkk",
    "kBBBBBBBttBBBBBBBk",
    "kBBBBBBBBBBBBBBBBk",
    "kBBBwwwwwwwwwBBBBk",
    "kBBBwkkkkkkkwBBBBk",
    "kBBBwwwwwwwwwBBBBk",
    "kBBBBBBBBBBBBBBBBk",
    "kBBBBBBBBBBBBBBBBk",
    "kkkkkkkkkkkkkkkkkk",
]
BOX_PAL = {'k': (40, 24, 14), 'b': (214, 160, 96), 'B': (186, 130, 72), 't': (230, 210, 170),
           'w': (250, 250, 250)}


def sprite(rows, pal, px):
    w, h = len(rows[0]), len(rows)
    img = Image.new('RGBA', (w * px, h * px), (0, 0, 0, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != '.':
                d.rectangle([x * px, y * px, (x + 1) * px - 1, (y + 1) * px - 1], fill=pal[ch] + (255,))
    return img


def box(px):
    return sprite(BOX, BOX_PAL, px)


if __name__ == '__main__':
    for r in HERO:
        assert len(r) == 16, r
    for r in BOX:
        assert len(r) == 18, r
    out = Image.new('RGBA', (900, 300), (30, 30, 60, 255))
    x = 10
    for kind in ('moi', 'floco'):
        for pose in ('idle', 'point', 'arms_up'):
            im = character(kind, 8, pose)
            out.alpha_composite(im, (x, 10))
            x += im.width + 10
    out.alpha_composite(box(6), (10, 220))
    out.save('/tmp/claude-0/s/855199242303/scratchpad/sprites.png')
