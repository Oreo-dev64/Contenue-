"""Singe 01 - Toi vs le singe: Aeroswift 130 € on Vinted vs the monkey's déstockage plan."""
from kit26 import *

M = dict(mpos=(540, 1080), mh=940)
V = Promo('s_toi', 11.6, [
    (0, 'hook', {'lines': ['TOI', 'VS', 'LE SINGE'], 'acc': ('SINGE',), 'sz': 150, 'meme': 'shaka', 'mpos': (540, 1150),
                 'mh': 860, 'mrot': 6}),
    (1.2, 'price', {'key': 'aero', 'price': '130 €', 'ts': 1.92, 'sub': 'TOI, SUR VINTED'}),
    (3.68, 'slam', {'lines': [('LE SINGE', 170, YEL)], 'y': 330, 'meme': 'selfie', 'mrot': -5, **M}),
    (4.667, 'auth', {'key': 'aero', 't_dest': 5.84, 't_auth': 7.72}),
    (8.52, 'slam', {'lines': [('SOIS PAS PLUS', 120, WHITE), ("BÊTE QU'UN SINGE", 120, YEL)], 'y': 300, 'stagger': 0.4,
                    'meme': 'cap', 'mrot': 5, **M}),
    (10.04, 'cta', {'keys': ['aero']}),
], singe=True)

if __name__ == '__main__':
    V.run()
