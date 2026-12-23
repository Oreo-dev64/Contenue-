"""Video 49 (~19.3 s): dark motion design - 'Non mais serieux... y'a encore des gros flocos qui lachent 180 balles
pour l'ensemble Nike Zabuza ?!' bande de gros fils de [BIP], supplier has it, 3x moins cher, Discord en bio."""
import os
from dark import Video, SCR, RED, VOLT, WHITE, INK

CFG = dict(
    name='zab', dur=19.3, vo=os.path.join(SCR, 'dl_vo15', 'zab.mp3'),
    vinted=os.path.join(SCR, 'zab', 'vinted.png'), crop=(0, 535, 1170, 2030),
    price_box=(70, 1340, 660, 1475), price=180,
    cut=os.path.join(SCR, 'zab', 'cut.png'), prod_h=760,
    t=dict(bip=8.56, ring=2.92, count=5.48, sup=9.12, prod=10.24, auth=11.76, dest=12.56, split=13.44, three=14.16,
           whisper=14.86, cta=15.7, ptr=15.96, bio=16.52),
    stamps=[(6.56, 'GROS FLOCOS', 110, RED)], cnt_sc=0.68,
    pills=[],
    words=[(0.08, 'NON'), (0.2, 'MAIS'), (0.44, 'SÉRIEUX...'),
           (1.24, "Y'A"), (1.44, 'ENCORE'), (1.68, 'DES'), (1.84, 'GROS'), (2.16, 'FLOCOS'),
           (2.52, 'QUI'), (2.6, 'LÂCHENT'), (2.92, '180'), (3.52, 'BALLES'),
           (3.72, 'POUR'), (3.84, "L'ENSEMBLE"), (4.32, 'NIKE'), (4.6, 'ZABUZA ?!'),
           (7.4, 'BANDE'), (7.6, 'DE'), (7.8, 'GROS'), (8.12, 'FILS'), (8.4, 'DE'), (8.56, '#BIP'),
           (9.187, 'MON'), (9.24, 'FOURNISSEUR ?'), (10.133, 'IL'), (10.24, 'A'), (10.4, "L'ENSEMBLE"), (10.96, 'ZABUZA.'),
           (11.76, 'AUTHENTIQUE.'), (12.44, 'EN'), (12.56, 'DÉSTOCKAGE.'),
           (13.44, 'TROIS'), (13.76, 'FOIS'), (13.96, 'MOINS'), (14.16, 'CHER.'),
           (14.86, 'TROIS'), (15.12, 'FOIS.'),
           (15.76, 'LE'), (15.96, 'DISCORD'), (16.24, 'EST'), (16.36, 'EN'), (16.52, 'BIO.'),
           (16.92, 'CEUX'), (17.12, 'QUI'), (17.32, 'SAVENT...'), (18.04, 'SAVENT.')],
    breaks=[0.08, 1.24, 2.52, 3.72, 5.92, 7.4, 9.187, 10.133, 11.76, 13.44, 14.86, 15.76, 16.92],
    accent={'SÉRIEUX...': RED, 'FLOCOS': RED, '180': RED, 'BALLES': RED, 'ZABUZA ?!': RED, 'EUROS...': RED,
            '#BIP': RED, 'FOURNISSEUR ?': 'acc', 'ZABUZA.': 'acc', 'AUTHENTIQUE.': 'acc', 'DÉSTOCKAGE.': 'acc',
            'CHER.': 'acc', 'DISCORD': 'acc', 'BIO.': 'acc', 'SAVENT.': 'acc'},
)

if __name__ == '__main__':
    Video(CFG).run()
