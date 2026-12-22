"""Singe N20 - Tu veux tout d'un coup ? Pack Premium : Running, Essentiel, Luxe + groupe privé. Tape Sidorf Plug."""
from kit29 import *

V = M29('o_premium', 11.6, [
    (0, 'head', {'theme': 'blue', 'y': 560, 'lines': [('TU VEUX', 130), ('TOUT', 200, BLUE, LIME), ("D'UN COUP ?", 120)], 'pose': 'cap'}),
    (1.6, 'packs', {'theme': 'cream', 'step': 'PACK PREMIUM', 'times': [3.04, 3.84, 4.96, 2.3], 't_pick': 6.24, 'pose': 'suit', 'nocaps': True}),
    (6.92, 'head', {'theme': 'lime', 'y': 300, 'lines': [('+ LE GROUPE', 120), ('PRIVÉ', 180, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1100), 'mh': 480, 'mt': 7.2, 'mrot': -5}),
    outro(8.68),
])

if __name__ == '__main__':
    V.run()
