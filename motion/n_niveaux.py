"""Singe N07 - Niveaux 1, 10, 99: compteurs."""
from kit28 import *

V = Motion('g_niveaux', 13.8, [
    (0, 'counter', {'theme': 'red', 'num': 1, 'from': 1, 'frac': 0.02, 'label': 'NIVEAU', 'sub': [('TU PAYES', 70, None), ('PLEIN POT', 100, RED, CREAM)]}),
    (2.72, 'counter', {'theme': 'orange', 'num': 10, 'from': 1, 'frac': 0.1, 'label': 'NIVEAU', 'sub': [('TU CHERCHES', 70, None), ('LES BONS PLANS', 90, ORANGE, INK)]}),
    (5.64, 'counter', {'theme': 'lime', 'num': 99, 'from': 10, 'frac': 0.99, 'label': 'NIVEAU', 'sub': [('LE CONTACT', 70, None), ('DU SINGE', 100, LIME, BLUE)]}),
    (9.08, 'trio', {'theme': 'cream', 'label': 'DU VRAI DE VRAI', 'keys': ['aero', 'tokyo', 'rd'], 'times': [9.2, 9.8, 10.4], 'cols': [BLUE, ORANGE, PINK]}),
    (11.6, 'cta', {'theme': 'blue', 'lines': [('MONTE DE NIVEAU', 70), ('MON PROFIL', 110, BLUE, LIME)], 'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
