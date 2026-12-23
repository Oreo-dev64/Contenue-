"""Singe M09 (motion design) - Avant / après: Tokyo à 120 € chez un revendeur, puis la source du singe, sans le supplément."""
from kit28 import *

V = Motion('h_avant', 11.4, [
    (0, 'split', {'left': 'cream', 'right': 'lime', 'key': 'tokyo', 'price': '120 €', 'sub': 'REVENDEUR', 'tb': 4.32,
                  'rt': 5.3, 'rlines': [('LE SINGE', 64), ('A TROUVÉ', 64), ('LA SOURCE', 70, LIME, INK)]}),
    (7.04, 'product', {'theme': 'cream', 'tag': 'MÊME PANTALON', 'name': "D'ORIGINE", 'nsz': 100, 'key': 'tokyo',
                       'price': 'SUPPLÉMENT', 'ts': 8.8, 'pcol': GREEN, 'sub': 'SANS LE'}),
    (9.84, 'cta', {'theme': 'pink', 'lines': [('LA SOURCE', 100), ('MON PROFIL', 110, PINK, INK)],
                   'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
