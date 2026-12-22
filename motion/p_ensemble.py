"""Sidorf P05 - Cet ensemble Nike se vend 280 € sur Vinted."""
from kit28 import *

V = Motion('ensemble280', 10.3, [
    (0, 'counter', {'theme': 'red', 'num': 280, 'label': 'EUROS SUR VINTED', 'sub': [('CET ENSEMBLE NIKE', 70, None)]}),
    (3.52, 'product', {'theme': 'cream', 'tag': 'AUTHENTIQUE', 'name': 'RUNNING DIVISION', 'nsz': 80, 'key': 'rd', 'dcol': BLUE}),
    (5.84, 'head', {'theme': 'lime', 'y': 560, 'lines': [('MOI :', 110), ('DÉSTOCKAGE', 140, LIME, BLUE)]}),
    (7.64, 'head', {'theme': 'blue', 'y': 560, 'lines': [('TU PEUX', 110), ('FAIRE PAREIL', 130, INK, LIME)]}),
    (8.8, 'cta', {'theme': 'pink', 'lines': [('DISCORD', 120), ('EN BIO', 150, PINK, INK)], 'key': 'rd'})
], main=True)

if __name__ == '__main__':
    V.run()
