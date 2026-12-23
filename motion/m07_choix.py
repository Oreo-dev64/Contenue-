"""Sidorf M07 - Vinted ou destockage ? Split screen."""
from kit31 import *  # noqa: F401,F403

V = Main('m_choix', 11.6, [
    (0, {'bg': 'clip:v6jog', 'split': 3, 'rt': 0.96,
         'price': ('180 €', 'DÉJÀ PORTÉ', 4.08, None), 'pp': (300, 640),
         'big': ('NEUF', 7.84, YEL), 'by': 1290}),
    (9.2, {'bg': 'clip:v2lot', 'top': 'GAUCHE OU DROITE ?', 'big': ('G OU D ?', 9.4, YEL)}),
], top='VINTED OU|DÉSTOCKAGE ?')

if __name__ == '__main__':
    V.run()
