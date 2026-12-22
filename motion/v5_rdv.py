"""Singe V5 - Le singe a un rendez-vous : costume ou tenue running ?"""
from kit29 import *

V = M29('v_rdv', 11.6, [
    (0, 'head', {'theme': 'pink', 'y': 300, 'lines': [('LE SINGE A UN', 100), ('RENDEZ-VOUS', 130, PINK, INK)], 'meme': 'selfie', 'mpos': (540, 1100), 'mh': 500, 'mt': 0.3, 'mrot': -5}),
    (1.76, 'duel', {'theme': 'cream', 'q': 'IL MET QUOI ?', 'left': 'suit', 'right': 'kset', 'labels': ['1 : LE COSTUME', '2 : LA TENUE RUNNING'], 't1': 2.72, 't2': 4.8, 'tsel': 7.52, 'pose': 'cap'}),
    (8.56, 'head', {'theme': 'lime', 'y': 300, 'lines': [('ÉVIDEMMENT.', 130, LIME, BLUE)], 'meme': 'shaka', 'mpos': (540, 1000), 'mh': 560, 'mt': 8.7, 'mrot': -5}),
    (9.52, 'head', {'theme': 'orange', 'y': 520, 'lines': [('ET TOI, TU', 120), ('CHOISIS', 140), ('QUOI ?', 170, ORANGE, INK)], 'pose': 'suit'}),
])

if __name__ == '__main__':
    V.run()
