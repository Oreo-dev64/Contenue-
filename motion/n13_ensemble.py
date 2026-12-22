"""Singe N13 - Cet ensemble, tout le monde le veut : zoom veste, zoom pantalon, tape Sidorf Plug."""
from kit29 import *

V = M29('o_ensemble', 12.3, [
    (0, 'product', {'theme': 'ink', 'tag': 'TOUT LE MONDE LE VEUT', 'name': 'CET ENSEMBLE', 'nsz': 96, 'key': 'kset', 'ph': 720, 'cy': 880, 'pose': 'cap'}),
    (2.12, 'zoom', {'theme': 'cream', 'tag': 'LA VESTE', 'key': 'kset', 'box': (0, 0, 1, 0.6), 'h': 760}),
    (3.2, 'zoom', {'theme': 'lime', 'tag': 'LE PANTALON', 'key': 'kset', 'box': (0, 0.38, 0.8, 1), 'h': 900, 'rot': 8}),
    (4.28, 'product', {'theme': 'pink', 'tag': 'LES DEUX ENSEMBLE', 'name': 'UNE DINGUERIE', 'nsz': 96, 'key': 'kset', 'ph': 720, 'cy': 880, 'dcol': CREAM}),
    (6.48, 'head', {'theme': 'blue', 'y': 520, 'lines': [('TU SAIS OÙ', 120), ('LE TROUVER ?', 130, BLUE, LIME)], 'pose': 'selfie'}),
    (7.63, 'head', {'theme': 'orange', 'y': 300, 'lines': [('LE SINGE,', 120), ('LUI, IL SAIT', 120, ORANGE, INK)], 'meme': 'suit', 'mpos': (540, 1080), 'mh': 500, 'mt': 7.9, 'mrot': 5}),
    outro(9.44),
])

if __name__ == '__main__':
    V.run()
