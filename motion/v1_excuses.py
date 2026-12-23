"""Singe V1 - Les excuses pour pas aller courir (vues, question en commentaire)."""
from kit29 import *

V = M29('v_excuses', 11.2, [
    (0, 'head', {'theme': 'ink', 'y': 520, 'lines': [('LES EXCUSES', 130, INK, ORANGE), ('POUR PAS', 120), ('ALLER COURIR', 110)], 'pose': 'cap'}),
    (2.32, 'head', {'theme': 'blue', 'y': 600, 'lines': [('IL FAIT', 130), ('TROP FROID', 150, BLUE, CREAM)], 'snow': True, 'pose': 'cap'}),
    (3.68, 'head', {'theme': 'ink', 'y': 640, 'lines': [('IL PLEUT.', 170, INK, LIME)], 'rain': True, 'pose': 'selfie'}),
    (4.76, 'head', {'theme': 'pink', 'y': 300, 'lines': [("J'AI MAL", 130), ('DORMI', 170, PINK, INK)], 'meme': 'selfie', 'mpos': (540, 1110), 'mh': 480, 'mt': 5.0, 'mrot': -5}),
    (6.08, 'head', {'theme': 'lime', 'y': 300, 'stagger': 1.2, 'lines': [('LA MEILLEURE…', 100), ('DEMAIN, PROMIS', 110, LIME, BLUE)], 'meme': 'suit', 'mpos': (540, 1110), 'mh': 480, 'mt': 7.4, 'mrot': 5}),
    (8.72, 'head', {'theme': 'orange', 'y': 520, 'lines': [("ET TOI, C'EST", 110), ('QUOI TON', 120), ('EXCUSE ?', 160, ORANGE, INK)], 'pose': 'shaka'}),
])

if __name__ == '__main__':
    V.run()
