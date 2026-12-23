"""Singe M12 (motion design, mots simples) - Ensemble Nike 280 € chez les revendeurs, le singe paye pas ça."""
from kit28 import *

V = Motion('k_ensemble', 8.4, [
    (0, 'product', {'theme': 'orange', 'tag': 'CHEZ LES REVENDEURS', 'name': 'ENSEMBLE NIKE', 'nsz': 90, 'key': 'rd',
                    'dcol': CREAM, 'price': '280 €', 'ts': 2.4, 'pcol': RED, 'sub': 'PRIX'}),
    (3.88, 'head', {'theme': 'blue', 'y': 280, 'lines': [('LE SINGE', 110), ('IL PAYE', 90), ('PAS ÇA', 160, INK, LIME)],
                    'meme': 'suit', 'mpos': (540, 1110), 'mh': 480, 'mt': 4.4, 'mrot': -5}),
    (6.0, 'choice', {'theme': 'lime', 'q': 'TU VEUX SAVOIR ?', 'qsz': 90, 'opts': ['OUI', 'NON'], 't_sel': 6.6}),
    (7.2, 'cta', {'theme': 'pink', 'meme': 'cap', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
