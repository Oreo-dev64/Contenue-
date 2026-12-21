"""Singe 04 - Le singe te regarde payer 280 € un ensemble sur Vinted. Il juge."""
from kit26 import *

V = Promo('s_juge', 11.0, [
    (0, 'hook', {'lines': ['LE SINGE', 'TE REGARDE', 'PAYER 280 €'], 'acc': ('280', '€'), 'sz': 140, 'meme': 'cap',
                 'mpos': (540, 1150), 'mh': 840, 'mrot': -4}),
    (2.48, 'price', {'key': 'rd', 'price': '280 €', 'ts': 2.55}),
    (4.08, 'slam', {'lines': [('IL JUGE.', 210, YEL)], 'y': 330, 'meme': 'shaka', 'mpos': (540, 1100), 'mh': 940,
                    'mrot': 5}),
    (5.08, 'hero', {'key': 'rd'}),
    (7.6, 'auth', {'key': 'rd', 't_auth': 7.6, 't_dest': 8.48}),
    (9.4, 'cta', {'keys': ['rd']}),
], singe=True)

if __name__ == '__main__':
    V.run()
