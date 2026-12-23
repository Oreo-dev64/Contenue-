"""Singe X9 - 3 signes que tu paies ton Nike trop cher."""
from kit30 import *

V = Native('x_signes', 11.3, [
    (0, {'bg': 'clip:v8b'}),
    (2.88, {'bg': 'clip:v6jog', 'big': ('1', 2.88, WHITE)}),
    (5.2, {'bg': 'clip:v8c', 'big': ('2', 5.2, WHITE)}),
    (7.36, {'bg': 'clip:v2lot', 'big': ('3', 7.36, YEL), 'shake': [7.36], 'mon': ('cap', 790, 1560, 560, 8.9)}),
    (9.76, {'bg': 'clip:v6vest', 'big': ('1, 2 OU 3 ?', 9.8, YEL), 'mon': ('shaka', 790, 1560, 560, 9.8)}),
], top="3 SIGNES QUE TU PAIES|TON NIKE TROP CHER")

if __name__ == '__main__':
    V.run()
