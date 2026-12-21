"""Singe G01 - Nouvelle quête: pantalon Tokyo 120 € chez les revendeurs, le singe a la carte au trésor."""
from kit27 import *

V = Jeu('g_quete', 12.8, [
    (0, 'title', {'lines': [('NOUVELLE', 96, CYAN), ('QUÊTE !', 150, YEL), ('DU NIKE SANS', 56, WHT),
                            ('SE FAIRE PLUMER', 56, WHT)], 'y': 240,
                  'meme': 'shaka', 'mpos': (540, 1080), 'mh': 520, 'mt': 1.2, 'mrot': -6}),
    (3.68, 'item', {'key': 'tokyo', 'banner': 'OBJET REPÉRÉ', 'rarity': 'ÉPIQUE', 'rcol': PINK,
                    'ch': 760, 'cy': 700, 'price': '120 €', 'ts': 7.92}),
    (9.0, 'title', {'lines': [('LE SINGE A', 70, WHT), ('LA CARTE', 110, YEL), ('AU TRÉSOR', 110, YEL)], 'y': 240,
                    'meme': 'cap', 'mpos': (540, 1060), 'mh': 560, 'mt': 9.6, 'mrot': 5}),
    (11.3, 'cta', {'meme': 'suit', 'mpos': (290, 980), 'mh': 460, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
