"""Singe N06 - Game over: 70 € le Berlin, le singe 30 € en dessous."""
from kit28 import *

V = Motion('g_gameover', 11.1, [
    (0, 'head', {'theme': 'red', 'y': 300, 'lines': [('GAME', 190), ('OVER', 190, RED, CREAM)], 'meme': 'suit', 'mpos': (540, 1120), 'mh': 460, 'mt': 0.5, 'mrot': -5}),
    (1.2, 'product', {'theme': 'cream', 'tag': 'CHEZ UN REVENDEUR', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin', 'price': '70 €', 'ts': 1.76, 'pcol': RED, 'sub': 'TU AS PAYÉ'}),
    (4.52, 'product', {'theme': 'lime', 'tag': 'LE SINGE', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin', 'price': '-30 €', 'ts': 5.96, 'pcol': BLUE, 'sub': 'EN DESSOUS'}),
    (7.36, 'head', {'theme': 'blue', 'y': 380, 'lines': [('NEUF', 180, INK, LIME), ("D'ORIGINE", 120)], 'meme': 'shaka', 'mpos': (540, 1110), 'mh': 460, 'mt': 7.7, 'mrot': 5}),
    (8.96, 'choice', {'theme': 'pink', 'q': 'REJOUER ?', 'qsz': 120, 'opts': ['OUI', 'NON'], 't_sel': 9.4}),
    (9.89, 'cta', {'theme': 'orange', 'meme': 'cap', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
