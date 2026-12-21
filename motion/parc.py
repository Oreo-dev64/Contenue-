"""102 - Tout le monde porte ce pantalon au parc: the Tokyo, 120 € on Vinted."""
from kit26 import *

V = Promo('parc', 9.5, [
    (0, 'hook', {'lines': ['TOUT LE MONDE', 'PORTE CE', 'PANTALON'], 'acc': ('PANTALON',), 'key': 'tokyo'}),
    (1.92, 'hero', {'key': 'tokyo'}),
    (3.04, 'price', {'key': 'tokyo', 'price': '120 €', 'ts': 4.24}),
    (5.08, 'auth', {'key': 'tokyo', 't_dest': 5.92, 't_auth': 6.76}),
    (7.52, 'cta', {'keys': ['tokyo']}),
])

if __name__ == '__main__':
    V.run()
