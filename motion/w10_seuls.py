"""Singe W10 - Ce que seuls les coureurs comprennent."""
from kit29 import *

V = M29('w_seuls', 12.8, [
    (0, 'head', {'theme': 'ink', 'y': 460, 'lines': [('SEULS LES', 120), ('COUREURS', 160, INK, LIME), ('COMPRENNENT', 110)], 'pose': 'cap'}),
    (2.72, 'head', {'theme': 'blue', 'y': 300, 'lines': [('LA MÉTÉO', 130), ('10 FOIS', 160, BLUE, CREAM), ('AVANT DE SORTIR', 80)], 'rain': True, 'meme': 'selfie', 'mpos': (540, 1200), 'mh': 400, 'mt': 3.2, 'mrot': -5}),
    (5.6, 'head', {'theme': 'pink', 'y': 300, 'lines': [('LES CHAUSSETTES', 100), ("C'EST SÉRIEUX", 110, PINK, INK)], 'meme': 'suit', 'mpos': (540, 1150), 'mh': 460, 'mt': 6.6, 'mrot': 5}),
    (7.6, 'counter', {'theme': 'lime', 'label': 'KM', 'num': 10, 'from': 0, 'frac': 1.0, 'arc': BLUE, 'sub': [('LE BONHEUR', 120, None)], 'pose': 'shaka'}),
    (11.2, 'head', {'theme': 'orange', 'y': 560, 'lines': [('TU RAJOUTES', 120), ('QUOI ?', 180, ORANGE, INK)], 'pose': 'selfie'}),
])

if __name__ == '__main__':
    V.run()
