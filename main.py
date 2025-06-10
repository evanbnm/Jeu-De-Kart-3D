#!/usr/bin/env python3

import OpenGL.GL as GL
import glfw
import numpy as np
import pyrr
from ctypes import *

import tool
from Basics.sol import sommets_sol, index_sol, size_sol
from Basics.cube import sommets_cube, index_cube
from Basics.sphere import sommets_sphere, index_sphere
from KartFactory import create_kart  

from Object3D import Object3D
from CollisionManager import CollisionManager
from Car import Car

class Game(object):
    """ fenêtre GLFW avec openGL """
    def __init__(self):
        self.window = self.init_window()
        self.init_context()
        self.init_programs()
        self.init_data()
        self.i = 0
        self.j = 0
        #self.position = pyrr.Vector4([10.0, 3.0, 10.0, 1.0])
        #self.angle = pyrr.Vector3([0.0, 0.0, 0.0])
        self.velocity = pyrr.Vector4([0.0, 0.0, 0.0, 1.0])
        self.gravity = pyrr.Vector4([0.0, -9.81, 0.0, 0.0])

        self.up = pyrr.Vector3([0.0, 1.0, 0.0])
        self.speed = 20

        self.collision_manager = CollisionManager()


    def init_window(self):
        # initialisation de la librairie glfw et du context opengl associé
        glfw.init()
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
        glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL.GL_TRUE)
        glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
        # création et parametrage de la fenêtre
        self.screen_size = glfw.get_video_mode(glfw.get_primary_monitor()).size
        glfw.window_hint(glfw.RESIZABLE, True)
        window = glfw.create_window(self.screen_size[0], self.screen_size[1], 'OpenGL', None, None)
        # parametrage de la fonction de gestion des évènements
        glfw.set_key_callback(window, self.key_callback)
        return window

    def init_context(self):
        # activation du context OpenGL pour la fenêtre
        glfw.make_context_current(self.window)
        glfw.swap_interval(1)
        # activation de la gestion de la profondeur
        GL.glEnable(GL.GL_DEPTH_TEST)

    def init_programs(self):
        self.program = tool.create_program_from_file('Shaders/phong.vert', 'Shaders/phong.frag')
        GL.glUseProgram(self.program)
        proj4 = pyrr.matrix44.create_perspective_projection_matrix(50, self.screen_size[0] / self.screen_size[1] , 0.5, 50)

        # Envoie la matrice de projection au shader
        prog = GL.glGetIntegerv(GL.GL_CURRENT_PROGRAM)
        loc = GL.glGetUniformLocation(prog, "projection")
        GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, proj4)
        
    def init_data(self):
        uv0 = (0, 0)
        uv1 = (1, 0)
        uv2 = (0, 1)
        uv3 = (1, 1)

        sommets = np.array([
            # pos         normale                    couleur      uv
            0, 0, 0,      0, 0, 1,                 1, 1, 1,     *uv0,
            1, 0, 0,     -0.5774, -0.5774, -0.5774, 1, 1, 1,    *uv1,
            0, 1, 0,     -0.5774, -0.5774, -0.5774, 1, 1, 1,    *uv2,
            0, 0, 1,     -0.5, -0.5, 0.707,         1, 1, 1,    *uv3,
        ], np.float32)
        index=np.array(((0, 1, 2), (1, 3, 2)), np.uint32)

        # chargement des textures
        self.default = tool.load_texture('Textures/white.png')
        self.texture_id = tool.load_texture('Textures/texture.jpg')
        self.texture_cube = tool.load_texture('Textures/cube.png')
        self.texture_sol = tool.load_texture('Textures/sol.jpg')
        self.texture_diamond = tool.load_texture('Textures/diamond.png')

        self.kart = create_kart(self.program, self.window)

        self.vao = tool.load_to_gpu(sommets, index)
        self.vao_sol = tool.load_to_gpu(sommets_sol, index_sol)
        self.vao_cube = tool.load_to_gpu(sommets_cube, index_cube)
        self.vao_kart = self.kart.vao  # On suppose que le kart a été créé avec create_kart
        self.vao_sphere = tool.load_to_gpu(sommets_sphere, index_sphere)

        self.sol = Object3D(self.vao_sol, np.array([0, 1, 0, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.program, self.texture_sol, 2*3, np.array([size_sol, 0, size_sol], dtype=np.float32),self.window)
        self.sphere = Object3D(self.vao_sphere, np.array([0.5, 0.5, -2, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.program, self.default, len(index_sphere)*3, np.array([1.0, 1.0, 1.0], dtype=np.float32),self.window)
<<<<<<< HEAD
        #self.cube = Object3D(self.vao_cube, np.array([-10.0, 0.0, 10.0, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.program, self.texture_cube, 6*3*3, np.array([1.0, 1.0, 1.0], dtype=np.float32),self.window)
        

=======
        self.cube = Object3D(self.vao_cube, np.array([-10.0, 5.0, 10.0, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.program, self.texture_cube, 6*3*3, np.array([1.0, 1.0, 1.0], dtype=np.float32),self.window)
        self.car = Car(self.cube)
>>>>>>> 468f115425943aa2031553a907d0920ec9d37230

    def run(self):
        # boucle d'affichage
        last_time = glfw.get_time()
        while not glfw.window_should_close(self.window):

            GL.glClearColor(0.5, 0.5, 0.5, 1.0)
            # nettoyage de la fenêtre : fond et profondeur
            GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)

            # temps entre deux frames
            now = glfw.get_time()
            dt = now - last_time
            last_time = now

            #rotation
            if glfw.get_key(self.window, glfw.KEY_I) == glfw.PRESS:
                self.angle[0] = min(89*np.pi/180, self.angle[0] + 1 * dt)
            if glfw.get_key(self.window, glfw.KEY_K) == glfw.PRESS:
                self.angle[0] = max(-89*np.pi/180, self.angle[0] - 1 * dt)

<<<<<<< HEAD
            # self.cube.move(self.speed, dt)
            # self.collision_manager.apply_collision(self.cube, self.sol)
            # self.collision_manager.apply_collision(self.cube, self.sphere)

            self.kart.move(self.speed, dt)
            self.collision_manager.apply_collision(self.kart, self.sol)
            self.collision_manager.apply_collision(self.kart, self.sphere)


            #pos3 = np.array(self.position[:3], dtype=np.float32)
            #dir3 = np.array(self.cube.dir[:3], dtype=np.float32)  # On ne garde que les 3 premières composantes pour la direction
            pos3 = np.array(self.kart.position[:3], dtype=np.float32)
            dir3 = np.array(self.kart.dir[:3], dtype=np.float32)
=======
            self.car.move(dt)
            self.car.jetpack(dt)

            self.collision_manager.apply_collision(self.car.object3d, self.sol)
            self.collision_manager.apply_collision(self.car.object3d, self.sphere)

            pos3 = np.array(self.car.object3d.position[:3], dtype=np.float32)
            dir3 = np.array(self.car.object3d.dir[:3], dtype=np.float32)  # On ne garde que les 3 premières composantes pour la direction
>>>>>>> 468f115425943aa2031553a907d0920ec9d37230
            camera_pos = pos3 - 7.0 * dir3 + np.array([0, 2.0, 0.0], dtype=np.float32)
            camera_target = pos3

            view = pyrr.matrix44.create_look_at(eye=camera_pos, target=camera_target, up=self.up, dtype=np.float32)
            # Envoie la matrice de vue au shader
            prog = GL.glGetIntegerv(GL.GL_CURRENT_PROGRAM)
            loc = GL.glGetUniformLocation(prog, "view")
            GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, view)

            # Affichage des objets
            self.sol.render()
            self.sphere.render()
<<<<<<< HEAD
            self.kart.render()


            # self.cube.render(self.position, self.angle)
=======
            self.car.object3d.render()
>>>>>>> 468f115425943aa2031553a907d0920ec9d37230

            # changement de buffer d'affichage pour éviter un effet de scintillement
            glfw.swap_buffers(self.window)
            # gestion des évènements
            glfw.poll_events()


    def key_callback(self, win, key, scancode, action, mods):
        # sortie du programme si appui sur la touche 'echap'
        if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
            glfw.set_window_should_close(win, glfw.TRUE)

        if key == glfw.KEY_R and action == glfw.PRESS:
            # reset position and angle
<<<<<<< HEAD
            # self.position = pyrr.Vector4([10.0, 3.0, 10.0, 1.0])
            # self.angle = pyrr.Vector3([0.0, 0.0, 0.0])
            # self.cube.velocity = pyrr.Vector4([0.0, 0.0, 0.0, 1.0])
            self.kart.velocity = np.array([0.0, 0.0, 0.0, 1.0])
            self.kart.position = np.array([10.0, 3.0, 10.0, 1.0])
            self.kart.angle = np.zeros(3)

=======
            self.cube.position = pyrr.Vector4([10.0, 3.0, 10.0, 1.0])
            self.cube.angle = pyrr.Vector3([0.0, 0.0, 0.0])
            self.cube.velocity = pyrr.Vector4([0.0, 0.0, 0.0, 1.0])
>>>>>>> 468f115425943aa2031553a907d0920ec9d37230

        if key == glfw.KEY_SPACE and action == glfw.PRESS:
            #  Jump
            # if self.cube.position[1] - self.cube.size[1]/2 == self.sol.position[1]:
            #     self.cube.velocity[1] =+ 5.0
            if self.kart.position[1] - self.kart.size[1]/2 == self.sol.position[1]:
                self.kart.velocity[1] =+ 5.0


def main():
    g = Game()
    g.run()
    glfw.terminate()

if __name__ == '__main__':
    main()