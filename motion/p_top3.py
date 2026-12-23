"""Sidorf P04 - 3 pièces Nike que tu payes trop cher sur Vinted."""
from kit28 import *

V = Motion('top3', 15.8, [
    (0, 'head', {'theme': 'cream', 'y': 460, 'lines': [('3 PIÈCES NIKE', 110), ('QUE TU PAYES', 90), ('TROP CHER', 150, CREAM, RED)]}),
    (3.36, 'product', {'theme': 'lime', 'tag': 'N°3', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin', 'price': '70 €', 'ts': 5.16, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (6.32, 'product', {'theme': 'orange', 'tag': 'N°2', 'name': 'TOKYO', 'nsz': 120, 'key': 'tokyo', 'dcol': CREAM, 'price': '120 €', 'ts': 8.16, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (9.12, 'product', {'theme': 'pink', 'tag': 'N°1', 'name': 'RUNNING DIVISION', 'nsz': 80, 'key': 'rd', 'dcol': CREAM, 'price': '280 €', 'ts': 11.68, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (13.08, 'head', {'theme': 'blue', 'y': 560, 'lines': [('MOI, JE PRENDS', 90), ('DÉSTOCKAGE', 140, INK, LIME)]}),
    (14.9, 'cta', {'theme': 'lime', 'lines': [('DISCORD', 120), ('EN BIO', 150, LIME, BLUE)], 'key': 'rd'})
], main=True)

if __name__ == '__main__':
    V.run()
