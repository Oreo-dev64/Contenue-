"""Sidorf P06 - Ton pantalon running, tu le payes combien ?"""
from kit28 import *

V = Motion('sondage', 10.0, [
    (0, 'head', {'theme': 'blue', 'y': 440, 'lines': [('TON PANTALON', 100), ('RUNNING', 120), ('COMBIEN ?', 160, INK, LIME)]}),
    (2.4, 'product', {'theme': 'cream', 'tag': 'SUR VINTED', 'name': 'BERLIN', 'nsz': 120, 'key': 'berlin', 'price': '70 €', 'ts': 3.28, 'pcol': RED, 'sub': 'SUR VINTED'}),
    (4.36, 'product', {'theme': 'lime', 'tag': 'CHEZ MOI', 'name': 'AUTHENTIQUE', 'nsz': 110, 'key': 'berlin', 'price': '-30 €', 'ts': 5.4, 'pcol': BLUE, 'sub': 'MÊME PANTALON'}),
    (7.96, 'choice', {'theme': 'orange', 'q': 'TON CHOIX ?', 'qsz': 120, 'opts': ['-30 €', '70 €'], 't_sel': 8.3}),
    (9.16, 'cta', {'theme': 'pink', 'lines': [('DISCORD', 120), ('EN BIO', 150, PINK, INK)], 'key': 'berlin'})
], main=True)

if __name__ == '__main__':
    V.run()
