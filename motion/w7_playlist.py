"""Singe W7 - Le singe teste sa playlist pour courir."""
from kit29 import *

V = M29('w_playlist', 15.7, [
    (0, 'head', {'theme': 'pink', 'y': 300, 'lines': [('LA PLAYLIST', 130, PINK, INK), ('DU SINGE', 130)], 'meme': 'selfie', 'mpos': (540, 1150), 'mh': 440, 'mt': 0.4, 'mrot': -5}),
    (2.88, 'list', {'theme': 'cream', 'title': 'PLAYLIST RUNNING', 'hl': PINK, 'nocross': True, 'y0': 520, 'gap': 270,
                    'rows': [('1 : IL PART TROP VITE', 2.88), ('2 : IL RALENTIT', 5.36), ('3 : TRISTE… IL MARCHE', 7.68)],
                    'meme': 'cap', 'mpos': (800, 1260), 'mh': 280, 'mt': 10.4, 'mrot': 8}),
    (11.44, 'comment', {'theme': 'orange', 'title': 'AIDE-LE', 'sub': 'TA CHANSON POUR COURIR', 'msg': 'Ta meilleure chanson…', 'td': 1.2, 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
