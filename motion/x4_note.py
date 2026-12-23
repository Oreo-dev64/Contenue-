"""Singe X4 - Note l'ensemble du singe sur 10."""
from kit30 import *

V = Native('x_note', 12.1, [
    (0, {'bg': 'blur:v6vest', 'prod': 'kset', 'ph': 1000, 'py': 820}),
    (2.8, {'bg': 'img:set', 'ox': -0.3}),
    (3.84, {'bg': 'clip:v6jog'}),
    (4.88, {'bg': 'blur:v8b', 'prod': 'kset', 'ph': 1000, 'py': 820, 'mon': ('suit', 820, 1580, 520, 5.2)}),
    (6.16, {'bg': 'clip:v2lot', 'big': ('?/10', 6.2, YEL), 'shake': [6.2]}),
    (7.6, {'bg': 'clip:v8a', 'big': ('8+', 8.6, YEL), 'shake': [8.6]}),
    (9.76, {'bg': 'clip:v6vest', 'mon': ('shaka', 790, 1560, 560, 9.8)}),
], top="NOTE CET ENSEMBLE|SUR 10")

if __name__ == '__main__':
    V.run()
