"""Singe 03 - Le singe a fait le calcul: Berlin 70 € on Vinted, 30 € less for him."""
from kit26 import *

V = Promo('s_calcul', 11.0, [
    (0, 'hook', {'lines': ['LE SINGE', 'A FAIT', 'LE CALCUL'], 'acc': ('CALCUL',), 'sz': 150, 'meme': 'cap',
                 'mpos': (540, 1150), 'mh': 860, 'mrot': 5}),
    (1.68, 'price', {'key': 'berlin', 'price': '70 €', 'ts': 2.77}),
    (4.44, 'minus', {'key': 'berlin', 'old': '70 €', 'new': '−30 €', 'sub': 'POUR LE SINGE', 'ts': 5.48}),
    (6.68, 'auth', {'key': 'berlin', 't_auth': 6.75}),
    (7.56, 'slam', {'lines': [('MÊME UN SINGE', 130, WHITE), ('A COMPRIS', 150, YEL)], 'y': 300, 'stagger': 0.3,
                    'meme': 'selfie', 'mpos': (540, 1100), 'mh': 940, 'mrot': -5}),
    (9.08, 'cta', {'keys': ['berlin']}),
], singe=True)

if __name__ == '__main__':
    V.run()
