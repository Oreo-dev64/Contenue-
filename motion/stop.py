"""107 - Stop. Avant d'acheter ton prochain fit running: pas de 1:1, pas de floco."""
from kit26 import *

V = Promo('stop', 9.7, [
    (0, 'hook', {'lines': ['STOP.', 'AVANT TON', 'PROCHAIN FIT'], 'acc': ('STOP.',), 'key': 'rd', 'first': 2.0, 'sz': 120}),
    (3.52, 'slam', {'lines': [('PAS DE 1:1', 170, WHITE)], 'xmark': True, 'y': 960}),
    (4.8, 'slam', {'lines': [('PAS DE FLOCO', 150, WHITE)], 'xmark': True, 'y': 960}),
    (5.68, 'auth', {'key': 'berlin', 't_auth': 6.32, 't_dest': 7.2}),
    (8.08, 'cta', {}),
])

if __name__ == '__main__':
    V.run()
