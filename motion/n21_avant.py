"""Singe N21 - Avant le singe : vieux jogging, gros prix. Après : Nike au top, petit prix. Regarde mon profil."""
from kit29 import *

V = M29('o_avant', 11.3, [
    (0, 'product', {'theme': 'cream', 'tag': 'AVANT LE SINGE', 'name': 'VIEUX JOGGING', 'nsz': 96, 'key': 'jog_old', 'ph': 700, 'cy': 860, 'price': 'GROS PRIX', 'ts': 2.4, 'pcol': RED, 'sub': '', 'pose': 'cap'}),
    (3.44, 'product', {'theme': 'lime', 'tag': 'APRÈS LE SINGE', 'name': 'NIKE AU TOP', 'nsz': 100, 'key': 'kset', 'ph': 720, 'cy': 860, 'dcol': CREAM, 'price': 'PETIT PRIX', 'ts': 5.76, 'pcol': GREEN, 'sub': '', 'pose': 'shaka'}),
    (6.72, 'choice', {'theme': 'orange', 'q': "ET TOI, T'ES", 'opts': ['APRÈS', 'AVANT'], 't_sel': 8.8, 'pose': 'selfie'}),
    (9.6, 'cta', {'theme': 'pink', 'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
