"""Discreet profile pointer: pulsing ring on the TikTok avatar spot (right rail) + bouncing arrow.
No platform name, no logo, no link: just points where viewers tap to open the profile."""
import math
from PIL import ImageDraw
from gengine import pop, tag, WHT, YEL, BLK

AV = (995, 1035)  # avatar position on the TikTok right rail (1080x1920)


def pointer(img, t, t0, label=None, col=YEL):
    if t < t0: return
    d = ImageDraw.Draw(img, 'RGBA')
    k = pop(t, t0, 0.25, 0.4)
    cx, cy = AV
    for j in range(3):
        ph = ((t - t0) * 1.4 + j / 3) % 1
        r = int((70 + ph * 90) * k)
        a = int(255 * (1 - ph))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (a,), width=10)
    r = int(70 * k)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (255,), width=12)
    # arrow pointing right at the avatar
    bx = int(820 + math.sin((t - t0) * 9) * 22)
    d.polygon([(bx, cy), (bx - 90, cy - 60), (bx - 90, cy - 24), (bx - 230, cy - 24), (bx - 230, cy + 24),
               (bx - 90, cy + 24), (bx - 90, cy + 60)], fill=col, outline=BLK)
    if label:
        tag(img, label, 470, cy + 150, 54, col, BLK, scale=pop(t, t0 + 0.15), angle=-3)
