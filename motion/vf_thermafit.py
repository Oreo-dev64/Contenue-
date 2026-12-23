"""Video 82 (~24.9 s): VRAI vs FAUX gilet Nike Therma-FIT ADV. Fake = the user's photo 1 (on a hanger), real =
the two authentic photos he sent after it (studio shot with tag; flat lay). Points: 01 le matelassage (motif
régulier / bulles en vrac), 02 le col (écriture discrète / gros logo blanc), 03 le bas (bord élastique / bord plat).
Engine: vf.py."""
from vf import *

c = Cfg()
c.NAME = 'vf_thermafit'
c.SP = 1.1
c.DUR = 24.9
c.VO = os.path.join(VO23, 'thermafit.mp3')
c.WORDS = os.path.join(VO23, 'thermafit.json')
c.VRAI = os.path.join(FF, '6.jpg')
c.FAUX = os.path.join(FF, '1.jpg')
c.HOOK_V = (40, 110, 640, 1000)
c.HOOK_F = (20, 90, 700, 990)
c.HOOK_SPLIT = "c'est"
c.POINTS = [('LE MATELASSAGE', (90, 420, 400, 700), (100, 380, 420, 700), 'MOTIF RÉGULIER', 'BULLES EN VRAC'),
            ('LE COL', (290, 130, 450, 395), (255, 90, 455, 420), 'ÉCRITURE DISCRÈTE', 'GROS LOGO BLANC'),
            ('LE BAS', (60, 520, 340, 985), (40, 560, 300, 990), 'BORD ÉLASTIQUE', 'BORD PLAT')]
c.ACC = {'THERMA-FIT': WHITE}

if __name__ == '__main__':
    VF(c).run()
