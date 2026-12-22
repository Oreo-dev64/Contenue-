"""Sidorf P09 - Le secret des runners bien sapés."""
from kit28 import *

V = Motion('secret', 9.3, [
    (0, 'head', {'theme': 'ink', 'y': 460, 'lines': [('LE SECRET', 160, INK, ORANGE), ('DES RUNNERS', 110), ('BIEN SAPÉS ?', 110)]}),
    (1.92, 'product', {'theme': 'red', 'tag': 'ILS PAYENT PAS', 'name': 'LE PRIX VINTED', 'nsz': 100, 'key': 'aero', 'dcol': CREAM}),
    (3.6, 'trio', {'theme': 'cream', 'label': 'LEUR SECRET', 'keys': ['aero', 'tokyo', 'berlin'], 'times': [3.6, 4.64, 5.36], 'cols': [BLUE, ORANGE, LIME]}),
    (6.08, 'head', {'theme': 'lime', 'y': 560, 'lines': [('AUTHENTIQUE', 120), ('DÉSTOCKAGE', 140, LIME, BLUE)]}),
    (7.92, 'cta', {'theme': 'blue', 'lines': [('DISCORD', 120), ('EN BIO', 150, BLUE, LIME)], 'key': 'aero'})
], main=True)

if __name__ == '__main__':
    V.run()
