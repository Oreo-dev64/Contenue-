"""Sidorf M10 - L'erreur que tout le monde fait."""
from kit31 import *  # noqa: F401,F403

V = Main('m_erreur', 10.7, [
    (0, {'bg': 'blur:v6vest', 'card': 5}),
    (1.973, {'bg': 'blur:v6vest', 'card': 5, 'price': ('130 €', 'SUR VINTED', 2.16, None), 'pp': (800, 520),
             'shake': [2.16]}),
    (5.16, {'bg': 'clip:v6vest', 'top': 'NEUVE · EN DÉSTOCKAGE', 'big': ('NEUVE', 5.52, YEL)}),
    (7.2, {'bg': 'clip:v8c', 'top': 'NEUVE · EN DÉSTOCKAGE'}),
    (8.0, {'bg': 'clip:v2lot', 'big': ('STOP', 8.16, RED), 'shake': [8.16]}),
    (9.48, {'bg': 'clip:v8a', 'top': 'LIEN EN BIO'}),
], top="L'ERREUR QUE|TOUT LE MONDE FAIT")

if __name__ == '__main__':
    V.run()
