from Object3D import Object3D
import tool

import numpy as np
import OpenGL.GL as GL

class ObjectManager:
    def __init__(self):
        self.texture_sol = tool.load_texture('Textures/sol.jpg')
        self.texture_cube = tool.load_texture('Textures/cube.jpg')
        


