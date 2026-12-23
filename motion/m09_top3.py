"""Sidorf M09 - Top 3 des Nike running les plus cheres sur Vinted."""
from kit31 import *  # noqa: F401,F403

PP = (800, 520)
V = Main('m_top3', 12.6, [
    (0, {'bg': 'blur:v8b', 'grid': True}),
    (3.12, {'bg': 'blur:v6vest', 'card': 2, 'price': ('180 €', 'N°3', 3.2, None), 'pp': PP}),
    (6.04, {'bg': 'blur:v8b', 'card': 3, 'price': ('180 €', 'N°2', 6.1, None), 'pp': PP}),
    (8.48, {'bg': 'blur:v8a', 'card': 6, 'price': ('260 €', 'N°1', 8.5, None), 'pp': PP, 'shake': [10.08]}),
    (11.2, {'bg': 'clip:v2lot', 'top': 'ÉCRIS « TOP »|EN COMMENTAIRE', 'big': ('TOP', 11.76, YEL)}),
], top='TOP 3 DES NIKE LES|PLUS CHÈRES SUR VINTED')

if __name__ == '__main__':
    V.run()
