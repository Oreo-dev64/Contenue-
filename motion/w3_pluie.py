"""Singe W3 - Il pleut, le singe sort quand meme."""
from kit29 import *

V = M29('w_pluie', 14.0, [
    (0, 'head', {'theme': 'ink', 'y': 600, 'lines': [('IL PLEUT.', 190, INK, CREAM)], 'rain': True, 'pose': 'cap'}),
    (1.04, 'head', {'theme': 'blue', 'y': 300, 'lines': [('LE SINGE', 130), ('HÉSITE…', 150, BLUE, CREAM)], 'rain': True, 'meme': 'selfie', 'mpos': (540, 1150), 'mh': 440, 'mt': 1.4, 'mrot': -5}),
    (2.96, 'product', {'theme': 'lime', 'tag': 'IL SORT QUAND MÊME', 'name': 'TENUE DE PLUIE', 'nsz': 90, 'key': 'kset', 'ph': 720, 'cy': 880, 'rain': True, 'pose': 'shaka'}),
    (4.48, 'counter', {'theme': 'cream', 'label': 'MINUTES', 'num': 10, 'from': 0, 'frac': 0.35, 'arc': BLUE, 'sub': [('PLUS TARD…', 110, None)], 'rain': True, 'pose': 'cap'}),
    (6.0, 'head', {'theme': 'blue', 'y': 520, 'stagger': 1.36, 'lines': [('IL EST TREMPÉ', 120, BLUE, CREAM), ('FLOC FLOC', 150)], 'rain': True, 'pose': 'cap'}),
    (9.36, 'head', {'theme': 'orange', 'y': 300, 'lines': [('MAIS JAMAIS', 110), ('AUSSI FIER', 150, ORANGE, INK)], 'meme': 'suit', 'mpos': (540, 1150), 'mh': 460, 'mt': 9.8, 'mrot': 5}),
    (11.68, 'head', {'theme': 'ink', 'y': 480, 'lines': [("T'AS DÉJÀ", 120), ('COURU SOUS', 120), ('LA PLUIE ?', 150, INK, LIME)], 'rain': True, 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
