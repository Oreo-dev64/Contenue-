"""Singe X2 - Ce pantalon coute 130 EUR chez les revendeurs... le singe sait ou chercher."""
from kit30 import *

V = Native('x_secret', 11.4, [
    (0, {'bg': 'blur:v6jog', 'prod': 'aero', 'ph': 900, 'price': ('130 €', 'CHEZ LES REVENDEURS', 1.04, None)}),
    (3.04, {'bg': 'clip:v8b', 'mon': ('suit', 790, 1560, 560, 3.2)}),
    (4.96, {'bg': 'clip:v8a', 'big': ('RICHE ?', 5.0, WHITE), 'mon': ('cap', 790, 1560, 560, 5.92), 'shake': [5.92]}),
    (6.56, {'bg': 'clip:v2lot', 'shake': [7.44]}),
    (8.24, {'bg': 'clip:v6vest', 'mon': ('shaka', 790, 1560, 560, 8.4), 'big': ('PROFIL', 9.5, YEL)}),
], top="IL S'HABILLE EN NIKE|SANS PAYER LE PRIX FORT")

if __name__ == '__main__':
    V.run()
