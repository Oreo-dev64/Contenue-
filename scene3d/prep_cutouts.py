"""Clean rembg cut-outs: hard alpha, keep main blob, optional crop, straighten (PCA), trim."""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

SCR = '/tmp/claude-0/s/855199242303/scratchpad'
SRC = os.path.join(SCR, 'cut')
DST = os.path.join(SCR, 'items')
os.makedirs(DST, exist_ok=True)
# name: (source, crop box fraction or None)
ITEMS = {
    'veste_motifs': ('v8_32', None),
    'jog_running': ('v8_20', None),
    'jog_quadrille': ('v8_13', None),
    'jog_graphique': ('v8_17', (0.0, 0.0, 0.41, 1.0)),
    'jog_gris': ('v8_17', (0.5, 0.0, 1.0, 1.0)),
    'veste_trail': ('v8_27', None),
}


def clean(im, box):
    if box:
        w, h = im.size
        im = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
    a = np.array(im)
    m = a[..., 3] > 140
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_opening(m, iterations=2)
    a[..., 3] = (ndimage.gaussian_filter(m.astype(float), 1.0) * 255).astype(np.uint8)
    out = Image.fromarray(a)
    ys, xs = np.nonzero(m)
    pts = np.stack([xs - xs.mean(), ys - ys.mean()])
    ev, evec = np.linalg.eigh(np.cov(pts))
    vx, vy = evec[:, 1]
    ang = np.degrees(np.arctan2(vx, vy))  # deviation of main axis from vertical
    if ang > 90: ang -= 180
    if ang < -90: ang += 180
    if abs(ang) > 4:
        out = out.rotate(-ang, resample=Image.BICUBIC, expand=True)
    return out.crop(out.getbbox()), ang


for name, (src, box) in ITEMS.items():
    im = Image.open(os.path.join(SRC, src + '.png')).convert('RGBA')
    out, ang = clean(im, box)
    out.save(os.path.join(DST, name + '.png'))
    print(name, out.size, round(float(ang), 1))
