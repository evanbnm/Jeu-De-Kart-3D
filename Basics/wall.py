import numpy as np

def generate_wall(length=20.0, height=5.0, width=2.0):
    # 6 faces, 4 sommets par face, chaque face a ses propres UV
    l = length / 2
    h = height / 2
    w = width / 2

    # On échange X et Z pour tourner le mur de 90° autour de Y
    def rotY(p):
        x, y, z = p
        return (z, y, -x)

    faces = [
        # Face avant
        (rotY((-l, -h,  w)), (0, 0, 1), (1,1,1), (0,0)),
        (rotY(( l, -h,  w)), (0, 0, 1), (1,1,1), (1,0)),
        (rotY(( l,  h,  w)), (0, 0, 1), (1,1,1), (1,1)),
        (rotY((-l,  h,  w)), (0, 0, 1), (1,1,1), (0,1)),
        # Face arrière
        (rotY(( l, -h, -w)), (0, 0, -1), (1,1,1), (0,0)),
        (rotY((-l, -h, -w)), (0, 0, -1), (1,1,1), (1,0)),
        (rotY((-l,  h, -w)), (0, 0, -1), (1,1,1), (1,1)),
        (rotY(( l,  h, -w)), (0, 0, -1), (1,1,1), (0,1)),
        # Face droite
        (rotY(( l, -h,  w)), (1, 0, 0), (1,1,1), (0,0)),
        (rotY(( l, -h, -w)), (1, 0, 0), (1,1,1), (1,0)),
        (rotY(( l,  h, -w)), (1, 0, 0), (1,1,1), (1,1)),
        (rotY(( l,  h,  w)), (1, 0, 0), (1,1,1), (0,1)),
        # Face gauche
        (rotY((-l, -h, -w)), (-1, 0, 0), (1,1,1), (0,0)),
        (rotY((-l, -h,  w)), (-1, 0, 0), (1,1,1), (1,0)),
        (rotY((-l,  h,  w)), (-1, 0, 0), (1,1,1), (1,1)),
        (rotY((-l,  h, -w)), (-1, 0, 0), (1,1,1), (0,1)),
        # Face haut
        (rotY((-l,  h,  w)), (0, 1, 0), (1,1,1), (0,0)),
        (rotY(( l,  h,  w)), (0, 1, 0), (1,1,1), (1,0)),
        (rotY(( l,  h, -w)), (0, 1, 0), (1,1,1), (1,1)),
        (rotY((-l,  h, -w)), (0, 1, 0), (1,1,1), (0,1)),
        # Face bas
        (rotY((-l, -h, -w)), (0, -1, 0), (1,1,1), (0,0)),
        (rotY(( l, -h, -w)), (0, -1, 0), (1,1,1), (1,0)),
        (rotY(( l, -h,  w)), (0, -1, 0), (1,1,1), (1,1)),
        (rotY((-l, -h,  w)), (0, -1, 0), (1,1,1), (0,1)),
    ]

    sommets = []
    for pos, n, c, uv in faces:
        sommets.extend([*pos, *n, *c, *uv])
    sommets_wall = np.array(sommets, dtype=np.float32)

    # 2 triangles par face
    indices = []
    for i in range(0, 24, 4):
        indices.extend([i, i+1, i+2, i, i+2, i+3])
    index_wall = np.array(indices, dtype=np.uint32)

    return sommets_wall, index_wall