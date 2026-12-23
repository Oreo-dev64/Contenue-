"""Singe X1 - Le singe ouvre son colis : un, deux, six pantalons."""
from kit30 import *

V = Native('x_colis', 13.0, [
    (0, {'bg': 'img:colis', 'mon': ('selfie', 790, 1560, 560, 0.3)}),
    (2.08, {'bg': 'clip:v6jog', 'big': ('1', 2.1, WHITE)}),
    (3.2, {'bg': 'clip:v8b', 'big': ('2', 3.2, WHITE)}),
    (4.4, {'bg': 'clip:v8c', 'big': ('6', 4.4, YEL), 'shake': [4.4]}),
    (5.44, {'bg': 'clip:v2lot', 'big': ('NIKE', 5.76, WHITE)}),
    (6.56, {'bg': 'blur:v8a', 'prod': 'aero', 'ph': 860, 'price': ('PRIX BOUTIQUE', None, 6.9, 8.16), 'pp': (540, 600), 'mon': ('suit', 790, 1560, 560, 8.16)}),
    (9.12, {'bg': 'img:colis', 'big': ('1 · 2 · 3 ?', 10.4, YEL), 'mon': ('shaka', 790, 1560, 560, 9.2)}),
], top="CE QUE LE SINGE|A REÇU AUJOURD'HUI")

if __name__ == '__main__':
    V.run()
