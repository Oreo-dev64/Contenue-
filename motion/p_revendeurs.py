"""Sidorf P02 - Les revendeurs Vinted vont me détester: Berlin 70 € / -30 €."""
from kit28 import *

V = Motion('revendeurs', 10.9, [
    (0, 'head', {'theme': 'ink', 'y': 480, 'lines': [('LES REVENDEURS', 100), ('VINTED VONT', 100), ('ME DÉTESTER', 130, INK, ORANGE)]}),
    (2.48, 'split', {'left': 'cream', 'right': 'lime', 'ltag': 'VINTED', 'rtag': 'MOI', 'key': 'berlin', 'price': '70 €', 'sub': 'SUR VINTED', 'tb': 5.24, 'rt': 5.96, 'rlines': [('-30 €', 120), ('MOINS CHER', 80, LIME, INK)]}),
    (7.2, 'product', {'theme': 'blue', 'tag': 'MÊME PANTALON', 'name': 'AUTHENTIQUE', 'nsz': 110, 'key': 'berlin', 'dcol': CREAM}),
    (9.0, 'cta', {'theme': 'orange', 'lines': [('DISCORD', 120), ('EN BIO', 150, ORANGE, CREAM)], 'key': 'berlin'})
], main=True)

if __name__ == '__main__':
    V.run()
