"""Singe W4 - Le singe dit oui ou non."""
from kit29 import *

V = M29('w_ouinon', 15.6, [
    (0, 'head', {'theme': 'ink', 'y': 560, 'lines': [('OUI', 200, INK, LIME), ('OU NON ?', 160, INK, RED)], 'pose': 'suit'}),
    (2.48, 'head', {'theme': 'lime', 'y': 300, 'lines': [('COURIR AVEC', 100), ('DE LA MUSIQUE', 100), ('OUI !', 170, LIME, BLUE)], 'meme': 'selfie', 'mpos': (540, 1170), 'mh': 420, 'mt': 4.1, 'mrot': -5}),
    (4.72, 'head', {'theme': 'red', 'y': 300, 'lines': [('COURIR', 110), ('EN JEAN', 140), ('NON. JAMAIS.', 120, RED, CREAM)], 'meme': 'cap', 'mpos': (540, 1170), 'mh': 420, 'mt': 6.0, 'mrot': 8}),
    (7.6, 'product', {'theme': 'lime', 'tag': 'TENUE ASSORTIE', 'name': 'OUI, OUI, OUI', 'nsz': 110, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'shaka'}),
    (10.96, 'head', {'theme': 'cream', 'y': 300, 'lines': [('COURIR SANS', 100), ("S'ÉCHAUFFER", 120), ('ON EN PARLE ?', 100, CREAM, RED)], 'meme': 'suit', 'mpos': (540, 1170), 'mh': 420, 'mt': 12.6, 'mrot': 5}),
    (13.68, 'head', {'theme': 'orange', 'y': 560, 'lines': [('TOI, TU', 130), ('DIS QUOI ?', 160, ORANGE, INK)], 'pose': 'selfie'}),
])

if __name__ == '__main__':
    V.run()
