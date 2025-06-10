import numpy as np
from Object3D import Object3D
import tool
from Basics.cube import sommets_cube, index_cube

def generate_transformed_cube(position, scale, color, base_cube, base_index, index_offset):
    """ Génère les sommets et indices d’un cube transformé """
    vertices = []
    indices = []

    for vert in base_cube:
        pos = vert[0:3] * scale + position
        normale = vert[3:6]
        uv = vert[9:11]
        transformed = np.concatenate([pos, normale, color, uv])
        vertices.append(transformed)

    for tri in base_index:
        indices.append(tri + index_offset)

    return vertices, indices

def create_kart(shader_program, window):
    base_cube = sommets_cube.reshape(-1, 11)
    base_index = index_cube.flatten()

    all_vertices = []
    all_indices = []
    index_offset = 0

    # Corps du kart
    body_pos = np.array([0.0, 0.2, 0.0])
    body_scale = np.array([1.5, 0.4, 2.0])
    body_color = [1.0, 0.0, 0.0]
    v, i = generate_transformed_cube(body_pos, body_scale, body_color, base_cube, base_index, index_offset)
    all_vertices.extend(v)
    all_indices.extend(i)
    index_offset += len(base_cube)

    # Roues
    wheel_positions = [
        [ 0.8, 0.15,  1.0],
        [-0.8, 0.15,  1.0],
        [ 0.8, 0.15, -1.0],
        [-0.8, 0.15, -1.0]
    ]
    for pos in wheel_positions:
        v, i = generate_transformed_cube(np.array(pos), np.array([0.3, 0.3, 0.3]), [0, 0, 0], base_cube, base_index, index_offset)
        all_vertices.extend(v)
        all_indices.extend(i)
        index_offset += len(base_cube)

    vertices = np.array(all_vertices, dtype=np.float32).flatten()
    indices = np.array(all_indices, dtype=np.uint32)

    vao = tool.load_to_gpu(vertices, indices)
    texture = tool.load_texture("textures/white.png")
    position = np.array([10.0, 3, 10.0, 1.0])
    angle = np.zeros(3)
    size = np.array([1.5, 0.6, 2.0])  # hitbox principale

    return Object3D(vao, position, angle, shader_program, texture, len(indices), size, window)
