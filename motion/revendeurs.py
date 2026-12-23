"""101 - Les revendeurs Vinted vont me détester: Berlin 70 € on Vinted, 30 € less."""
from kit26 import *

V = Promo('revendeurs', 11.1, [
    (0, 'hook', {'lines': ['LES REVENDEURS', 'VINTED VONT', 'ME DÉTESTER'], 'acc': ('DÉTESTER',), 'key': 'berlin'}),
    (2.48, 'hero', {'key': 'berlin'}),
    (3.6, 'price', {'key': 'berlin', 'price': '70 €', 'ts': 4.08}),
    (5.24, 'minus', {'key': 'berlin', 'old': '70 €', 'new': '−30 €', 'sub': 'MOINS CHER', 'ts': 5.96}),
    (7.2, 'auth', {'key': 'berlin', 't_auth': 8.2}),
    (9.0, 'cta', {'keys': ['berlin']}),
])

if __name__ == '__main__':
    V.run()
