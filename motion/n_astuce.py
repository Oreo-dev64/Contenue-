"""Singe N05 - Jamais le prix fort: son astuce, des fins de séries."""
from kit28 import *

V = Motion('k_astuce', 7.7, [
    (0, 'head', {'theme': 'ink', 'y': 300, 'lines': [('PRIX FORT', 150, INK, ORANGE), ('JAMAIS', 140)], 'meme': 'suit', 'mpos': (540, 1100), 'mh': 480, 'mt': 0.9, 'mrot': 5}),
    (2.8, 'news', {'theme': 'blue', 'title': 'SON ASTUCE', 'smeme': 'cap', 'screen': LIME, 'ticker': 'DES FINS DE SÉRIES NIKE, NEUVES, MOINS CHÈRES'}),
    (3.84, 'trio', {'theme': 'pink', 'label': 'FINS DE SÉRIES', 'keys': ['tokyo', 'berlin', 'aero'], 'times': [4.0, 4.6, 5.3], 'cols': [CREAM, LIME, BLUE]}),
    (6.36, 'cta', {'theme': 'orange', 'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
