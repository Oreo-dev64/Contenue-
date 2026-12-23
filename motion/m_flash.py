"""Singe M06 (motion design) - Flash spécial: un singe a trouvé la réserve secrète des Nike, les revendeurs sont furieux."""
from kit28 import *

V = Motion('h_flash', 10.4, [
    (0, 'news', {'theme': 'blue', 'title': 'FLASH SPÉCIAL', 'smeme': 'cap', 'screen': LIME,
                 'ticker': 'UN SINGE A TROUVÉ LA RÉSERVE SECRÈTE DES NIKE'}),
    (1.55, 'head', {'theme': 'orange', 'y': 270, 'lines': [('UN SINGE A TROUVÉ', 70), ('LA RÉSERVE', 130, CREAM, INK),
                                                          ('SECRÈTE', 130)],
                    'meme': 'suit', 'mpos': (540, 1100), 'mh': 520, 'mt': 2.1, 'mrot': -5}),
    (4.56, 'news', {'theme': 'cream', 'title': 'FINS DE SÉRIES', 'key': 'aero', 'screen': BLUE,
                    'ticker': "DES PIÈCES D'ORIGINE"}),
    (6.88, 'head', {'theme': 'red', 'y': 420, 'lines': [('LES REVENDEURS', 80), ('SONT', 100), ('FURIEUX', 170, RED, CREAM)]}),
    (8.69, 'cta', {'theme': 'lime', 'lines': [('TOUTES LES INFOS', 70), ('MON PROFIL', 110, LIME, INK)],
                   'meme': 'selfie', 'mpos': (280, 1060), 'mh': 420, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
