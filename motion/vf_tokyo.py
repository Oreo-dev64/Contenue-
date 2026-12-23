"""Video 83 (~24.0 s): VRAI vs FAUX pantalon Nike au swoosh vert (Tokyo). Fake = the user's photo 2 (on a bed),
real = Drive IMG_8316 (authentic). Points: 01 le swoosh (vert fluo / vert menthe), 02 le cordon (logos Nike /
simples tirets), 03 les jambes (panneaux mesh / tissu uni). Engine: vf.py."""
from vf import *

c = Cfg()
c.NAME = 'vf_tokyo'
c.SP = 1.1
c.DUR = 24.0
c.VO = os.path.join(VO23, 'tokyo.mp3')
c.WORDS = os.path.join(VO23, 'tokyo.json')
c.VRAI = os.path.join(SCR, 'tokyo', 'photo.png')
c.FAUX = os.path.join(FF, '2.jpg')
c.HOOK_V = (160, 0, 920, 1080)
c.HOOK_F = (0, 0, 736, 981)
c.HOOK_SPLIT = "c'est"
c.POINTS = [('LE SWOOSH', (650, 220, 820, 503), (470, 180, 600, 400), 'VERT FLUO', 'VERT MENTHE'),
            ('LE CORDON', (470, 80, 630, 345), (275, 30, 405, 250), 'LOGOS NIKE', 'SIMPLES TIRETS'),
            ('LES JAMBES', (360, 430, 640, 900), (300, 330, 580, 800), 'PANNEAUX MESH', 'TISSU UNI')]
c.ACC = {'VERT,': GREEN, 'SWOOSH': GREEN}

if __name__ == '__main__':
    VF(c).run()
