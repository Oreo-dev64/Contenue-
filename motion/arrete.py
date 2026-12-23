"""100 - Arrête d'acheter tes pantalons Nike sur Vinted: Vinted prices stamped, then authentique / déstockage."""
from kit26 import *

V = Promo('arrete', 12.3, [
    (0, 'hook', {'lines': ['ARRÊTE', "D'ACHETER TES", 'NIKE SUR VINTED'], 'acc': ('ARRÊTE', 'VINTED'), 'key': 'aero'}),
    (2.44, 'hero', {'key': 'aero', 'tag': False}),
    (3.12, 'price', {'key': 'aero', 'price': '130 €', 'ts': 4.21}),
    (5.24, 'price', {'key': 'tokyo', 'price': '120 €', 'ts': 6.16}),
    (7.24, 'grid', {'keys': ['aero', 'tokyo', 'berlin'], 'green': True}),
    (9.6, 'auth', {'key': 'rd', 't_auth': 9.88}),
    (10.84, 'cta', {}),
])

if __name__ == '__main__':
    V.run()
