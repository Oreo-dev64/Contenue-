"""Sidorf P03 - T’as payé ton Nike plus de 100 € ? Regarde pas."""
from kit28 import *

V = Motion('plus100', 11.1, [
    (0, 'head', {'theme': 'red', 'y': 360, 'lines': [("T'AS PAYÉ TON NIKE", 80), ('+100 € ?', 190, RED, CREAM), ('REGARDE PAS', 110)]}),
    (4.32, 'product', {'theme': 'cream', 'name': 'AEROSWIFT', 'nsz': 110, 'key': 'aero'}),
    (5.4, 'product', {'theme': 'pink', 'name': 'TOKYO', 'nsz': 120, 'key': 'tokyo', 'dcol': CREAM}),
    (6.12, 'product', {'theme': 'lime', 'tag': 'AUTHENTIQUE', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin'}),
    (7.4, 'head', {'theme': 'blue', 'y': 440, 'lines': [('DÉSTOCKAGE', 130, INK, LIME), ('SANS LE PRIX', 100), ('VINTED', 140)]}),
    (9.88, 'cta', {'theme': 'orange', 'lines': [('DISCORD', 120), ('EN BIO', 150, ORANGE, CREAM)], 'key': 'tokyo'})
], main=True)

if __name__ == '__main__':
    V.run()
