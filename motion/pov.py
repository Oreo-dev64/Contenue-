"""105 - POV: tu payes plus jamais tes Nike au prix Vinted."""
from kit26 import *

V = Promo('pov', 11.1, [
    (0, 'hook', {'lines': ['POV :', 'TU PAYES PLUS', 'JAMAIS TES NIKE', 'AU PRIX VINTED'], 'acc': ('JAMAIS', 'POV'),
                 'key': 'aero', 'sz': 118, 'first': 1.5}),
    (3.76, 'hero', {'key': 'aero'}),
    (4.88, 'hero', {'key': 'tokyo'}),
    (5.6, 'hero', {'key': 'berlin'}),
    (6.32, 'hero', {'key': 'rd'}),
    (7.52, 'auth', {'key': 'aero', 't_dest': 8.56}),
    (9.52, 'cta', {}),
])

if __name__ == '__main__':
    V.run()
