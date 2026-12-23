"""Singe W2 - Dis-moi a quelle heure tu cours, je te dis qui tu es."""
from kit29 import *

V = M29('w_heure', 14.8, [
    (0, 'head', {'theme': 'ink', 'y': 420, 'lines': [('TON HEURE', 120), ('DE COURSE', 120), ('= QUI TU ES', 120, INK, LIME)], 'pose': 'cap'}),
    (3.2, 'head', {'theme': 'ink', 'y': 300, 'lines': [('6H', 220, INK, ORANGE), ("T'ES UN MONSTRE", 90)], 'snow': True, 'meme': 'suit', 'mpos': (540, 1150), 'mh': 440, 'mt': 4.3, 'mrot': 5}),
    (5.52, 'head', {'theme': 'orange', 'y': 300, 'lines': [('12H', 220, ORANGE, CREAM), ("T'AIMES SOUFFRIR", 90)], 'meme': 'cap', 'mpos': (540, 1150), 'mh': 440, 'mt': 6.4, 'mrot': -8}),
    (7.76, 'head', {'theme': 'lime', 'y': 300, 'lines': [('18H', 220, LIME, BLUE), ("T'ES NORMAL", 110)], 'meme': 'shaka', 'mpos': (540, 1150), 'mh': 440, 'mt': 8.9, 'mrot': 5}),
    (10.0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('22H', 220, BLUE, CREAM), ("T'ES UN FANTÔME", 90)], 'snow': True, 'meme': 'selfie', 'mpos': (540, 1150), 'mh': 440, 'mt': 11.2, 'mrot': -5}),
    (12.48, 'head', {'theme': 'pink', 'y': 520, 'lines': [('TOI, TU COURS', 110), ('À QUELLE', 130), ('HEURE ?', 170, PINK, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
