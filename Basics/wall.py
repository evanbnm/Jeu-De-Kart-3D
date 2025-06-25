import numpy as np


def generate_wall(length=20.0, height=5.0, width=2.0):
    l = length / 2
    h = height / 2
    w = width / 2

    faces = [
        # Face avant 
        ((w, -h, -l), (0, 0, 1), (1, 1, 1), (0, 0)),
        ((w, -h, l), (0, 0, 1), (1, 1, 1), (1, 0)),
        ((w, h, l), (0, 0, 1), (1, 1, 1), (1, 1)),
        ((w, h, -l), (0, 0, 1), (1, 1, 1), (0, 1)),
        # Face arrière
        ((-w, -h, l), (0, 0, -1), (1, 1, 1), (0, 0)),
        ((-w, -h, -l), (0, 0, -1), (1, 1, 1), (1, 0)),
        ((-w, h, -l), (0, 0, -1), (1, 1, 1), (1, 1)),
        ((-w, h, l), (0, 0, -1), (1, 1, 1), (0, 1)),
        # Face droite
        ((w, -h, l), (1, 0, 0), (1, 1, 1), (0, 0)),
        ((-w, -h, l), (1, 0, 0), (1, 1, 1), (1, 0)),
        ((-w, h, l), (1, 0, 0), (1, 1, 1), (1, 1)),
        ((w, h, l), (1, 0, 0), (1, 1, 1), (0, 1)),
        # Face gauche
        ((-w, -h, -l), (-1, 0, 0), (1, 1, 1), (0, 0)),
        ((w, -h, -l), (-1, 0, 0), (1, 1, 1), (1, 0)),
        ((w, h, -l), (-1, 0, 0), (1, 1, 1), (1, 1)),
        ((-w, h, -l), (-1, 0, 0), (1, 1, 1), (0, 1)),
        # Face haut
        ((w, h, l), (0, 1, 0), (1, 1, 1), (0, 0)),
        ((-w, h, l), (0, 1, 0), (1, 1, 1), (1, 0)),
        ((-w, h, -l), (0, 1, 0), (1, 1, 1), (1, 1)),
        ((w, h, -l), (0, 1, 0), (1, 1, 1), (0, 1)),
        # Face bas
        ((w, -h, -l), (0, -1, 0), (1, 1, 1), (0, 0)),
        ((-w, -h, -l), (0, -1, 0), (1, 1, 1), (1, 0)),
        ((-w, -h, l), (0, -1, 0), (1, 1, 1), (1, 1)),
        ((w, -h, l), (0, -1, 0), (1, 1, 1), (0, 1)),
    ]

    sommets = []
    for pos, n, c, uv in faces:
        sommets.extend([*pos, *n, *c, *uv])
    sommets_wall = np.array(sommets, dtype=np.float32)

    indices = []
    for i in range(0, 24, 4):
        indices.extend([i, i + 1, i + 2, i, i + 2, i + 3])
    index_wall = np.array(indices, dtype=np.uint32)

    return sommets_wall, index_wall
