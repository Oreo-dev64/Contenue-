"""Singe N01 - Berlin: split toi / le singe, -30 €."""
from kit28 import *

V = Motion('k_berlin', 8.9, [
    (0, 'split', {'left': 'cream', 'right': 'lime', 'ltag': 'TOI', 'rtag': 'LE SINGE', 'key': 'berlin', 'price': '70 €', 'sub': 'TU PAYES', 'tb': 2.64, 'rt': 3.92, 'rlines': [('-30 €', 120), ('MOINS CHER', 80, LIME, INK)]}),
    (5.2, 'head', {'theme': 'pink', 'y': 380, 'lines': [('MÊME', 170, PINK, INK), ('PANTALON', 120)], 'meme': 'cap', 'mpos': (540, 1080), 'mh': 520, 'mt': 5.5, 'mrot': 5}),
    (6.2, 'head', {'theme': 'ink', 'y': 340, 'lines': [('IL SAIT', 110), ('OÙ ACHETER', 120, INK, ORANGE)], 'meme': 'selfie', 'mpos': (540, 1080), 'mh': 500, 'mt': 6.5, 'mrot': -5}),
    (7.6, 'cta', {'theme': 'blue', 'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
