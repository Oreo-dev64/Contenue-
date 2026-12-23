"""Singe X7 - La seule regle du singe : jamais payer le prix fort."""
from kit30 import *

V = Native('x_regle', 12.1, [
    (0, {'bg': 'clip:v8c', 'mon': ('suit', 790, 1560, 560, 0.3)}),
    (2.16, {'bg': 'blur:v8b', 'prod': 'aero', 'ph': 860, 'price': ('PRIX FORT', None, 2.5, 3.36), 'pp': (540, 600)}),
    (4.0, {'bg': 'clip:v8a', 'big': ('JAMAIS', 4.0, YEL), 'shake': [4.0]}),
    (4.88, {'bg': 'clip:v6jog', 'big': ('NIKE', 5.36, WHITE)}),
    (6.16, {'bg': 'clip:v2lot', 'big': ('SURTOUT', 6.16, YEL), 'shake': [6.16]}),
    (7.92, {'bg': 'clip:v6vest', 'mon': ('cap', 790, 1560, 560, 8.0), 'big': ('?? €', 9.0, YEL)}),
], top="LA SEULE RÈGLE|DU SINGE")

if __name__ == '__main__':
    V.run()
