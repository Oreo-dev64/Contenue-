"""Singe N18 - Il fait froid : vieux jogging vs la veste et le pantalon pour l'hiver, tape Sidorf Plug."""
from kit29 import *

V = M29('o_hiver', 11.4, [
    (0, 'head', {'theme': 'blue', 'y': 560, 'lines': [('IL FAIT', 130), ('FROID', 200, BLUE, CREAM), ('DEHORS', 130)], 'snow': True, 'pose': 'cap'}),
    (1.52, 'product', {'theme': 'cream', 'tag': 'TU COURS ENCORE AVEC', 'name': 'TON VIEUX JOGGING ?', 'nsz': 80, 'key': 'jog_old', 'ph': 760, 'cy': 880, 'snow': True, 'pose': 'selfie'}),
    (4.32, 'zoom', {'theme': 'lime', 'tag': 'LE SINGE A LA VESTE', 'key': 'kset', 'box': (0, 0, 1, 0.6), 'h': 760, 'snow': True}),
    (5.96, 'zoom', {'theme': 'pink', 'tag': 'LE PANTALON', 'key': 'kset', 'box': (0, 0.38, 0.8, 1), 'h': 900, 'rot': 8, 'snow': True}),
    (6.9, 'product', {'theme': 'ink', 'tag': "TOUT CE QU'IL FAUT", 'name': "POUR L'HIVER", 'nsz': 100, 'key': 'kset', 'ph': 720, 'cy': 880, 'snow': True, 'pose': 'suit'}),
    outro(8.52),
])

if __name__ == '__main__':
    V.run()
