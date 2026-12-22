"""Singe W1 - Ce que le singe pense pendant un footing."""
from kit29 import *

V = M29('w_tete', 17.9, [
    (0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('CE QUE LE SINGE', 90), ('PENSE EN', 120), ('COURANT', 150, BLUE, LIME)], 'meme': 'selfie', 'mpos': (540, 1150), 'mh': 440, 'mt': 0.4, 'mrot': -5}),
    (2.8, 'counter', {'theme': 'lime', 'label': 'KM', 'num': 1, 'from': 0, 'frac': 0.25, 'arc': BLUE, 'sub': [('« JE SUIS UNE', 90, None), ('MACHINE »', 120, None)], 'pose': 'shaka'}),
    (5.68, 'counter', {'theme': 'cream', 'label': 'KM', 'num': 2, 'from': 1, 'frac': 0.5, 'arc': ORANGE, 'sub': [('« POURQUOI', 100, None), ("J'AI FAIT ÇA ? »", 90, None)], 'pose': 'cap'}),
    (8.48, 'counter', {'theme': 'red', 'label': 'KM', 'num': 3, 'from': 2, 'frac': 0.75, 'arc': CREAM, 'sub': [("« J'APPELLE", 100, None), ('UN TAXI »', 120, None)], 'pose': 'cap'}),
    (11.04, 'counter', {'theme': 'pink', 'label': 'KM', 'num': 4, 'from': 3, 'frac': 1.0, 'arc': INK, 'sub': [('« EN FAIT…', 100, None), ("J'ADORE COURIR »", 90, None)], 'pose': 'shaka'}),
    (15.04, 'head', {'theme': 'orange', 'y': 480, 'lines': [('ET TOI, TU', 110), ('PENSES À QUOI', 100), ('EN COURANT ?', 120, ORANGE, INK)], 'pose': 'selfie'}),
])

if __name__ == '__main__':
    V.run()
