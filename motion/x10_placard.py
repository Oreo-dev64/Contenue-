"""Singe X10 - Le placard du singe."""
from kit30 import *

V = Native('x_placard', 11.2, [
    (0, {'bg': 'blur:v8a', 'mon': ('selfie', 540, 1020, 780, 0.1)}),
    (2.84, {'bg': 'clip:v2lot', 'shake': [4.36]}),
    (5.24, {'bg': 'clip:v6vest', 'price': ('PRIX FORT', None, 5.5, 6.1), 'pp': (540, 600)}),
    (7.24, {'bg': 'clip:v8c', 'big': ('PLACARD', 9.04, YEL), 'shake': [9.04], 'mon': ('shaka', 790, 1560, 560, 7.3)}),
], top="LE PLACARD|DU SINGE")

if __name__ == '__main__':
    V.run()
