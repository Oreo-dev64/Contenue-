"""Singe V2 - Les 4 types de coureurs."""
from kit29 import *

V = M29('v_types', 13.3, [
    (0, 'head', {'theme': 'red', 'y': 560, 'lines': [('LES 4 TYPES', 150, RED, CREAM), ('DE COUREURS', 120)], 'pose': 'cap'}),
    (1.92, 'list', {'theme': 'cream', 'title': 'LES 4 TYPES', 'hl': LIME, 'nocross': True, 'y0': 500, 'gap': 260,
                    'rows': [('IL COURT POUR LA PHOTO', 1.92), ('IL PARLE TOUT LE TEMPS', 4.24), ('IL PART TROP VITE… ET MEURT', 6.08)],
                    'meme': 'selfie', 'mpos': (800, 1240), 'mh': 300, 'mt': 3.0, 'mrot': 8}),
    (9.0, 'product', {'theme': 'lime', 'tag': 'ET LE SINGE', 'name': 'TOUJOURS BIEN HABILLÉ', 'nsz': 76, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'suit'}),
    (11.44, 'head', {'theme': 'orange', 'y': 560, 'lines': [("TOI, T'ES", 130), ('LEQUEL ?', 170, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
