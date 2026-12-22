"""Singe V8 - Les 3 règles du singe."""
from kit29 import *

V = M29('v_regles', 14.9, [
    (0, 'head', {'theme': 'ink', 'y': 300, 'lines': [('LES 3 RÈGLES', 130, INK, LIME), ('DU SINGE', 130)], 'meme': 'suit', 'mpos': (540, 1100), 'mh': 500, 'mt': 0.4, 'mrot': 5}),
    (2.16, 'product', {'theme': 'lime', 'tag': 'RÈGLE N°1', 'name': 'JAMAIS COURIR MOCHE', 'nsz': 80, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'shaka'}),
    (5.52, 'head', {'theme': 'cream', 'y': 300, 'lines': [('RÈGLE N°2', 80), ('TOUJOURS FINIR', 110), ('MÊME EN MARCHANT', 90, CREAM, BLUE)], 'meme': 'cap', 'mpos': (540, 1130), 'mh': 460, 'mt': 8.3, 'mrot': -6}),
    (9.6, 'head', {'theme': 'pink', 'y': 300, 'lines': [('RÈGLE N°3', 80), ('ON PARLE JAMAIS', 100), ('DE SON TEMPS', 110, PINK, INK)], 'meme': 'selfie', 'mpos': (540, 1130), 'mh': 460, 'mt': 11.0, 'mrot': 5}),
    (12.92, 'head', {'theme': 'orange', 'y': 480, 'lines': [('TU RAJOUTES', 120), ('QUELLE', 140), ('RÈGLE ?', 170, ORANGE, INK)], 'pose': 'suit'}),
])

if __name__ == '__main__':
    V.run()
