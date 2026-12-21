"""Singe G03 - Inventaire du singe: Aeroswift, Berlin, ensemble Running Division."""
from kit27 import *

V = Jeu('g_inventaire', 11.9, [
    (0, 'title', {'lines': [('INVENTAIRE', 90, YEL), ('DU SINGE', 100, WHT)], 'y': 300,
                  'meme': 'shaka', 'mpos': (540, 980), 'mh': 640, 'mt': 0.5, 'mrot': 5}),
    (1.68, 'inventory', {'keys': ['aero', 'berlin', 'rd'], 'times': [1.84, 3.2, 4.16]}),
    (5.92, 'title', {'lines': [('PIÈCES', 120, WHT), ("D'ORIGINE", 100, GRN), ('SORTIES DES', 52, CYAN),
                               ('SURPLUS DE MAGASINS', 46, CYAN)], 'y': 260,
                     'meme': 'suit', 'mpos': (540, 1080), 'mh': 520, 'mt': 6.6, 'mrot': -5}),
    (8.88, 'menu', {'q': 'MÊME INVENTAIRE ?', 'opts': ['OUI', 'BIEN SÛR'], 'sel': 0}),
    (10.24, 'cta', {'meme': 'cap', 'mpos': (290, 980), 'mh': 460, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
