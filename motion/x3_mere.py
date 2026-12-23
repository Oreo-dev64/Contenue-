"""Singe X3 - Ta mere quand tu lui dis que ton jogging coute 130 EUR."""
from kit30 import *

V = Native('x_mere', 11.3, [
    (0, {'bg': 'clip:v6jog', 'price': ('130 €', 'TON JOGGING', 2.24, None)}),
    (3.52, {'bg': 'blur:v8a', 'mon': ('cap', 540, 1000, 900, 3.52), 'shake': [3.52, 4.72]}),
    (6.0, {'bg': 'clip:v2lot', 'mon': ('suit', 790, 1560, 560, 6.2)}),
    (7.68, {'bg': 'clip:v8c', 'big': ('SECRET', 7.68, YEL), 'shake': [7.68]}),
    (8.56, {'bg': 'clip:v6vest', 'mon': ('shaka', 790, 1560, 560, 8.6), 'big': ('ABONNE-TOI', 8.6, WHITE)}),
], top="TA MÈRE QUAND|ELLE VOIT LE PRIX")

if __name__ == '__main__':
    V.run()
