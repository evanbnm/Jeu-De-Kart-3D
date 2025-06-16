import numpy as np

def generate_sol(length_sol, width_sol):
    half_length = length_sol / 2.0
    half_width = width_sol / 2.0

    p0 = (-half_width, 0, -half_length) # Coin inférieur gauche
    p1 = (half_width, 0, -half_length)  # Coin inférieur droit
    p2 = (half_width, 0, half_length)   # Coin supérieur droit
    p3 = (-half_width, 0, half_length)  # Coin supérieur gauche

    n0 = (0, 1, 0)
    n1 = (0, 1, 0)
    n2 = (0, 1, 0)
    n3 = (0, 1, 0)

    c0 = (1, 1, 1)
    c1 = (1, 1, 1)
    c2 = (1, 1, 1)
    c3 = (1, 1, 1)

    uv0 = (0, 0)
    uv1 = (1, 0)
    uv2 = (1, length_sol / 10)
    uv3 = (0, length_sol / 10)

    sommets_sol = np.array([
        *p0, *n0, *c0, *uv0,
        *p1, *n1, *c1, *uv1,
        *p2, *n2, *c2, *uv2,
        *p3, *n3, *c3, *uv3,
    ], dtype=np.float32)

    f0 = (0, 1, 2)
    f1 = (0, 2, 3)
    index_sol = np.array((f0, f1), np.uint32)

    return sommets_sol, index_sol
