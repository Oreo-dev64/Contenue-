"""Singe N17 - Ce pantalon : 130 € chez les autres. Devine combien chez le singe (commentaires)."""
from kit29 import *

V = M29('o_devine', 10.8, [
    (0, 'product', {'theme': 'cream', 'tag': 'CHEZ LES AUTRES', 'name': 'CE PANTALON', 'nsz': 96, 'key': 'aero', 'price': '130 €', 'ts': 1.12, 'pcol': RED, 'sub': 'PRIX', 'strike': 3.0}),
    (2.8, 'head', {'theme': 'lime', 'y': 280, 'lines': [('CHEZ LE SINGE ?', 90), ('BEAUCOUP', 130), ('MOINS', 160, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1180), 'mh': 420, 'mt': 3.9, 'mrot': -5}),
    (4.84, 'guess', {'theme': 'blue', 'title': 'DEVINE COMBIEN', 'key': 'aero', 'pose': 'selfie'}),
    (6.24, 'comment', {'theme': 'pink', 'title': 'ÉCRIS TON PRIX', 'pose': 'cap'}),
    (7.84, 'head', {'theme': 'orange', 'y': 300, 'lines': [('LE PLUS PROCHE', 90), ('GAGNE LE', 110), ('RESPECT', 150, ORANGE, INK), ('DU SINGE', 110)], 'meme': 'suit', 'mpos': (540, 1210), 'mh': 380, 'mt': 9.4, 'mrot': 5}),
])

if __name__ == '__main__':
    V.run()
