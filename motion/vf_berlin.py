"""Video 84 (~24.0 s): VRAI vs FAUX pantalon Nike Berlin. Fake = the user's photo 3 (on a wooden floor), real =
the authentic Berlin pants cut-out from the Drive (berlin/cut.png). Points: 01 le patch jaune (dessins / BERLIN
écrit), 02 le swoosh du patch (orange / rouge), 03 le bas de la jambe (énorme swoosh orange / rien), then a
'GROS FLOCO' stamp. Engine: vf.py."""
from vf import *

c = Cfg()
c.NAME = 'vf_berlin'
c.SP = 1.1
c.DUR = 24.0
c.VO = os.path.join(VO23, 'berlin.mp3')
c.WORDS = os.path.join(VO23, 'berlin.json')
c.VRAI = os.path.join(SCR, 'berlin', 'cut.png')
c.FAUX = os.path.join(FF, '3.jpg')
c.HOOK_V = (0, 0, 1080, 1480)
c.HOOK_F = (90, 0, 640, 760)
c.HOOK_SPLIT = "si"
c.POINTS = [('LE PATCH JAUNE', (790, 560, 1030, 960), (470, 140, 620, 390), 'DES DESSINS', '« BERLIN » ÉCRIT'),
            ('LE SWOOSH DU PATCH', (830, 600, 960, 820), (480, 170, 570, 320), 'ORANGE', 'ROUGE'),
            ('LE BAS DE LA JAMBE', (120, 900, 500, 1530), (190, 560, 370, 860), 'GROS SWOOSH', 'RIEN DU TOUT')]
c.FLOCO = True
c.ACC = {'BERLIN,': GOLD}

if __name__ == '__main__':
    VF(c).run()
