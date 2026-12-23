"""Sidorf M06 - Ton pote a paye sa veste Aeroswift 170 EUR (share bait)."""
from kit31 import *  # noqa: F401,F403

V = Main('m_pov', 9.6, [
    (0, {'bg': 'blur:v6vest', 'card': 4, 'price': ('170 €', 'SUR VINTED', 2.08, None), 'pp': (800, 520)}),
    (3.48, {'bg': 'clip:v6vest', 'top': 'TOI : LE DÉSTOCKAGE', 'big': ('NEUVE', 5.44, YEL)}),
    (6.2, {'bg': 'clip:v8a', 'top': 'TOI : LE DÉSTOCKAGE', 'big': ('AUTHENTIQUE', 6.2, WHITE)}),
    (7.12, {'bg': 'clip:v2lot', 'top': 'ENVOIE ÇA|À CE POTE', 'big': ('ENVOIE', 7.12, YEL)}),
], top='QUAND TON POTE PAIE|170 € SA VESTE')

if __name__ == '__main__':
    V.run()
