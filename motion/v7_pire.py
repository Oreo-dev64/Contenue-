"""Singe V7 - Les pires moments quand tu cours."""
from kit29 import *

V = M29('v_pire', 11.7, [
    (0, 'head', {'theme': 'red', 'y': 480, 'lines': [('LES PIRES', 150, RED, CREAM), ('MOMENTS QUAND', 90), ('TU COURS', 120)], 'pose': 'cap'}),
    (2.0, 'list', {'theme': 'cream', 'title': 'LES PIRES MOMENTS', 'hl': LIME, 'nocross': True, 'y0': 470, 'gap': 245,
                   'rows': [('TON LACET SE DÉFAIT', 2.08), ('UN CHIEN TE COURT APRÈS', 3.52), ('LA MONTÉE QUI FINIT JAMAIS', 5.2), ('ON TE DOUBLE EN MARCHANT', 7.04)], 'pose': 'selfie'}),
    (9.6, 'head', {'theme': 'orange', 'y': 300, 'lines': [("LEQUEL T'EST", 110), ('DÉJÀ', 140), ('ARRIVÉ ?', 150, ORANGE, INK)], 'meme': 'selfie', 'mpos': (540, 1180), 'mh': 420, 'mt': 9.9, 'mrot': -5}),
])

if __name__ == '__main__':
    V.run()
