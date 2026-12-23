"""Singe M10 (motion design, mots simples) - Berlin: toi 70 €, le singe 30 € de moins, même pantalon."""
from kit28 import *

V = Motion('k_berlin', 8.9, [
    (0, 'product', {'theme': 'cream', 'tag': 'TOI', 'name': 'LE BERLIN', 'nsz': 100, 'key': 'berlin',
                    'price': '70 €', 'ts': 1.4, 'pcol': RED, 'sub': 'TU PAYES'}),
    (2.64, 'product', {'theme': 'lime', 'tag': 'LE SINGE', 'name': 'LE BERLIN', 'nsz': 100, 'key': 'berlin',
                       'price': '-30 €', 'ts': 3.92, 'pcol': BLUE, 'sub': 'IL PAYE'}),
    (5.2, 'head', {'theme': 'blue', 'y': 380, 'lines': [('MÊME', 170, INK, LIME), ('PANTALON', 120)],
                   'meme': 'shaka', 'mpos': (540, 1080), 'mh': 540, 'mt': 5.5, 'mrot': 5}),
    (6.2, 'head', {'theme': 'orange', 'y': 340, 'lines': [('IL SAIT JUSTE', 80), ('OÙ ACHETER', 120, ORANGE, INK)],
                   'meme': 'cap', 'mpos': (540, 1080), 'mh': 520, 'mt': 6.5, 'mrot': -5}),
    (7.6, 'cta', {'theme': 'pink', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
