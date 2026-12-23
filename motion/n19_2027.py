"""Singe N19 - Nouvelle année, nouvelle tenue : résolution 2027, plus jamais payer trop cher. Regarde mon profil."""
from kit29 import *

V = M29('o_2027', 10.2, [
    (0, 'year', {'theme': 'ink', 'tf': 0.45, 'lt': 0.1, 'lines': [('NOUVELLE ANNÉE', 90), ('NOUVELLE TENUE', 90, INK, ORANGE)], 'pose': 'shaka'}),
    (2.16, 'head', {'theme': 'cream', 'y': 300, 'lines': [('MA BONNE', 120), ('RÉSOLUTION', 120, CREAM, BLUE), ('2027', 160)], 'meme': 'selfie', 'mpos': (540, 1180), 'mh': 420, 'mt': 2.5, 'mrot': -5}),
    (4.48, 'product', {'theme': 'lime', 'tag': 'PLUS JAMAIS', 'name': 'PAYER TROP CHER', 'nsz': 90, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'suit'}),
    (6.72, 'head', {'theme': 'orange', 'y': 520, 'lines': [('ET TOI, TU', 110), ('COMMENCES', 130), ('QUAND ?', 160, ORANGE, INK)], 'pose': 'cap'}),
    (8.48, 'cta', {'theme': 'pink', 'key': 'tokyo', 'pose': 'rock'}),
])

if __name__ == '__main__':
    V.run()
