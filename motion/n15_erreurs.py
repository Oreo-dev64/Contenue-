"""Singe N15 - 3 erreurs quand tu achètes ton jogging, tape Sidorf Plug."""
from kit29 import *

V = M29('o_erreurs', 12.3, [
    (0, 'head', {'theme': 'red', 'y': 480, 'lines': [('3 ERREURS', 150, RED, CREAM), ('QUAND TU ACHÈTES', 76), ('TON JOGGING', 110)], 'pose': 'cap'}),
    (2.4, 'list', {'theme': 'cream', 'title': 'LES 3 ERREURS', 'hl': LIME,
                   'rows': [('TU PAYES LE PRIX FORT', 2.48), ("TU PRENDS N'IMPORTE QUOI", 4.72), ('TU CONNAIS PAS LE SINGE', 7.04)],
                   'meme': 'cap', 'mpos': (540, 1290), 'mh': 330, 'mt': 7.6, 'mrot': 6}),
    outro(9.52),
])

if __name__ == '__main__':
    V.run()
