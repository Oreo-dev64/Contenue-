"""Singe M13 (motion design, mots simples) - Tokyo 120 € chez les revendeurs, le singe le trouve moins cher."""
from kit28 import *

V = Motion('k_tokyo', 8.7, [
    (0, 'split', {'left': 'cream', 'right': 'lime', 'ltag': 'REVENDEURS', 'rtag': 'LE SINGE', 'key': 'tokyo',
                  'price': '120 €', 'sub': 'PRIX', 'tb': 3.32, 'rt': 4.0,
                  'rlines': [('MOINS', 80), ('CHER', 100, LIME, INK)]}),
    (4.96, 'head', {'theme': 'blue', 'y': 360, 'lines': [("C'EST DU", 100), ('VRAI NIKE', 130, INK, LIME)],
                    'meme': 'shaka', 'mpos': (540, 1080), 'mh': 520, 'mt': 5.4, 'mrot': 5}),
    (6.48, 'cta', {'theme': 'orange', 'lines': [('POUR AVOIR PAREIL', 64), ('MON PROFIL', 110, ORANGE, INK)],
                   'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
