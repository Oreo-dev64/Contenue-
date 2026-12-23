"""Singe G02 - Niveaux: 1 tu payes plein pot, 10 tu chasses, 99 t'as le contact du singe."""
from kit27 import *

V = Jeu('g_niveaux', 13.9, [
    (0, 'level', {'label': 'NIV. 1', 'sub': 'TU PAYES PLEIN POT', 'fill': 0.05, 'bar': RED, 'col': WHT,
                  'meme': 'selfie', 'mpos': (540, 1020), 'mh': 560, 'mt': 0.9, 'mrot': -6}),
    (2.72, 'level', {'label': 'NIV. 10', 'sub': 'TU CHASSES LES AFFAIRES', 'fill': 0.45, 'bar': YEL, 'col': YEL,
                     'meme': 'cap', 'mpos': (540, 1020), 'mh': 560, 'mt': 3.9, 'mrot': 5}),
    (5.64, 'level', {'label': 'NIV. 99', 'sub': 'LE CONTACT DU SINGE', 'fill': 1.0, 'bar': GRN, 'col': GRN,
                     'meme': 'suit', 'mpos': (540, 1020), 'mh': 600, 'mt': 7.7, 'mrot': -4}),
    (9.08, 'item', {'key': 'aero', 'banner': 'FINS DE STOCK NIKE', 'rarity': 'DU VRAI DE VRAI', 'rcol': GRN,
                    'ch': 800, 'cy': 760}),
    (11.6, 'cta', {'lines': [('MONTE DE', 80, WHT), ('NIVEAU', 120, YEL), ('MON PROFIL', 80, CYAN)], 'meme': 'shaka', 'mpos': (290, 1020), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
