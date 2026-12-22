"""Singe W9 - Ce que le singe prend pour courir 5 km."""
from kit29 import *

V = M29('w_sac', 12.9, [
    (0, 'head', {'theme': 'lime', 'y': 300, 'lines': [('CE QUE LE SINGE', 90), ('PREND POUR', 110), ('5 KM', 200, LIME, BLUE)], 'meme': 'suit', 'mpos': (540, 1200), 'mh': 400, 'mt': 0.5, 'mrot': 5}),
    (2.88, 'list', {'theme': 'cream', 'title': 'DANS LE SAC', 'hl': LIME, 'nocross': True, 'y0': 430, 'gap': 150,
                    'rows': [('SA MONTRE', 2.88), ('SES ÉCOUTEURS', 3.76), ('SA BOUTEILLE', 4.88), ('SON TÉLÉPHONE', 5.84), ('UNE VESTE', 6.88), ('UNE BANANE', 7.76)], 'nocaps': True, 'pose': 'cap'}),
    (8.72, 'head', {'theme': 'red', 'y': 300, 'lines': [('BREF…', 130), ('IL PART EN', 110), ('VOYAGE', 160, RED, CREAM)], 'meme': 'selfie', 'mpos': (540, 1200), 'mh': 400, 'mt': 9.6, 'mrot': -5}),
    (10.72, 'head', {'theme': 'orange', 'y': 560, 'lines': [('ET TOI, TU', 130), ('PRENDS QUOI ?', 130, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
