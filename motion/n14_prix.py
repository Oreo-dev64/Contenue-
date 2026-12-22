"""Singe N14 - Combien tu payes ton pantalon running ? 120 €, aïe. Regarde mon profil."""
from kit29 import *

V = M29('o_prix', 10.3, [
    (0, 'product', {'theme': 'cream', 'tag': 'COMBIEN TU PAYES', 'name': 'TON PANTALON ?', 'nsz': 90, 'key': 'tokyo', 'price': '120 €', 'ts': 2.08, 'pcol': RED, 'sub': 'CHEZ LES REVENDEURS'}),
    (3.2, 'head', {'theme': 'red', 'y': 640, 'lines': [('AÏE.', 260, RED, CREAM)], 'pose': 'cap'}),
    (4.08, 'head', {'theme': 'lime', 'y': 280, 'lines': [('LE SINGE', 120), ('PAYE BEAUCOUP', 90), ('MOINS', 150, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1150), 'mh': 440, 'mt': 4.4, 'mrot': -5}),
    (6.08, 'product', {'theme': 'blue', 'tag': 'POUR LE MÊME', 'name': 'PANTALON', 'nsz': 100, 'key': 'tokyo', 'dcol': CREAM}),
    (7.52, 'head', {'theme': 'orange', 'y': 560, 'lines': [('COMMENT', 130), ('IL FAIT ?', 150, ORANGE, INK)], 'pose': 'suit'}),
    (8.56, 'cta', {'theme': 'pink', 'meme': 'selfie', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
