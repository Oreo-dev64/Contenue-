"""Singe N16 - Le placard du singe : Aeroswift, Tokyo, Berlin, la veste. Regarde mon profil."""
from kit29 import *

V = M29('o_placard', 11.3, [
    (0, 'head', {'theme': 'ink', 'y': 300, 'lines': [("JE T'OUVRE", 110), ('LE PLACARD', 120, INK, ORANGE), ('DU SINGE', 120)], 'meme': 'cap', 'mpos': (540, 1150), 'mh': 460, 'mt': 0.6, 'mrot': 5}),
    (1.8, 'grid', {'theme': 'cream', 'title': 'LE PLACARD', 'keys': ['aero', 'tokyo', 'berlin', 'rd_top'], 'times': [1.92, 3.12, 3.92, 5.0], 'pose': 'cap'}),
    (6.24, 'head', {'theme': 'lime', 'y': 300, 'lines': [('SANS PAYER', 110), ('LE PRIX FORT', 120, LIME, BLUE)], 'meme': 'suit', 'mpos': (540, 1080), 'mh': 500, 'mt': 6.5, 'mrot': -5}),
    (8.32, 'head', {'theme': 'orange', 'y': 520, 'lines': [('TU VEUX LE', 110), ('MÊME', 150), ('PLACARD ?', 140, ORANGE, INK)], 'pose': 'selfie'}),
    (9.63, 'cta', {'theme': 'pink', 'key': 'aero', 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
