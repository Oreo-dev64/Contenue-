"""Singe 05 - Pourquoi le singe est toujours frais ? Il a le plan."""
from kit26 import *

V = Promo('s_plan', 10.9, [
    (0, 'hook', {'lines': ['POURQUOI LE', 'SINGE EST', 'TOUJOURS FRAIS ?'], 'acc': ('FRAIS', '?'), 'sz': 130,
                 'meme': 'suit', 'mpos': (540, 1150), 'mh': 860, 'mrot': 4}),
    (2.053, 'hero', {'key': 'aero'}),
    (3.2, 'hero', {'key': 'tokyo'}),
    (4.0, 'hero', {'key': 'berlin'}),
    (4.8, 'slam', {'lines': [('IL A LE PLAN', 150, YEL)], 'y': 330, 'meme': 'selfie', 'mpos': (540, 1100), 'mh': 940,
                   'mrot': -4}),
    (5.653, 'grid', {'keys': ['aero', 'tokyo', 'berlin'], 'green': True}),
    (7.44, 'auth', {'key': 'rd', 't_auth': 7.787}),
    (8.8, 'cta', {}),
], singe=True)

if __name__ == '__main__':
    V.run()
