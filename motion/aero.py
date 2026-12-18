"""Video 48 (~19.5 s): dark motion design - 'Attends... y'a vraiment des gros fils de [BIP] qui achetent la veste
Nike AeroSwift a 130 balles ?!' Gros floco stamp, supplier has the AeroSwift range, 3x moins cher, Discord en bio."""
import os
from dark import Video, SCR, RED, VOLT, WHITE, INK

CFG = dict(
    name='aero', dur=19.5, vo=os.path.join(SCR, 'dl_vo15', 'aero.mp3'),
    vinted=os.path.join(SCR, 'aero', 'vinted.png'), crop=(0, 548, 1170, 2110),
    price_box=(70, 1400, 660, 1540), price=130,
    cut=os.path.join(SCR, 'aero', 'cut.png'), prod_h=980,
    t=dict(bip=2.48, ring=4.8, count=6.56, sup=9.6, prod=10.61, auth=12.16, dest=12.96, split=13.84, three=14.56,
           whisper=15.2, cta=16.2, ptr=16.36, bio=16.88),
    stamps=[(8.24, 'GROS FLOCO', 120, RED)],
    pills=[],
    words=[(0.08, 'ATTENDS...'),
           (0.84, "Y'A"), (1.12, 'VRAIMENT'), (1.6, 'DES'), (1.72, 'GROS'), (2.04, 'FILS'), (2.28, 'DE'), (2.48, '#BIP'),
           (2.949, 'QUI'), (3.04, 'ACHÈTENT'), (3.4, 'LA'), (3.56, 'VESTE'), (3.76, 'NIKE'), (4.04, 'AEROSWIFT'),
           (4.64, 'À'), (4.8, '130'), (5.2, 'BALLES ?!'),
           (8.24, 'GROS'), (8.68, 'FLOCO'), (9.12, 'VA.'),
           (9.733, 'MON'), (9.813, 'FOURNISSEUR ?'), (10.613, 'IL'), (10.68, 'A'), (10.76, 'LA'), (10.88, 'GAMME'),
           (11.16, 'AEROSWIFT.'),
           (12.16, 'AUTHENTIQUE.'), (12.84, 'EN'), (12.96, 'DÉSTOCKAGE.'),
           (13.84, 'TROIS'), (14.16, 'FOIS'), (14.36, 'MOINS'), (14.56, 'CHER.'),
           (15.2, 'TROIS'), (15.52, 'FOIS.'),
           (16.217, 'LE'), (16.36, 'DISCORD'), (16.64, 'EST'), (16.76, 'EN'), (16.88, 'BIO.'),
           (17.28, 'FAIS'), (17.44, 'PAS'), (17.52, 'LE'), (17.6, 'FLOCO...'), (18.24, 'ABONNE-TOI.')],
    breaks=[0.08, 0.84, 2.949, 6.6, 8.24, 9.733, 10.613, 12.16, 13.84, 15.2, 16.217, 17.28],
    accent={'ATTENDS...': RED, '#BIP': RED, 'AEROSWIFT': RED, '130': RED, 'BALLES ?!': RED, '€,': RED, 'FLOCO': RED,
            'FOURNISSEUR ?': 'acc', 'AEROSWIFT.': 'acc', 'AUTHENTIQUE.': 'acc', 'DÉSTOCKAGE.': 'acc', 'CHER.': 'acc',
            'DISCORD': 'acc', 'BIO.': 'acc', 'FLOCO...': RED, 'ABONNE-TOI.': 'acc'},
)

if __name__ == '__main__':
    Video(CFG).run()
