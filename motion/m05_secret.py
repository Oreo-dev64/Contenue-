"""Sidorf M05 - Ce que les revendeurs veulent pas que tu saches."""
from kit31 import *  # noqa: F401,F403

V = Main('m_secret', 11.7, [
    (0, {'bg': 'clip:v2lot', 'dark': 0.3}),
    (2.347, {'bg': 'clip:v6jog', 'big': ('DÉSTOCKAGE', 2.48, YEL)}),
    (4.56, {'bg': 'clip:v8c', 'big': ('NEUFS', 5.92, WHITE), 'shake': [5.92]}),
    (6.64, {'bg': 'blur:v8b', 'card': 3, 'price': ('180 €', 'SUR VINTED', 7.56, None), 'pp': (800, 520)}),
    (9.16, {'bg': 'clip:v6vest', 'top': "MOI, J'Y AI ACCÈS", 'big': ('ACCÈS', 10.04, YEL)}),
    (10.6, {'bg': 'clip:v8a', 'top': 'LIEN EN BIO'}),
], top='CE QUE LES REVENDEURS|VEULENT PAS QUE TU SACHES')

if __name__ == '__main__':
    V.run()
