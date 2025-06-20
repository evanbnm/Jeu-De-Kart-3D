import numpy as np
from Python.Object3D import Object3D
import Python.tool as tool
from Basics.cube import sommets_cube, index_cube

def generate_transformed_cube(position, scale, color, base_cube, base_index, index_offset):
    """
    Génère les sommets et indices pour un cube transformé :
        - `position` : décalage spatial du cube dans la scène
        - `scale` : échelle pour chaque axe (taille X, Y, Z)
        - `color` : couleur RGB appliquée à chaque sommet
        - `base_cube` : géométrie brute du cube de base
        - `base_index` : indices du cube de base (pour les triangles)
        - `index_offset` : décalage d'index à appliquer pour concaténer les triangles
    """
    sommets = [] 
    indices = []

    for vert in base_cube: 
        position_space = vert[0:3] * scale + position 
        normale = vert[3:6]
        uv = vert[9:11]
        transformed = np.concatenate([position_space, normale, color, uv])
        sommets.append(transformed)

    for tri in base_index:
        indices.append(tri + index_offset) # 

    return sommets, indices

def create_kart(shader_program, window):
    # Récupération du cube de base (chaque sommet contient 11 valeurs)
    base_cube = sommets_cube.reshape(-1, 11) 
    base_index = index_cube.flatten()

    all_vertices = []  # stocke tous les sommets du kart (corps + roues)
    all_indices = []   # stocke tous les indices
    index_offset = 0   # permet d’éviter que les indices se chevauchent entre les objets

    # ----- CORPS DU KART -----
    body_pos = np.array([0.0, 0.25, 0.0])          # position centrale du corps
    body_scale = np.array([1, 0.5, 2.0])          # [largeur X, hauteur Y, longueur Z]
    body_color = [1.0, 0.0, 0.0]                  # rouge

    # Génère les sommets/indices du corps et les ajoute aux listes globales
    sommets, i = generate_transformed_cube(body_pos, body_scale, body_color, base_cube, base_index, index_offset)
    all_vertices.extend(sommets)
    all_indices.extend(i)
    index_offset += len(base_cube)               # met à jour le décalage d’indices

    # ----- SIEGE DU KART -----
    seat_pos = np.array([0.0, 0.5, -0.4])
    seat_scale = np.array([0.6, 0.6, 0.3])
    seat_color = [0.1, 0.1, 0.1]

    v, i = generate_transformed_cube(seat_pos, seat_scale, seat_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- VOLANT DU KART -----
    steering_pos = np.array([0.0, 0.6, 0.5])
    steering_scale = np.array([0.05, 0.2, 0.4])
    steering_color = [0.0, 0.0, 0.0]

    v, i = generate_transformed_cube(steering_pos, steering_scale, steering_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- SPOILER DU KART -----
    spoiler_pos = np.array([0.0, 0.55, -1.1]) # [ x , y, z ]
    spoiler_scale = np.array([1.2, 0.075, 0.3])  # [largeur X, hauteur Y, longueur Z]
    spoiler_color = [1.0, 0.0, 0.0]

    v, i = generate_transformed_cube(spoiler_pos, spoiler_scale, spoiler_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- AILERON DU KART -----
    fin_pos = np.array([0.0, 0.65, -1.4])       # position de l'aileron 
    fin_scale = np.array([0.3, 0.1, 0.2])       # taille de l'aileron   
    fin_color = [0.0, 0.0, 0.0]                 # couleur noire
    v, i = generate_transformed_cube(fin_pos, fin_scale, fin_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- PARE-CHOC ARRIERE DU KART -----
    bumper_pos = np.array([0.0, 0.3, -1.5])     # position du pare-choc arrière
    bumper_scale = np.array([1.2, 0.1, 0.3])   # taille du pare-choc arrière
    bumper_color = [0.0, 0.0, 0.0]             # couleur noire
    v, i = generate_transformed_cube(bumper_pos, bumper_scale, bumper_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- POT D'ECHAPPEMENT DU KART -----
    exhaust_pos = np.array([-0.3, 0.3, -1.5])  
    exhaust_scale = np.array([0.1, 0.1, 0.1]) #  [largeur X, hauteur Y, longueur Z]   
    exhaust_color = [0.5, 0.5, 0.5]         
    v, i = generate_transformed_cube(exhaust_pos, exhaust_scale, exhaust_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # ----- ROUES DU KART -----
    wheel_size = np.array([0.3, 0.3, 0.3])
    offset_x = 0.64
    offset_z = 1.0
    wheel_y = 0.2

    wheel_positions = [
        [ offset_x, wheel_y,  offset_z],
        [-offset_x, wheel_y,  offset_z],
        [ offset_x, wheel_y, -offset_z],
        [-offset_x, wheel_y, -offset_z]
    ]

    for pos in wheel_positions:
        sommets, i = generate_transformed_cube(np.array(pos), np.array([0.3, 0.3, 0.3]), [0, 0, 0], base_cube, base_index, index_offset)
        all_vertices.extend(sommets)
        all_indices.extend(i)
        index_offset += len(base_cube)

    # ----- CONSTRUCTION DU VAO FINAL -----
    vertices = np.array(all_vertices, dtype=np.float32).flatten()  # tout mettre en 1D pour la carte graphique
    indices = np.array(all_indices, dtype=np.uint32)

    vao = tool.load_to_gpu(vertices, indices)  # envoie les sommets/indices dans le GPU

    # ----- CRÉATION DE L’OBJET 3D DU KART -----
    texture = tool.load_texture("textures/white.png")  # texture blanche par défaut
    position = np.array([0.0, 3.0, -190.0, 1.0])         # position initiale du kart dans le monde
    angle = np.array([0.0,0.0,0.0])                                # aucune rotation au début
    size = np.array([1.5, 0.6, 2.0])                     # taille utilisée pour les collisions

    return Object3D(vao, position, angle, shader_program, texture, len(indices), size, window, False)
