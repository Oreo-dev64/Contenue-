"""Singe M03 (motion design) - Inventaire du singe: Aeroswift, Berlin, ensemble Running Division."""
from kit28 import *

V = Motion('g_inventaire', 11.9, [
    (0, 'head', {'theme': 'orange', 'y': 360, 'lines': [('INVENTAIRE', 110), ('DU SINGE', 140, CREAM, INK)],
                 'meme': 'shaka', 'mpos': (540, 1060), 'mh': 560, 'mt': 0.5, 'mrot': 5}),
    (1.68, 'trio', {'theme': 'cream', 'label': 'INVENTAIRE', 'keys': ['aero', 'berlin', 'rd'], 'times': [1.84, 3.2, 4.16],
                    'cols': [BLUE, ORANGE, PINK]}),
    (5.92, 'head', {'theme': 'blue', 'y': 280, 'lines': [('PIÈCES', 140), ("D'ORIGINE", 120, INK, LIME),
                                                        ('SORTIES DES SURPLUS', 56), ('DE MAGASINS', 56)],
                    'meme': 'suit', 'mpos': (540, 1130), 'mh': 460, 'mt': 6.6, 'mrot': -5}),
    (8.88, 'choice', {'theme': 'lime', 'q': 'MÊME INVENTAIRE ?', 'qsz': 80, 'opts': ['OUI', 'CARRÉMENT'], 't_sel': 9.6}),
    (10.24, 'cta', {'theme': 'pink', 'meme': 'cap', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
