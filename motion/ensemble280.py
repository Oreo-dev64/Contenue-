"""106 - Cet ensemble Nike se vend 280 € sur Vinted: the Running Division."""
from kit26 import *

V = Promo('ensemble280', 10.6, [
    (0, 'hook', {'lines': ['CET ENSEMBLE', 'SE VEND COMBIEN', 'SUR VINTED ?'], 'acc': ('COMBIEN',), 'key': 'rd'}),
    (1.52, 'price', {'key': 'rd', 'price': '280 €', 'ts': 1.6}),
    (3.52, 'hero', {'key': 'rd'}),
    (4.88, 'auth', {'key': 'rd', 't_dest': 6.84}),
    (7.64, 'slam', {'lines': [('ET TU PEUX', 130, WHITE), ('FAIRE PAREIL', 150, GREEN)], 'key': 'rd',
                    'stagger': 0.3}),
    (8.8, 'cta', {'keys': ['rd']}),
])

if __name__ == '__main__':
    V.run()
