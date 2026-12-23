"""Singe V6 - 6h du matin, il met sa veste, ouvre la porte... et retourne au lit."""
from kit29 import *

V = M29('v_matin', 14.1, [
    (0, 'head', {'theme': 'ink', 'y': 600, 'lines': [('6H', 300, INK, ORANGE), ('DU MATIN', 110)], 'pose': 'cap'}),
    (1.44, 'head', {'theme': 'ink', 'y': 560, 'stagger': 1.12, 'lines': [('IL FAIT NUIT.', 110), ('IL FAIT FROID.', 110, INK, CREAM)], 'snow': True, 'pose': 'cap'}),
    (3.84, 'head', {'theme': 'blue', 'y': 600, 'lines': [('TOUT LE MONDE', 100), ('DORT…', 190, BLUE, CREAM)], 'pose': 'selfie'}),
    (5.28, 'head', {'theme': 'lime', 'y': 300, 'lines': [('SAUF', 130), ('LE SINGE', 150, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1110), 'mh': 480, 'mt': 5.6, 'mrot': -5}),
    (6.48, 'zoom', {'theme': 'cream', 'tag': 'IL MET SA VESTE', 'key': 'kset', 'box': (0, 0, 1, 0.6), 'h': 760, 'pose': 'suit'}),
    (7.76, 'head', {'theme': 'ink', 'y': 600, 'lines': [('IL OUVRE', 130), ('LA PORTE…', 150, INK, CREAM)], 'snow': True, 'pose': 'suit'}),
    (9.16, 'head', {'theme': 'red', 'y': 300, 'lines': [('ET IL RETOURNE', 100), ('AU LIT', 190, RED, CREAM)], 'meme': 'cap', 'mpos': (540, 1110), 'mh': 480, 'mt': 9.6, 'mrot': 10}),
    (10.56, 'head', {'theme': 'cream', 'y': 620, 'lines': [('DEMAIN,', 140), ("C'EST SÛR", 140, CREAM, BLUE)], 'pose': 'selfie'}),
    (12.0, 'head', {'theme': 'orange', 'y': 480, 'lines': [('TU FAIS', 130), ('PAREIL,', 130), ('AVOUE', 170, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
