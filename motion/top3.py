"""104 - Top 3 pièces Nike running que tu payes trop cher sur Vinted."""
from kit26 import *

V = Promo('top3', 16.0, [
    (0, 'hook', {'lines': ['3 PIÈCES NIKE', 'QUE TU PAYES', 'TROP CHER'], 'acc': ('TROP', 'CHER'), 'key': 'rd'}),
    (3.36, 'rank', {'key': 'berlin', 'n': '#3', 'price': '70 €', 'ts': 5.16}),
    (6.32, 'rank', {'key': 'tokyo', 'n': '#2', 'price': '120 €', 'ts': 8.16}),
    (9.12, 'rank', {'key': 'rd', 'n': '#1', 'price': '280 €', 'ts': 11.68}),
    (13.08, 'grid', {'keys': ['berlin', 'tokyo', 'rd'], 'green': True}),
    (14.9, 'cta', {'keys': ['berlin', 'tokyo', 'rd']}),
])

if __name__ == '__main__':
    V.run()
