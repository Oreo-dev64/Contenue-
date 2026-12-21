"""Singe M08 (motion design) - GPS: itinéraire recalculé, 280 € l'ensemble chez un revendeur, demi-tour, la réserve du singe."""
from kit28 import *

V = Motion('h_gps', 11.8, [
    (0, 'route', {'theme': 'cream', 'tag': 'GPS', 'hy': 320, 'head': [('ITINÉRAIRE', 100), ('RECALCULÉ', 110, CREAM, BLUE)],
                  'pts': [(160, 1330), (420, 1160), (420, 900), (760, 860), (880, 780)], 'rcol': BLUE, 'rd': 1.3}),
    (1.92, 'product', {'theme': 'orange', 'tag': 'VOUS ALLIEZ PAYER', 'name': 'RUNNING DIVISION', 'nsz': 70, 'key': 'rd',
                       'dcol': CREAM, 'price': '280 €', 'ts': 2.8, 'pcol': RED, 'sub': 'CHEZ UN REVENDEUR'}),
    (6.56, 'route', {'theme': 'red', 'hy': 300, 'head': [('FAITES', 90), ('DEMI-TOUR', 130, RED, CREAM)],
                     'pts': [(880, 1330), (880, 980), (600, 860), (600, 1160), (300, 1260)], 'rcol': CREAM,
                     'pcol': INK, 'rd': 0.9}),
    (7.68, 'route', {'theme': 'blue', 'tag': 'DESTINATION', 'hy': 320, 'head': [('LA RÉSERVE', 110, INK, LIME), ('DU SINGE', 110)],
                     'pts': [(150, 1330), (520, 1250), (520, 980), (860, 900)], 'rcol': LIME, 'pcol': ORANGE, 'rd': 1.2,
                     'meme': 'cap', 'mpos': (290, 900), 'mh': 340, 'mt': 9.3, 'mrot': -6}),
    (10.24, 'cta', {'theme': 'lime', 'lines': [('ARRIVÉE', 100), ('MON PROFIL', 110, LIME, INK)],
                    'meme': 'shaka', 'mpos': (280, 1060), 'mh': 400, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
