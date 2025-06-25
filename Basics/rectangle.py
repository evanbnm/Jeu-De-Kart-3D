import numpy as np


def generate_rectangle(length, width):
    half_length = length / 2.0
    half_width = width / 2.0

    # Rectangle dans le plan XY
    p0 = (-half_length, -half_width, 0)
    p1 = ( half_length, -half_width, 0)
    p2 = ( half_length,  half_width, 0)
    p3 = (-half_length,  half_width, 0)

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
