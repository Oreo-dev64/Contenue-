"""Singe M14 (motion design, mots simples) - Le singe paye jamais ses Nike au prix fort: son astuce, des fins de séries."""
from kit28 import *

V = Motion('k_astuce', 7.7, [
    (0, 'head', {'theme': 'cream', 'y': 260, 'lines': [('LE SINGE', 110), ('PAYE JAMAIS', 90), ('LE PRIX FORT', 110, CREAM, BLUE)],
                 'meme': 'suit', 'mpos': (540, 1110), 'mh': 460, 'mt': 0.9, 'mrot': 5}),
    (2.8, 'head', {'theme': 'blue', 'y': 380, 'lines': [('SON', 110), ('ASTUCE ?', 160, INK, LIME)],
                   'meme': 'cap', 'mpos': (540, 1080), 'mh': 520, 'mt': 3.1, 'mrot': -5}),
    (3.84, 'trio', {'theme': 'cream', 'label': 'FINS DE SÉRIES', 'keys': ['aero', 'berlin', 'rd'], 'times': [4.0, 4.6, 5.3],
                    'cols': [BLUE, ORANGE, PINK]}),
    (6.36, 'cta', {'theme': 'lime', 'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
