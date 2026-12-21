"""Singe M02 (motion design) - Niveau 1 plein pot, niveau 10 bonnes affaires, niveau 99 le contact du singe."""
from kit28 import *

V = Motion('g_niveaux', 13.9, [
    (0, 'counter', {'theme': 'cream', 'num': 1, 'from': 1, 'frac': 0.05, 'arc': RED,
                    'sub': [('TU PAYES', 80, None), ('PLEIN POT', 90, CREAM, RED)],
                    'meme': 'selfie', 'mpos': (900, 300), 'mh': 320, 'mt': 0.9, 'mrot': 8}),
    (2.72, 'counter', {'theme': 'orange', 'num': 10, 'from': 1, 'frac': 0.45, 'arc': CREAM,
                       'sub': [('TU CHASSES', 80, None), ('LES AFFAIRES', 80, ORANGE, INK)],
                       'meme': 'cap', 'mpos': (900, 300), 'mh': 300, 'mt': 3.9, 'mrot': -8}),
    (5.64, 'counter', {'theme': 'blue', 'num': 99, 'from': 10, 'frac': 1.0, 'arc': LIME,
                       'sub': [('LE CONTACT', 80, None), ('DU SINGE', 100, INK, LIME)],
                       'meme': 'suit', 'mpos': (900, 310), 'mh': 340, 'mt': 7.7, 'mrot': 7}),
    (9.08, 'product', {'theme': 'lime', 'tag': 'FINS DE STOCK NIKE', 'name': 'DU VRAI DE VRAI', 'key': 'aero'}),
    (11.6, 'cta', {'theme': 'pink', 'y': 270, 'lines': [('MONTE', 100), ('DE NIVEAU', 110), ('MON PROFIL', 100, PINK, INK)],
                   'meme': 'shaka', 'mpos': (280, 1070), 'mh': 400, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
