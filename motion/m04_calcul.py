"""Sidorf M04 - Fais le calcul avec moi: 150 + 180 + 130 = 460 EUR sur Vinted."""
from kit31 import *  # noqa: F401,F403

ROW = [(1, 200, 800, 0.5, 0.0), (2, 540, 800, 0.5, 0.0), (5, 880, 800, 0.5, 0.0)]
TOT = [(2.48, 150), (4.507, 330), (6.373, 460)]
V = Main('m_calcul', 12.5, [
    (0, {'bg': 'blur:v6vest', 'row': ROW, 'total': TOT, 'tp': (540, 1240)}),
    (7.32, {'bg': 'blur:v6vest', 'row': ROW, 'total': TOT, 'tfrom': 460, 'tp': (540, 1240), 'shake': [7.32]}),
    (9.413, {'bg': 'clip:v8b', 'top': 'MOI, JE PAIE|JAMAIS ÇA', 'big': ('JAMAIS', 10.0, YEL)}),
    (10.8, {'bg': 'clip:v2lot', 'top': 'ÉCRIS « CALCUL »|EN COMMENTAIRE', 'big': ('CALCUL', 11.44, YEL)}),
], top='FAIS LE CALCUL|AVEC MOI')

if __name__ == '__main__':
    V.run()
