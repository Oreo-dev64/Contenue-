"""Singe G05 - Boss final: le revendeur, attaque spéciale ensemble à 280 €, parade: la planque du singe."""
from kit27 import *

V = Jeu('g_boss', 12.7, [
    (0, 'title', {'lines': [('BOSS', 170, RED), ('FINAL', 130, WHT), ('LE REVENDEUR', 64, YEL)], 'y': 330,
                  'tint': (110, 20, 60)}),
    (2.32, 'boss', {'key': 'rd', 'attack': 'ATTAQUE SPÉCIALE', 'ta': 2.56, 'price': '280 €', 'ts': 4.56}),
    (6.0, 'boss', {'attack': 'PARADE : LA PLANQUE', 'ta': 6.1, 't_hit': 7.5, 'dmg': 0.95,
                   'meme': 'cap', 'mpos': (540, 880), 'mh': 640, 'mt': 6.4, 'mrot': 5}),
    (8.64, 'title', {'lines': [('FINS DE SÉRIES', 66, YEL), ('NIKE', 160, WHT), ('RIEN DE COPIÉ', 66, GRN)],
                     'y': 300, 'meme': 'selfie', 'mpos': (540, 1080), 'mh': 480, 'mt': 9.5, 'mrot': -5}),
    (11.04, 'cta', {'lines': [('LE CODE', 90, WHT), ('MON PROFIL', 100, CYAN)], 'meme': 'suit', 'mpos': (290, 1000), 'mh': 440, 'mrot': -6}),
])

if __name__ == '__main__':
    V.run()
