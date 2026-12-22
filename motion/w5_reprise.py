"""Singe W5 - Toi qui as arrete de courir."""
from kit29 import *

V = M29('w_reprise', 13.2, [
    (0, 'head', {'theme': 'ink', 'y': 480, 'lines': [('TOI QUI AS', 120), ('ARRÊTÉ', 160, INK, ORANGE), ('DE COURIR…', 120)], 'pose': 'cap'}),
    (2.16, 'counter', {'theme': 'cream', 'label': 'ABANDONS', 'num': 3, 'from': 0, 'frac': 0.6, 'arc': RED, 'sub': [('LE SINGE AUSSI', 100, None)], 'pose': 'cap'}),
    (5.04, 'route', {'theme': 'cream', 'tag': 'PREMIÈRE SORTIE', 'hy': 320, 'head': [('LE PLUS', 100), ('DUR', 150, CREAM, BLUE)], 'pts': [(160, 1330), (420, 1160), (420, 900), (760, 860), (880, 780)], 'rcol': BLUE, 'rd': 1.8, 'pose': 'selfie'}),
    (7.4, 'head', {'theme': 'lime', 'y': 300, 'lines': [('APRÈS,', 120), ('ÇA REVIENT', 120, LIME, BLUE), ('TOUT SEUL', 120)], 'meme': 'shaka', 'mpos': (540, 1170), 'mh': 420, 'mt': 8.0, 'mrot': -5}),
    (9.24, 'comment', {'theme': 'orange', 'title': 'DEMAIN ON Y RETOURNE ?', 'sub': 'ÉCRIS « DEMAIN »', 'msg': 'Demain !', 'td': 0.6, 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
