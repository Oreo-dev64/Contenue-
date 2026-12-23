"""Singe N03 - Ensemble 280 €: compteur, le singe paye pas ça."""
from kit28 import *

V = Motion('k_ensemble', 8.4, [
    (0, 'counter', {'theme': 'red', 'num': 280, 'label': 'EUROS', 'sub': [('CHEZ LES REVENDEURS', 64, None)]}),
    (3.88, 'product', {'theme': 'cream', 'tag': 'LE SINGE', 'name': 'PAYE PAS ÇA', 'nsz': 110, 'key': 'rd', 'dcol': BLUE}),
    (6.0, 'head', {'theme': 'lime', 'y': 330, 'lines': [('TU VEUX', 120), ('SAVOIR ?', 160, LIME, BLUE)], 'meme': 'cap', 'mpos': (540, 1090), 'mh': 500, 'mt': 6.3, 'mrot': -5}),
    (7.2, 'cta', {'theme': 'orange', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
