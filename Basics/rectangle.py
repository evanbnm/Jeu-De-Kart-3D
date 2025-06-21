import numpy as np


def generate_rectangle(length, width, center=(0, 0, 0)):
    half_length = length / 2.0
    half_width = width / 2.0
    cx, cy, cz = center

    # Rectangle dans le plan XY, centré en (cx, cy, cz)
    p0 = (cx - half_length, cy - half_width, cz)
    p1 = (cx + half_length, cy - half_width, cz)
    p2 = (cx + half_length, cy + half_width, cz)
    p3 = (cx - half_length, cy + half_width, cz)

    n = (0, 0, 1)  # normale selon Z
    c = (1, 1, 1)
    uv = [(1, 0), (0, 0), (0, 1), (1, 1)]  # <-- inversé

    sommets = np.array(
        [
            *p0,
            *n,
            *c,
            *uv[0],
            *p1,
            *n,
            *c,
            *uv[1],
            *p2,
            *n,
            *c,
            *uv[2],
            *p3,
            *n,
            *c,
            *uv[3],
        ],
        dtype=np.float32,
    )

    f0 = (0, 1, 2)
    f1 = (0, 2, 3)
    index = np.array((f0, f1), np.uint32)

    return sommets, index
