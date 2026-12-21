"""Singe M05 (motion design) - Boss final le revendeur, attaque ensemble à 280 €, parade: la planque du singe."""
from kit28 import *

V = Motion('g_boss', 12.7, [
    (0, 'head', {'theme': 'red', 'y': 360, 'lines': [('BOSS', 190), ('FINAL', 150, RED, CREAM), ('LE REVENDEUR', 70)]}),
    (2.32, 'product', {'theme': 'orange', 'tag': 'ATTAQUE SPÉCIALE', 'name': 'RUNNING DIVISION', 'nsz': 70, 'key': 'rd',
                       'price': '280 €', 'ts': 4.56, 'pcol': RED, 'sub': 'DÉGÂTS'}),
    (6.0, 'head', {'theme': 'blue', 'y': 280, 'lines': [('TA PARADE', 90), ('LA PLANQUE', 120, INK, LIME),
                                                       ('DU SINGE', 120)],
                   'meme': 'cap', 'mpos': (540, 1110), 'mh': 480, 'mt': 7.3, 'mrot': 5}),
    (8.64, 'head', {'theme': 'cream', 'y': 300, 'lines': [('FINS DE SÉRIES', 80), ('NIKE', 190, CREAM, BLUE),
                                                         ('RIEN DE COPIÉ', 80)],
                    'meme': 'selfie', 'mpos': (540, 1130), 'mh': 420, 'mt': 9.5, 'mrot': -6}),
    (11.04, 'cta', {'theme': 'lime', 'lines': [('LE CODE', 100), ('MON PROFIL', 100, LIME, INK)],
                    'meme': 'suit', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
