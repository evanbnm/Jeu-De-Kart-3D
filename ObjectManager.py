import tool
from KartFactory import create_kart
from Object3D import Object3D
from Car import Car
from Basics.sol import generate_sol
from Basics.cube import sommets_cube, index_cube
from Basics.sphere import sommets_sphere, index_sphere
import OpenGL.GL as GL
from CollisionManager import CollisionManager
import glfw
import pyrr


import numpy as np

class ObjectManager:
    def __init__(self,window, shaders):
        self.objects = []
        self.window = window
        self.shaders = shaders

        self.collision_manager = CollisionManager()

        # chargement des textures
        self.default = tool.load_texture('Textures/white.png')
        self.texture_id = tool.load_texture('Textures/texture.jpg')
        self.texture_cube = tool.load_texture('Textures/cube.png')
        self.texture_sol = tool.load_texture('Textures/sol.jpg')
        self.texture_diamond = tool.load_texture('Textures/diamond.png')
        self.texture_mystery = tool.load_texture('Textures/mystery3.png')
        self.texture_route = tool.load_texture('Textures/route.png')

        self.kart = create_kart(self.shaders[0], self.window)

        self.vao_sol = tool.load_to_gpu(*generate_sol(200.0, 10.0))
        self.vao_cube = tool.load_to_gpu(sommets_cube, index_cube)
        self.vao_sphere = tool.load_to_gpu(sommets_sphere, index_sphere)

        self.sol = Object3D(self.vao_sol, np.array([0, 1, 0, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture_route, 2*3, np.array([10, 0, 200], dtype=np.float32),self.window, False)
        self.route2 = Object3D(self.vao_sol, np.array([-95, 1, 105, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture_route, 2*3, np.array([200, 0, 10], dtype=np.float32),self.window, False)
        self.sphere = Object3D(self.vao_sphere, np.array([0.5, 0.5, -2, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.default, len(index_sphere)*3, np.array([1.0, 1.0, 1.0], dtype=np.float32),self.window, False)        
        self.cube = Object3D(self.vao_cube, np.array([0.5, 2, -2, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture_cube, len(index_cube)*3, np.array([1.0, 1.0, 1.0], dtype=np.float32),self.window, False)
        self.cube_item = Object3D(self.vao_cube, np.array([0.0, 2, -5.0, 1], dtype=np.float32),np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture_mystery, len(index_cube)*3, np.array([1.0, 1.0, 1.0], dtype=np.float32), self.window, True)


        self.objects.extend([self.sol, self.route2, self.sphere, self.cube, self.cube_item, self.kart])
        self.time_jump = 0
        self.time_no_jump = 0

    def camera(self):
        pos3 = np.array(self.kart.position[:3], dtype=np.float32)
        dir3 = np.array(self.kart.dir[:3], dtype=np.float32)
        camera_pos = pos3 - 7.0 * dir3 + np.array([0, 2.0, 0.0], dtype=np.float32)
        camera_target = pos3

        view = pyrr.matrix44.create_look_at(eye=camera_pos, target=camera_target, up=np.array([0, 1, 0], dtype=np.float32), dtype=np.float32)
        # Envoie la matrice de vue au shader
        for prog_id in self.shaders:
            GL.glUseProgram(prog_id)
            loc = GL.glGetUniformLocation(prog_id, "view")
            GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, view)

    def render(self):
        self.camera()
        self.cube_item.float()
        for obj in self.objects:
            obj.render()


    def collision(self):
        self.check_on_ground()
        self.collision_manager.apply_collision(self.kart, self.sol)
        self.collision_manager.apply_collision(self.kart, self.route2)

    def check_on_ground(self):
        if self.collision_manager.detect_collision_and_axe(self.kart, self.sol) == 'y':
            self.kart.on_ground = True
        elif self.collision_manager.detect_collision_and_axe(self.kart, self.route2) == 'y':
            self.kart.on_ground = True
        else:
            self.kart.on_ground = False
