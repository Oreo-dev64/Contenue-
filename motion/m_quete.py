"""Singe M01 (motion design) - Nouvelle quête: pantalon Tokyo 120 € chez les revendeurs, le singe a la carte au trésor."""
from kit28 import *

V = Motion('g_quete', 12.8, [
    (0, 'head', {'theme': 'blue', 'y': 280, 'lines': [('NOUVELLE', 100), ('QUÊTE', 170, INK, LIME),
                                                      ('DU NIKE SANS', 70), ('SE FAIRE PLUMER', 70)],
                 'meme': 'shaka', 'mpos': (760, 1110), 'mh': 480, 'mt': 1.3, 'mrot': 6}),
    (3.68, 'product', {'theme': 'cream', 'tag': 'OBJET REPÉRÉ', 'name': 'PANTALON TOKYO', 'key': 'tokyo',
                       'price': '120 €', 'ts': 7.92, 'pcol': ORANGE}),
    (9.0, 'head', {'theme': 'orange', 'y': 280, 'lines': [('LE SINGE A', 80), ('LA CARTE', 130),
                                                         ('AU TRÉSOR', 130, CREAM, INK)],
                   'meme': 'cap', 'mpos': (540, 1110), 'mh': 500, 'mt': 9.6, 'mrot': -5}),
    (11.3, 'cta', {'theme': 'lime', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
