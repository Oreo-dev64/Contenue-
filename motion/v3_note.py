"""Singe V3 - Le singe note ta tenue de running."""
from kit29 import *

V = M29('v_note', 14.8, [
    (0, 'head', {'theme': 'blue', 'y': 300, 'lines': [('LE SINGE', 130), ('NOTE TA', 120), ('TENUE', 170, BLUE, LIME)], 'meme': 'suit', 'mpos': (540, 1150), 'mh': 440, 'mt': 0.5, 'mrot': 5}),
    (2.48, 'score', {'theme': 'cream', 'tag': 'LE VIEUX JOGGING TROUÉ', 'key': 'jog_old', 'ph': 720, 'score': '2/10', 'ts': 4.16, 'scol': RED, 'pose': 'cap'}),
    (5.28, 'score', {'theme': 'pink', 'tag': 'SHORT + CHAUSSETTES HAUTES', 'smeme': 'selfie', 'score': '6/10', 'ts': 7.44, 'scol': ORANGE, 'dcol': CREAM}),
    (8.64, 'score', {'theme': 'lime', 'tag': "L'ENSEMBLE NOIR ET VERT", 'key': 'kset', 'ph': 720, 'score': '10/10', 'ts': 10.32, 'scol': GREEN, 'dcol': CREAM, 'pose': 'shaka'}),
    (11.6, 'comment', {'theme': 'orange', 'title': 'DÉCRIS TA TENUE', 'msg': 'Jogging gris + sweat', 'td': 1.4, 'pose': 'selfie'}),
])

if __name__ == '__main__':
    V.run()
