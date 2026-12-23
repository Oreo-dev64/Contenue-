"""Singe X6 - Les gens qui paient 280 EUR un ensemble Nike."""
from kit30 import *

V = Native('x_gens', 11.0, [
    (0, {'bg': 'blur:v6vest', 'prod': 'rd', 'ph': 900, 'price': ('280 €', 'UN ENSEMBLE', 0.92, None)}),
    (3.76, {'bg': 'blur:v8a', 'mon': ('cap', 540, 1000, 880, 3.8), 'shake': [4.8]}),
    (5.44, {'bg': 'clip:v2lot', 'big': ('JAMAIS', 6.76, YEL), 'shake': [6.76]}),
    (7.96, {'bg': 'clip:v6vest', 'mon': ('shaka', 790, 1560, 560, 8.0), 'big': ('PROFIL', 9.8, YEL)}),
], top="CEUX QUI PAIENT 280 €|UN ENSEMBLE NIKE")

if __name__ == '__main__':
    V.run()
