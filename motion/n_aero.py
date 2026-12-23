"""Singe N02 - Aeroswift: prix du jour 130 €, le singe moins cher."""
from kit28 import *

V = Motion('k_aero', 8.6, [
    (0, 'news', {'theme': 'cream', 'title': 'PRIX DU JOUR', 'key': 'aero', 'screen': RED, 'ticker': 'AEROSWIFT : 130 € CHEZ LES REVENDEURS'}),
    (3.44, 'head', {'theme': 'lime', 'y': 300, 'lines': [('LE SINGE', 110), ('MOINS CHER', 140, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1090), 'mh': 500, 'mt': 3.9, 'mrot': 5}),
    (5.2, 'head', {'theme': 'ink', 'y': 420, 'lines': [('DU VRAI NIKE', 110), ('NEUF', 200, INK, ORANGE)]}),
    (7.04, 'cta', {'theme': 'pink', 'lines': [('LE LIEN', 100), ('MON PROFIL', 110, PINK, INK)], 'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
