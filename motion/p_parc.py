"""Sidorf P08 - Tout le monde porte ce pantalon au parc: Tokyo 120 €."""
from kit28 import *

V = Motion('parc', 9.3, [
    (0, 'route', {'theme': 'lime', 'tag': 'AU PARC', 'hy': 300, 'head': [('TOUT LE MONDE', 90), ('PORTE ÇA', 140, LIME, BLUE)], 'pts': [(160, 1330), (420, 1160), (420, 900), (760, 860), (880, 780)], 'rcol': BLUE, 'rd': 1.3}),
    (1.92, 'product', {'theme': 'cream', 'tag': 'SUR VINTED', 'name': 'NIKE TOKYO', 'nsz': 110, 'key': 'tokyo', 'price': '120 €', 'ts': 4.24, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (5.08, 'head', {'theme': 'blue', 'y': 540, 'lines': [('DÉSTOCKAGE', 140, INK, LIME), ('AUTHENTIQUE', 120)]}),
    (7.52, 'cta', {'theme': 'orange', 'lines': [('DISCORD', 120), ('EN BIO', 150, ORANGE, CREAM)], 'key': 'tokyo'})
], main=True)

if __name__ == '__main__':
    V.run()
