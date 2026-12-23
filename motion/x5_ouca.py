"""Singe X5 - Tokyo ou Berlin ?"""
from kit30 import *

V = Native('x_ouca', 11.5, [
    (0, {'bg': 'blur:v8b', 'prod': 'tokyo', 'ph': 880}),
    (1.44, {'bg': 'blur:v8b', 'prod': 'tokyo', 'ph': 880, 'price': ('120 €', 'CHEZ LES REVENDEURS', 2.32, None)}),
    (4.12, {'bg': 'blur:v6jog', 'prod': 'berlin', 'ph': 880, 'price': ('70 €', 'CHEZ LES REVENDEURS', 5.16, None)}),
    (6.36, {'bg': 'clip:v8c', 'mon': ('suit', 790, 1560, 560, 6.5), 'big': ('LES DEUX', 7.4, YEL), 'shake': [7.4]}),
    (8.12, {'bg': 'blur:v8b', 'prod': 'tokyo', 'ph': 880, 'price': ('120 €', None, 8.12, 8.6)}),
    (9.44, {'bg': 'clip:v2lot', 'big': ('1 OU 2 ?', 9.5, YEL), 'mon': ('shaka', 790, 1560, 560, 9.6)}),
], top="TOKYO OU BERLIN ?")

if __name__ == '__main__':
    V.run()
