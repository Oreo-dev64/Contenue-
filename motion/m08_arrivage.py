"""Sidorf M08 - Arrivage du jour."""
from kit31 import *  # noqa: F401,F403

V = Main('m_arrivage', 12.0, [
    (0, {'bg': 'clip:v2lot'}),
    (1.28, {'bg': 'clip:v8c', 'big': ('VESTES', 1.64, WHITE)}),
    (2.24, {'bg': 'clip:v6jog', 'big': ('PANTALONS', 2.36, WHITE)}),
    (3.16, {'bg': 'clip:v6vest', 'big': ('DOUDOUNES', 3.28, WHITE)}),
    (4.16, {'bg': 'clip:v8a', 'big': ('NIKE', 4.56, YEL), 'shake': [4.56]}),
    (5.92, {'bg': 'clip:v8b', 'top': 'NEUF · EN DÉSTOCKAGE'}),
    (6.84, {'bg': 'blur:v2lot', 'grid': True, 'total': [(6.96, 1070)], 'tfrom': 300, 'top': 'LE MÊME LOT|SUR VINTED'}),
    (9.2, {'bg': 'clip:v2lot', 'top': 'ICI, TU CHOISIS', 'shake': [9.2]}),
    (10.52, {'bg': 'clip:v6vest', 'top': 'DISCORD EN BIO', 'big': ('DISCORD', 10.68, YEL)}),
], top='ARRIVAGE DU JOUR')

if __name__ == '__main__':
    V.run()
