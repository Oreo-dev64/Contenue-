"""Singe M07 (motion design) - Météo: orage chez les revendeurs (Aeroswift 130 €), grand soleil chez le singe."""
from kit28 import *

V = Motion('h_meteo', 13.1, [
    (0, 'head', {'theme': 'orange', 'y': 300, 'lines': [('MÉTÉO', 170, ORANGE, INK), ('DU JOUR', 110)],
                 'meme': 'suit', 'mpos': (540, 1080), 'mh': 560, 'mt': 0.4, 'mrot': 4}),
    (1.52, 'weather', {'theme': 'cream', 'sky': 'storm', 'tag': 'CHEZ LES REVENDEURS', 'iy': 470, 'hy': 760,
                       'head': [('ORAGE', 120), ('SUR LES PRIX', 80, CREAM, RED)], 'bolts': [1.9, 3.07, 3.3, 4.6],
                       'key': 'aero', 'kt': 4.04, 'price': '130 €', 'ts': 5.44}),
    (6.6, 'weather', {'theme': 'blue', 'sky': 'sun', 'tag': 'CHEZ LE SINGE', 'iy': 520, 'hy': 860,
                      'head': [('GRAND', 100), ('SOLEIL', 140, INK, SUN)],
                      'meme': 'shaka', 'mpos': (860, 1290), 'mh': 270, 'mt': 7.9, 'mrot': 6}),
    (8.84, 'product', {'theme': 'pink', 'tag': 'FINS DE STOCK NIKE', 'name': "D'ORIGINE", 'nsz': 100, 'key': 'rd', 'dcol': CREAM}),
    (10.8, 'cta', {'theme': 'lime', 'lines': [('LES PRÉVISIONS', 80), ('MON PROFIL', 110, LIME, INK)],
                   'meme': 'cap', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
