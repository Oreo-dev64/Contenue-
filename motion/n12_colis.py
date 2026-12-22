"""Singe N12 - Regarde ce qu'il a reçu (vraie photo de colis client), tape Sidorf Plug."""
from kit29 import *

V = M29('o_colis', 10.5, [
    (0, 'head', {'theme': 'blue', 'y': 560, 'lines': [('REGARDE', 130), ("CE QU'IL", 120), ('A REÇU', 140, BLUE, LIME)], 'pose': 'selfie'}),
    (1.4, 'photo', {'theme': 'cream', 'tag': 'SON COLIS', 'path': '/tmp/claude-0/s/855199242303/scratchpad/haul/colis_blur.jpg', 'crop': (0, 40, 1080, 1280), 'w': 800, 'cy': 860, 'stamp': 'QUE DES NIKE', 'st': 2.05}),
    (4.44, 'product', {'theme': 'lime', 'tag': 'ET IL A PAS PAYÉ', 'name': 'LE PRIX FORT', 'nsz': 96, 'key': 'kset', 'ph': 700, 'cy': 860, 'pose': 'suit'}),
    (6.2, 'head', {'theme': 'orange', 'y': 330, 'lines': [('TU VEUX', 120), ('LE MÊME', 120), ('COLIS ?', 150, ORANGE, INK)], 'meme': 'shaka', 'mpos': (540, 1130), 'mh': 460, 'mt': 6.5, 'mrot': -5}),
    outro(7.33),
])

if __name__ == '__main__':
    V.run()
