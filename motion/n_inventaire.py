"""Singe N08 - Inventaire: x1 Aeroswift, x1 Berlin, x1 ensemble."""
from kit28 import *

V = Motion('g_inventaire', 12.3, [
    (0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('INVENTAIRE', 130, INK, LIME), ('DU SINGE', 120)], 'meme': 'cap', 'mpos': (540, 1100), 'mh': 480, 'mt': 0.6, 'mrot': 5}),
    (1.68, 'product', {'theme': 'cream', 'tag': 'x1', 'name': 'AEROSWIFT', 'nsz': 110, 'key': 'aero'}),
    (3.04, 'product', {'theme': 'orange', 'tag': 'x1', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin', 'dcol': CREAM}),
    (4.0, 'product', {'theme': 'pink', 'tag': 'x1', 'name': 'RUNNING DIVISION', 'nsz': 80, 'key': 'rd', 'dcol': CREAM}),
    (5.92, 'head', {'theme': 'lime', 'y': 330, 'lines': [('DES PIÈCES', 110), ("D'ORIGINE", 140, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1100), 'mh': 480, 'mt': 6.4, 'mrot': -5}),
    (8.88, 'choice', {'theme': 'cream', 'q': 'LE MÊME ?', 'qsz': 130, 'opts': ['OUI', 'CARRÉMENT'], 't_sel': 9.3}),
    (10.24, 'cta', {'theme': 'ink', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
