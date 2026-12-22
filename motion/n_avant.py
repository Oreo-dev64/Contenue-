"""Singe N09 - Avant 120 € le Tokyo, après le singe a trouvé."""
from kit28 import *

V = Motion('h_avant', 11.7, [
    (0, 'head', {'theme': 'red', 'y': 600, 'lines': [('AVANT', 200, RED, CREAM)]}),
    (0.96, 'product', {'theme': 'cream', 'tag': 'CHEZ UN REVENDEUR', 'name': 'PANTALON TOKYO', 'nsz': 90, 'key': 'tokyo', 'price': '120 €', 'ts': 1.1, 'pcol': RED, 'sub': 'PRIX'}),
    (4.32, 'head', {'theme': 'lime', 'y': 280, 'lines': [('APRÈS', 180, LIME, BLUE), ('LE SINGE A TROUVÉ', 70)], 'meme': 'selfie', 'mpos': (540, 1110), 'mh': 480, 'mt': 5.3, 'mrot': 5}),
    (7.04, 'product', {'theme': 'blue', 'tag': "D'ORIGINE", 'name': 'MÊME PANTALON', 'nsz': 90, 'key': 'tokyo', 'dcol': CREAM}),
    (8.8, 'head', {'theme': 'orange', 'y': 340, 'lines': [('SANS LE', 110), ('SUPPLÉMENT', 120, ORANGE, INK)], 'meme': 'suit', 'mpos': (540, 1100), 'mh': 480, 'mt': 9.0, 'mrot': -5}),
    (9.84, 'cta', {'theme': 'pink', 'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
