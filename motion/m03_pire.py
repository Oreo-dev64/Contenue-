"""Sidorf M03 - Le pire achat de ta vie."""
from kit31 import *  # noqa: F401,F403

PP = (800, 520)
V = Main('m_pire', 10.8, [
    (0, {'bg': 'blur:v8b', 'card': 3}),
    (1.68, {'bg': 'blur:v8b', 'card': 3, 'price': ('180 €', 'DÉJÀ PORTÉ', 1.7, None), 'pp': PP, 'shake': [1.68]}),
    (4.72, {'bg': 'clip:v6jog', 'top': 'MOI : NEUFS|AUTHENTIQUES', 'big': ('NEUFS', 5.56, YEL)}),
    (6.96, {'bg': 'clip:v8b', 'top': 'EN DÉSTOCKAGE', 'price': ('180 €', 'PRIX VINTED', 7.0, 8.4)}),
    (9.08, {'bg': 'clip:v2lot', 'top': 'DISCORD EN BIO', 'big': ('DISCORD', 9.2, YEL)}),
], top='LE PIRE ACHAT|DE TA VIE')

if __name__ == '__main__':
    V.run()
