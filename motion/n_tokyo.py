"""Singe N04 - Tokyo 120 € barré, le singe le trouve moins cher."""
from kit28 import *

V = Motion('k_tokyo', 8.7, [
    (0, 'product', {'theme': 'pink', 'tag': 'CHEZ LES REVENDEURS', 'name': 'PANTALON TOKYO', 'nsz': 90, 'key': 'tokyo', 'dcol': CREAM, 'price': '120 €', 'ts': 1.36, 'pcol': RED, 'sub': 'PRIX', 'strike': 2.6}),
    (3.32, 'head', {'theme': 'blue', 'y': 280, 'lines': [('LE SINGE', 110), ('LE TROUVE', 90), ('MOINS CHER', 130, INK, LIME)], 'meme': 'selfie', 'mpos': (540, 1110), 'mh': 470, 'mt': 3.8, 'mrot': 5}),
    (4.96, 'product', {'theme': 'lime', 'tag': "C'EST DU", 'name': 'VRAI NIKE', 'nsz': 120, 'key': 'tokyo'}),
    (6.48, 'cta', {'theme': 'cream', 'lines': [('POUR AVOIR PAREIL', 64), ('MON PROFIL', 110, CREAM, BLUE)], 'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6})
])

if __name__ == '__main__':
    V.run()
