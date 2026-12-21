"""Singe 02 - Le floco vs le singe: the floco buys a 1:1, the monkey takes authentic Nike in déstockage."""
from kit26 import *

M = dict(mpos=(540, 1080), mh=940)
V = Promo('s_floco', 11.4, [
    (0, 'hook', {'lines': ['LE FLOCO', 'VS', 'LE SINGE'], 'acc': ('SINGE',), 'sz': 150, 'meme': 'cap', 'mpos': (540, 1150),
                 'mh': 860, 'mrot': -6}),
    (1.12, 'slam', {'lines': [('IL ACHÈTE', 130, WHITE), ('UN 1:1', 190, RED)], 'y': 420, 'stagger': 0.45,
                    'stamp': ('1:1', RED, 230, 'LE FLOCO', 1100), 'ts': 1.72}),
    (2.6, 'slam', {'lines': [('ET IL PRIE', 140, WHITE), ('QUE PERSONNE', 120, WHITE), ('LE REMARQUE', 130, RED)],
                   'y': 360, 'stagger': 0.45, 'stamp': ('0 AURA', RED, 190, None, 1150), 'ts': 4.0}),
    (4.88, 'slam', {'lines': [('LE SINGE', 170, YEL)], 'y': 330, 'meme': 'suit', 'mrot': 4, **M}),
    (5.867, 'auth', {'key': 'tokyo', 't_auth': 6.68, 't_dest': 7.56}),
    (8.56, 'slam', {'lines': [('SOIS LE SINGE', 150, YEL)], 'y': 330, 'meme': 'shaka', 'mrot': -4, **M}),
    (9.76, 'cta', {'txt': 'FOURNISSEUR EN BIO'}),
], singe=True)

if __name__ == '__main__':
    V.run()
