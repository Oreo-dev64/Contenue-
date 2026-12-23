"""Sidorf P01 - Arrête d’acheter tes Nike sur Vinted."""
from kit28 import *

V = Motion('arrete', 12.1, [
    (0, 'head', {'theme': 'red', 'y': 380, 'lines': [('ARRÊTE', 190, RED, CREAM), ("D'ACHETER TES", 90), ('NIKE SUR VINTED', 100)]}),
    (3.12, 'product', {'theme': 'cream', 'tag': 'SUR VINTED', 'name': 'AEROSWIFT', 'nsz': 110, 'key': 'aero', 'price': '130 €', 'ts': 4.21, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (5.24, 'product', {'theme': 'orange', 'tag': 'SUR VINTED', 'name': 'TOKYO', 'nsz': 120, 'key': 'tokyo', 'dcol': CREAM, 'price': '120 €', 'ts': 6.16, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (7.24, 'trio', {'theme': 'blue', 'label': 'DÉSTOCKAGE', 'keys': ['aero', 'tokyo', 'berlin'], 'times': [7.4, 7.9, 8.4], 'cols': [LIME, CREAM, ORANGE]}),
    (9.6, 'head', {'theme': 'lime', 'y': 560, 'lines': [('100 %', 170, LIME, BLUE), ('AUTHENTIQUE', 120)]}),
    (10.84, 'cta', {'theme': 'pink', 'lines': [('DISCORD', 120), ('EN BIO', 150, PINK, INK)], 'key': 'aero'})
], main=True)

if __name__ == '__main__':
    V.run()
