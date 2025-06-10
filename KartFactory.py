import numpy as np
from Object3D import Object3D
import tool
from Basics.cube import sommets_cube, index_cube

def create_kart(shader_program, window):
    # --- Corps du kart ---
    body_size = np.array([1.5, 0.4, 2.0], dtype=np.float32)
    body_pos = np.array([0.0, 0.2, 0.0, 1.0], dtype=np.float32)

    # --- Roues : 4 petits cubes ---
    wheel_size = np.array([0.3, 0.3, 0.3], dtype=np.float32)
    offset_x = 0.8
    offset_z = 1.0
    wheel_positions = [
        np.array([ offset_x, 0.15,  offset_z, 1.0]),  # avant droit
        np.array([-offset_x, 0.15,  offset_z, 1.0]),  # avant gauche
        np.array([ offset_x, 0.15, -offset_z, 1.0]),  # arrière droit
        np.array([-offset_x, 0.15, -offset_z, 1.0]),  # arrière gauche
    ]

    
    vao = tool.load_to_gpu(sommets_cube, index_cube)

    texture_body = tool.load_texture("textures/white.png")
    texture_wheel = tool.load_texture("textures/diamond.png")

    # Crée les objets OpenGL
    body = Object3D(vao, body_pos, np.zeros(3), shader_program, texture_body, len(index_cube)*3, body_size, window)
    wheels = [
        Object3D(vao, wp, np.zeros(3), shader_program, texture_wheel, len(index_cube)*3, wheel_size, window)
        for wp in wheel_positions
    ]

    return [body] + wheels
