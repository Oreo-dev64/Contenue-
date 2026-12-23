"""Singe G04 - Game over: 70 € lâchés sur un Berlin chez un revendeur, le singe l'a eu 30 € en dessous."""
from kit27 import *

V = Jeu('g_gameover', 11.1, [
    (0, 'gameover', {'key': 'berlin', 'price': '70 €', 'ts': 1.76, 'sub': 'LÂCHÉS CHEZ UN REVENDEUR'}),
    (4.52, 'item', {'key': 'berlin', 'banner': 'LE SINGE', 'rarity': 'BONNE AFFAIRE', 'rcol': GRN,
                    'ch': 760, 'cy': 700, 'price': '-30 €', 'ts': 5.96, 'sub': 'EN DESSOUS'}),
    (7.36, 'title', {'lines': [('NEUF', 160, GRN), ("D'ORIGINE", 100, WHT)], 'y': 300,
                     'meme': 'shaka', 'mpos': (540, 1020), 'mh': 560, 'mt': 7.9, 'mrot': -5}),
    (8.96, 'menu', {'q': 'REJOUER ?', 'opts': ['OUI', 'NON'], 'sel': 0}),
    (9.89, 'cta', {'meme': 'suit', 'mpos': (290, 980), 'mh': 460, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
