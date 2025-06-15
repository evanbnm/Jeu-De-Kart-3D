import numpy as np

def generate_wall(lenght=20.0, height=5.0, width=1.0):
    length_wall = lenght
    height_wall = height
    width_wall = width
    half_length = length_wall / 2.0
    half_width = width_wall / 2.0
    half_height = height_wall / 2.0

    # Définition des sommets du mur
    p0 = (-half_width, -half_height, -half_length)  # Coin inférieur gauche
    p1 = (half_width, -half_height, -half_length)   # Coin inférieur droit
    p2 = (half_width, half_height, -half_length)    # Coin supérieur droit
    p3 = (-half_width, half_height, -half_length)   # Coin supérieur gauche
    p4 = (-half_width, -half_height, half_length)   # Coin inférieur gauche arrière
    p5 = (half_width, -half_height, half_length)    # Coin inférieur droit arrière
    p6 = (half_width, half_height, half_length)     # Coin supérieur droit arrière
    p7 = (-half_width, half_height, half_length)    # Coin supérieur gauche arrière
    n0 = (0, 0, -1)  # Normale vers l'avant
    n1 = (0, 0, 1)   # Normale vers l'arrière
    n2 = (-1, 0, 0)  # Normale vers la gauche
    n3 = (1, 0, 0)   # Normale vers la droite
    n4 = (0, 1, 0)   # Normale vers le haut
    n5 = (0, -1, 0)  # Normale vers le bas
    c0 = (1, 1, 1)  # Couleur blanche
    c1 = (1, 1, 1)  # Couleur blanche
    c2 = (1, 1, 1)  # Couleur blanche
    c3 = (1, 1, 1)  # Couleur blanche
    c4 = (1, 1, 1)  # Couleur blanche
    c5 = (1, 1, 1)  # Couleur blanche
    uv0 = (0, 0)  # Coordonnées UV
    uv1 = (1, 0)  # Coordonnées UV
    uv2 = (1, 1)  # Coordonnées UV
    uv3 = (0, 1)  # Coordonnées UV
    uv4 = (0, 0)  # Coordonnées UV
    uv5 = (1, 0)  # Coordonnées UV
    uv6 = (1, 1)  # Coordonnées UV
    uv7 = (0, 1)  # Coordonnées UV
    sommets_wall = np.array([
        *p0, *n0, *c0, *uv0,
        *p1, *n0, *c1, *uv1,
        *p2, *n0, *c2, *uv2,
        *p3, *n0, *c3, *uv3,
        *p4, *n1, *c4, *uv4,
        *p5, *n1, *c5, *uv5,
        *p6, *n1, *c4, *uv6,
        *p7, *n1, *c5, *uv7
    ], dtype=np.float32)

    # Définition des indices pour les triangles
    index_wall = np.array([
        (0, 1, 2), (0, 2, 3),  # Face avant
        (4, 5, 6), (4, 6, 7),  # Face arrière
        (0, 1, 5), (0, 5, 4),  # Face gauche
        (2, 3, 7), (2, 7, 6),  # Face droite
        (3, 0, 4), (3, 4, 7),  # Face supérieure
        (1, 2, 6), (1, 6, 5)   # Face inférieure
    ], dtype=np.uint32)

    return sommets_wall, index_wall