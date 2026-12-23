"""108 - Le secret des runners bien sapés ? Ils payent pas le prix Vinted."""
from kit26 import *

V = Promo('secret', 9.6, [
    (0, 'hook', {'lines': ['LE SECRET DES', 'RUNNERS', 'BIEN SAPÉS ?'], 'acc': ('SECRET',), 'key': 'tokyo'}),
    (1.92, 'slam', {'lines': [('ILS PAYENT PAS', 120, WHITE), ('LE PRIX VINTED', 130, YEL)], 'key': 'aero',
                    'stagger': 0.5}),
    (3.6, 'hero', {'key': 'aero'}),
    (4.64, 'hero', {'key': 'tokyo'}),
    (5.36, 'hero', {'key': 'berlin'}),
    (6.08, 'auth', {'key': 'rd', 't_dest': 7.04}),
    (7.92, 'cta', {}),
])

if __name__ == '__main__':
    V.run()
