"""Sidorf 119 - Ouvre le coffre: Aeroswift, Tokyo, Berlin. Replaces the old 119 (stop)."""
from kit28 import *

V = Motion('coffre', 8.9, [
    (0, 'head', {'theme': 'ink', 'y': 520, 'lines': [('OUVRE', 150), ('LE COFFRE', 150, INK, ORANGE)]}),
    (1.09, 'trio', {'theme': 'cream', 'label': 'DEDANS', 'keys': ['aero', 'tokyo', 'berlin'], 'times': [1.81, 2.84, 3.64],
                    'cols': [BLUE, ORANGE, LIME]}),
    (4.24, 'product', {'theme': 'lime', 'tag': 'DÉSTOCKAGE', 'name': 'NIKE AUTHENTIQUE', 'nsz': 90, 'key': 'rd'}),
    (6.68, 'cta', {'theme': 'blue', 'lines': [('LA CLÉ', 110), ('DISCORD EN BIO', 110, BLUE, LIME)], 'key': 'aero'}),
], main=True)

if __name__ == '__main__':
    V.run()
