"""Singe W6 - Le singe essaie de suivre un coureur."""
from kit29 import *

V = M29('w_suivre', 14.0, [
    (0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('LE SINGE VOIT', 100), ('UN COUREUR', 140, BLUE, LIME)], 'meme': 'selfie', 'mpos': (540, 1150), 'mh': 440, 'mt': 1.7, 'mrot': -5}),
    (1.76, 'route', {'theme': 'cream', 'tag': 'OBJECTIF', 'hy': 320, 'head': [('JE VAIS', 100), ('LE SUIVRE', 130, CREAM, BLUE)], 'pts': [(160, 1330), (420, 1160), (420, 900), (760, 860), (880, 780)], 'rcol': BLUE, 'rd': 2.0, 'pose': 'shaka'}),
    (4.08, 'counter', {'theme': 'lime', 'label': 'MÈTRES', 'num': 100, 'from': 0, 'frac': 0.33, 'arc': BLUE, 'sub': [('ÇA VA.', 140, None)], 'pose': 'shaka'}),
    (6.0, 'counter', {'theme': 'orange', 'label': 'MÈTRES', 'num': 200, 'from': 100, 'frac': 0.66, 'arc': INK, 'sub': [('ÇA VA MOINS.', 110, None)], 'pose': 'cap'}),
    (8.32, 'counter', {'theme': 'red', 'label': 'MÈTRES', 'num': 300, 'from': 200, 'frac': 1.0, 'arc': CREAM, 'sub': [("IL S'ASSOIT.", 120, None)], 'pose': 'cap'}),
    (10.6, 'head', {'theme': 'cream', 'y': 300, 'lines': [("LE COUREUR L'A", 90), ('MÊME PAS VU', 120, CREAM, RED)], 'meme': 'cap', 'mpos': (540, 1150), 'mh': 440, 'mt': 11.0, 'mrot': 12}),
    (12.24, 'head', {'theme': 'pink', 'y': 560, 'lines': [("ÇA T'EST", 130), ('DÉJÀ ARRIVÉ ?', 120, PINK, INK)], 'pose': 'selfie'}),
])

if __name__ == '__main__':
    V.run()
