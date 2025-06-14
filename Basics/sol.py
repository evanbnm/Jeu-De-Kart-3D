import numpy as np

length_sol = 200.0  # Longueur du sol (axe X)
width_sol = 10.0    # Largeur du sol (axe Z)

half_length = length_sol / 2.0
half_width = width_sol / 2.0

p0 = (-half_length, 0, -half_width) # Coin inférieur gauche
p1 = (half_length, 0, -half_width)  # Coin inférieur droit
p2 = (half_length, 0, half_width)   # Coin supérieur droit
p3 = (-half_length, 0, half_width)  # Coin supérieur gauche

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
uv2 = (1, 1)
uv3 = (0, 1)

sommets_sol = np.array([
    *p0, *n0, *c0, *uv0,
    *p1, *n1, *c1, *uv1,
    *p2, *n2, *c2, *uv2,
    *p3, *n3, *c3, *uv3,
], dtype=np.float32)

f0 = (0, 1, 2)
f1 = (0, 2, 3)
index_sol = np.array((f0, f1), np.uint32)
