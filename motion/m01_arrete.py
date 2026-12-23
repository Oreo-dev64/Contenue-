"""Sidorf M01 - Arrete d'acheter tes Nike running sur Vinted."""
from kit31 import *  # noqa: F401,F403

PP = (800, 520)
V = Main('m_arrete', 11.6, [
    (0, {'bg': 'blur:v8b', 'grid': True, 'big': ('STOP', -0.3, RED), 'by': 980}),
    (2.32, {'bg': 'blur:v8b', 'card': 3}),
    (3.12, {'bg': 'blur:v8b', 'card': 3, 'price': ('180 €', 'SUR VINTED', 3.14, None), 'pp': PP, 'shake': [3.12]}),
    (5.2, {'bg': 'blur:v6vest', 'card': 4, 'price': ('170 €', 'SUR VINTED', 5.22, None), 'pp': PP}),
    (7.36, {'bg': 'clip:v8a', 'top': 'MOI : LES MÊMES|EN DÉSTOCKAGE', 'big': ('NEUVES', 8.68, YEL)}),
    (9.28, {'bg': 'clip:v6jog', 'top': 'MOI : LES MÊMES|EN DÉSTOCKAGE', 'shake': [9.28]}),
    (10.12, {'bg': 'clip:v2lot', 'top': 'DISCORD EN BIO', 'big': ('DISCORD', 10.24, YEL)}),
], top="ARRÊTE D'ACHETER TES|NIKE SUR VINTED")

if __name__ == '__main__':
    V.run()
