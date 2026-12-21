"""109 - Tu veux ce fit sans payer 280 € ? The Running Division set."""
from kit26 import *

V = Promo('memefit', 8.3, [
    (0, 'hook', {'lines': ['TU VEUX CE FIT', 'SANS PAYER', '280 € ?'], 'acc': ('280', '€', '?'), 'key': 'rd'}),
    (2.88, 'hero', {'key': 'rd'}),
    (4.44, 'auth', {'key': 'rd', 't_dest': 5.28}),
    (6.2, 'cta', {'keys': ['rd']}),
])

if __name__ == '__main__':
    V.run()
