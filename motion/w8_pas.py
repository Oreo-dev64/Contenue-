"""Singe W8 - Objectif 10 000 pas."""
from kit29 import *

V = M29('w_pas', 15.0, [
    (0, 'head', {'theme': 'blue', 'y': 520, 'lines': [('OBJECTIF', 110), ('10 000 PAS', 160, BLUE, LIME)], 'pose': 'shaka'}),
    (2.64, 'counter', {'theme': 'cream', 'label': 'PAS À MIDI', 'num': 800, 'from': 0, 'frac': 0.08, 'arc': RED, 'sub': [('…AÏE', 120, None)], 'pose': 'cap'}),
    (6.56, 'route', {'theme': 'cream', 'tag': 'LE TOUR DU SALON', 'hy': 320, 'head': [('IL MARCHE', 100), ('EN ROND', 130, CREAM, BLUE)], 'pts': [(300, 1300), (780, 1300), (780, 850), (300, 850), (300, 1250)], 'rcol': BLUE, 'rd': 1.5, 'pose': 'selfie'}),
    (8.16, 'counter', {'theme': 'ink', 'label': 'PAS À 23H59', 'num': 9999, 'from': 800, 'frac': 0.9999, 'arc': LIME, 'sub': [('À 1 PAS PRÈS', 110, None)], 'pose': 'cap'}),
    (12.32, 'head', {'theme': 'orange', 'y': 480, 'lines': [('TOI, TU', 120), ("L'ATTEINS, TON", 100), ('OBJECTIF ?', 150, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
