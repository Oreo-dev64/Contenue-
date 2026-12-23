"""Build a hologram texture (outline + faint seam lines + scanlines) from a cut-out's shape.
Only the garment's shape and seams are kept: no photo pixels are shown."""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageOps


def hologram(cut_path, out_path, col=(80, 200, 255)):
    im = Image.open(cut_path).convert('RGBA')
    im = im.crop(im.getbbox())
    a = im.getchannel('A').point(lambda v: 255 if v > 128 else 0)
    w, h = im.size
    # body fill: dark translucent blue
    fill = Image.new('RGBA', (w, h), (10, 40, 90, 150)); fill.putalpha(a.point(lambda v: v * 150 // 255))
    # outline
    edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(7)), a.filter(ImageFilter.MinFilter(5)))
    # seams from luminance edges inside the mask (faint)
    g = ImageOps.grayscale(im.convert('RGB')).filter(ImageFilter.GaussianBlur(1.2)).filter(ImageFilter.FIND_EDGES)
    g = g.point(lambda v: 255 if v > 22 else 0)
    g = ImageChops.multiply(g, a.filter(ImageFilter.MinFilter(9)))
    seams = Image.new('RGBA', (w, h), col + (255,)); seams.putalpha(g.point(lambda v: v * 110 // 255))
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    out.alpha_composite(fill)
    # scanlines
    sl = np.zeros((h, w), np.uint8); sl[::6, :] = 60
    sc = Image.new('RGBA', (w, h), col + (255,)); sc.putalpha(ImageChops.multiply(Image.fromarray(sl), a))
    out.alpha_composite(sc)
    out.alpha_composite(seams)
    glow = Image.new('RGBA', (w, h), col + (255,)); glow.putalpha(edge.filter(ImageFilter.GaussianBlur(4)))
    out.alpha_composite(glow)
    line = Image.new('RGBA', (w, h), (210, 245, 255, 255)); line.putalpha(edge)
    out.alpha_composite(line)
    pad = 20
    o2 = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); o2.alpha_composite(out, (pad, pad))
    o2.save(out_path)


if __name__ == '__main__':
    hologram(sys.argv[1], sys.argv[2])
