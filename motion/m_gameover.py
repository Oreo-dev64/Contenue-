"""Singe M04 (motion design) - Game over: 70 € lâchés sur un Berlin chez un revendeur, le singe l'a eu 30 € en dessous."""
from kit28 import *

V = Motion('g_gameover', 11.1, [
    (0, 'head', {'theme': 'red', 'y': 560, 'lines': [('GAME', 190), ('OVER', 190, RED, CREAM)]}),
    (1.2, 'product', {'theme': 'cream', 'tag': 'CHEZ UN REVENDEUR', 'name': 'BERLIN', 'nsz': 100, 'key': 'berlin',
                      'price': '70 €', 'ts': 1.76, 'pcol': RED, 'sub': "T'AS LÂCHÉ", 'strike': 3.9}),
    (4.52, 'product', {'theme': 'lime', 'tag': 'LE SINGE', 'name': 'BERLIN', 'nsz': 100, 'key': 'berlin',
                       'price': '-30 €', 'ts': 5.96, 'pcol': BLUE, 'sub': 'EN DESSOUS'}),
    (7.36, 'head', {'theme': 'blue', 'y': 330, 'lines': [('NEUF', 190, INK, LIME), ("D'ORIGINE", 110)],
                    'meme': 'shaka', 'mpos': (540, 1080), 'mh': 520, 'mt': 7.9, 'mrot': -5}),
    (8.96, 'choice', {'theme': 'orange', 'q': 'REJOUER ?', 'qsz': 120, 'opts': ['OUI', 'NON'], 't_sel': 9.5}),
    (9.89, 'cta', {'theme': 'pink', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
