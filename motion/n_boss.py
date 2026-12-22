"""Singe N10 - Boss final: le revendeur, 280 €."""
from kit28 import *

V = Motion('g_boss', 13.0, [
    (0, 'head', {'theme': 'ink', 'y': 520, 'lines': [('BOSS', 200, INK, ORANGE), ('FINAL', 150)]}),
    (1.17, 'head', {'theme': 'red', 'y': 300, 'lines': [('LE', 100), ('REVENDEUR', 140, RED, CREAM)], 'meme': 'cap', 'mpos': (540, 1100), 'mh': 460, 'mt': 1.4, 'mrot': 5}),
    (2.32, 'product', {'theme': 'orange', 'tag': 'ATTAQUE SPÉCIALE', 'name': 'ENSEMBLE NIKE', 'nsz': 90, 'key': 'rd', 'dcol': CREAM, 'price': '280 €', 'ts': 4.56, 'pcol': RED, 'sub': 'PRIX'}),
    (6.0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('TA PARADE', 110), ('LE SINGE', 160, INK, LIME)], 'meme': 'suit', 'mpos': (540, 1110), 'mh': 470, 'mt': 7.4, 'mrot': -5}),
    (8.64, 'trio', {'theme': 'cream', 'label': 'FINS DE SÉRIES NIKE', 'keys': ['aero', 'berlin', 'tokyo'], 'times': [8.8, 9.4, 10.0], 'cols': [BLUE, ORANGE, LIME]}),
    (11.04, 'cta', {'theme': 'lime', 'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
