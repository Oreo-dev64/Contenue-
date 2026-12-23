"""Sidorf P07 - Tout le monde tape ça sur Vinted."""
from kit28 import *

V = Motion('recherche', 10.2, [
    (0, 'news', {'theme': 'cream', 'title': 'RECHERCHE VINTED', 'key': 'aero', 'screen': BLUE, 'ticker': 'NIKE RUNNING AUTHENTIQUE PAS CHER'}),
    (4.0, 'product', {'theme': 'red', 'tag': 'RÉSULTATS', 'name': 'PRIX PLEIN POT', 'nsz': 100, 'key': 'tokyo', 'dcol': CREAM}),
    (5.84, 'head', {'theme': 'ink', 'y': 480, 'lines': [('LE BON', 110), ('RÉSULTAT', 150, INK, ORANGE), ("N'EST PAS SUR VINTED", 70)]}),
    (8.04, 'cta', {'theme': 'lime', 'lines': [('MON DISCORD', 100), ('EN BIO', 150, LIME, BLUE)], 'key': 'aero'})
], main=True)

if __name__ == '__main__':
    V.run()
