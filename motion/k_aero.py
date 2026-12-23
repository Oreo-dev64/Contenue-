"""Singe M11 (motion design, mots simples) - Aeroswift 130 € chez les revendeurs, le singe l'a trouvé moins cher."""
from kit28 import *

V = Motion('k_aero', 8.6, [
    (0, 'product', {'theme': 'cream', 'tag': 'CHEZ LES REVENDEURS', 'name': 'AEROSWIFT', 'nsz': 100, 'key': 'aero',
                    'price': '130 €', 'ts': 2.36, 'pcol': RED, 'sub': 'PRIX'}),
    (3.44, 'head', {'theme': 'blue', 'y': 280, 'lines': [('LE SINGE', 100), ("L'A TROUVÉ", 90), ('MOINS CHER', 120, INK, LIME)],
                    'meme': 'shaka', 'mpos': (540, 1110), 'mh': 480, 'mt': 3.9, 'mrot': 5}),
    (5.2, 'product', {'theme': 'lime', 'tag': 'DU VRAI NIKE', 'name': 'NEUF', 'nsz': 130, 'key': 'aero'}),
    (7.04, 'cta', {'theme': 'orange', 'lines': [('LE LIEN', 100), ('MON PROFIL', 110, ORANGE, INK)],
                   'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
