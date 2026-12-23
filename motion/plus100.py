"""103 - Si t'as payé ton pantalon Nike plus de 100 €, ne regarde pas cette vidéo."""
from kit26 import *

V = Promo('plus100', 11.3, [
    (0, 'hook', {'lines': ["T'AS PAYÉ TON", 'NIKE +100 € ?', 'REGARDE PAS'], 'acc': ('+100', '€', '?'),
                 'key': 'aero'}),
    (4.32, 'hero', {'key': 'aero'}),
    (5.4, 'hero', {'key': 'tokyo'}),
    (6.12, 'hero', {'key': 'berlin'}),
    (6.667, 'auth', {'key': 'rd', 't_dest': 7.52}),
    (8.48, 'slam', {'lines': [('SANS PAYER', 130, WHITE), ('LE PRIX VINTED', 130, RED)], 'key': 'aero',
                    'stagger': 0.45}),
    (9.88, 'cta', {}),
])

if __name__ == '__main__':
    V.run()
