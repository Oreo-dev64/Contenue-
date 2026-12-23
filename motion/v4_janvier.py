"""Singe V4 - Premier janvier, le singe va courir... 5 minutes plus tard."""
from kit29 import *

V = M29('v_janvier', 12.2, [
    (0, 'year', {'theme': 'ink', 'tf': 0.35, 'lt': 0.1, 'lines': [('PREMIER JANVIER', 100, INK, LIME)], 'pose': 'shaka'}),
    (1.36, 'head', {'theme': 'blue', 'y': 300, 'lines': [('LE SINGE', 130), ('VA COURIR', 140, BLUE, LIME)], 'snow': True, 'meme': 'shaka', 'mpos': (540, 1110), 'mh': 480, 'mt': 1.7, 'mrot': -5}),
    (3.2, 'counter', {'theme': 'cream', 'label': 'MINUTES', 'num': 5, 'from': 0, 'frac': 0.2, 'arc': RED, 'sub': [('PLUS TARD…', 110, None)], 'pose': 'cap'}),
    (4.8, 'head', {'theme': 'red', 'y': 300, 'lines': [('IL EST', 130), ('DÉJÀ MORT', 140, RED, CREAM)], 'meme': 'cap', 'mpos': (540, 1110), 'mh': 480, 'mt': 5.1, 'mrot': 15}),
    (6.24, 'product', {'theme': 'lime', 'tag': 'MAIS IL A', 'name': 'LA TENUE', 'nsz': 120, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'suit'}),
    (7.6, 'head', {'theme': 'cream', 'y': 420, 'lines': [("C'EST DÉJÀ", 120), ('LA MOITIÉ', 140, CREAM, BLUE), ('DU TRAVAIL', 120)], 'pose': 'selfie'}),
    (10.24, 'head', {'theme': 'orange', 'y': 480, 'lines': [('QUI COURT', 120), ('AVEC LUI', 120), ('DEMAIN ?', 160, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
