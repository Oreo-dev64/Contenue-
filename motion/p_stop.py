"""Sidorf P10 - Stop, avant ton prochain fit running: pas de 1:1, pas de floco."""
from kit28 import *

V = Motion('stop', 9.4, [
    (0, 'head', {'theme': 'red', 'y': 640, 'lines': [('STOP', 260, RED, CREAM)]}),
    (0.8, 'head', {'theme': 'cream', 'y': 480, 'lines': [('AVANT TON', 100), ('PROCHAIN FIT', 120), ('RUNNING', 140, CREAM, BLUE)]}),
    (3.52, 'head', {'theme': 'ink', 'y': 620, 'lines': [('PAS DE 1:1', 160, INK, ORANGE)]}),
    (4.8, 'head', {'theme': 'pink', 'y': 620, 'lines': [('PAS DE FLOCO', 140, PINK, INK)]}),
    (5.68, 'product', {'theme': 'lime', 'tag': 'DÉSTOCKAGE', 'name': 'NIKE AUTHENTIQUE', 'nsz': 90, 'key': 'rd'}),
    (8.08, 'cta', {'theme': 'blue', 'lines': [('DISCORD', 120), ('EN BIO', 150, BLUE, LIME)], 'key': 'rd'})
], main=True)

if __name__ == '__main__':
    V.run()
