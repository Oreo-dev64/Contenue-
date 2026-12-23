"""Singe X8 - Avant / apres."""
from kit30 import *

V = Native('x_avant', 12.3, [
    (0, {'bg': 'blur:v8a', 'prod': 'jog_old', 'ph': 900, 'mon': ('cap', 820, 1580, 520, 1.6)}),
    (3.2, {'bg': 'blur:v6vest', 'prod': 'kset', 'ph': 1000, 'py': 820, 'mon': ('shaka', 820, 1580, 520, 4.2)}),
    (6.4, {'bg': 'clip:v2lot', 'shake': [6.84]}),
    (7.52, {'bg': 'clip:v8b', 'price': ('PRIX BOUTIQUE', None, 7.6, 8.4), 'pp': (540, 600)}),
    (9.6, {'bg': 'clip:v6vest', 'mon': ('suit', 790, 1560, 560, 9.7), 'big': ('PROFIL', 11.08, YEL)}),
], top="AVANT  →  APRÈS")

if __name__ == '__main__':
    V.run()
