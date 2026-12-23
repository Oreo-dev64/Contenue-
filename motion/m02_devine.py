"""Sidorf M02 - Devine le prix de cette veste sur Vinted."""
from kit31 import *  # noqa: F401,F403

PP = (800, 520)
V = Main('m_devine', 10.8, [
    (0, {'bg': 'blur:v8a', 'card': 6, 'price': ('? €', 'SUR VINTED', 0.0, None), 'pp': PP}),
    (2.32, {'bg': 'blur:v8a', 'card': 6, 'price': ('100 €', None, 2.32, 2.9), 'pp': PP}),
    (3.227, {'bg': 'blur:v8a', 'card': 6, 'price': ('150 €', None, 3.227, 3.9), 'pp': PP}),
    (4.16, {'bg': 'blur:v8a', 'card': 6, 'price': ('260 €', 'SUR VINTED', 4.16, None), 'pp': PP,
            'shake': [4.72]}),
    (5.813, {'bg': 'clip:v8a', 'top': 'MOI : NEUF|EN DÉSTOCKAGE', 'big': ('NEUF', 7.28, YEL)}),
    (8.72, {'bg': 'clip:v8c', 'top': 'ÉCRIS « TRAIL »|EN COMMENTAIRE', 'big': ('TRAIL', 9.04, YEL)}),
], top='DEVINE LE PRIX|DE CETTE VESTE')

if __name__ == '__main__':
    V.run()
