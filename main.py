#!/usr/bin/env python3

import OpenGL.GL as GL
import glfw
import numpy as np
import pyrr
from ctypes import *
import random
import pygame


import tool
from Basics.sol import generate_sol
from Basics.cube import sommets_cube, index_cube
from Basics.sphere import sommets_sphere, index_sphere
from KartFactory import create_kart  

from Object3D import Object3D
from CollisionManager import CollisionManager
from Car import Car
from ObjectManager import ObjectManager

class Game(object):
    """ fenêtre GLFW avec openGL """
    def __init__(self):
        self.window = self.init_window()
        pygame.mixer.init()
        self.init_context()
        self.init_programs()
        self.init_data()
        self.i = 0
        self.j = 0

        self.up = pyrr.Vector3([0.0, 1.0, 0.0])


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
        GL.glEnable(GL.GL_BLEND)
        GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)


    def init_programs(self):
        self.program_mystery = tool.create_program_from_file('Shaders/mystery.vert', 'Shaders/mystery.frag')
        self.program = tool.create_program_from_file('Shaders/phong.vert', 'Shaders/phong.frag')
        self.program_skybox = tool.create_program_from_file('Shaders/skybox.vert', 'Shaders/skybox.frag')
        self.shaders = [self.program, self.program_mystery, self.program_skybox]
        GL.glUseProgram(self.program)

        proj4 = pyrr.matrix44.create_perspective_projection_matrix(50, self.screen_size[0] / self.screen_size[1] , 0.5, 1000)

        # Envoie la matrice de projection au shader
        for prog_id in self.shaders:
            GL.glUseProgram(prog_id)
            loc = GL.glGetUniformLocation(prog_id, "projection")
            GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, proj4)
        
    def init_data(self):
        self.objects_manager = ObjectManager(self.window, self.shaders)
        self.car = Car(self.objects_manager.kart)
        self.objects_manager.send_car(self.car)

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

            self.objects_manager.collision()
            self.objects_manager.render()

            self.car.move(dt)
            #print("Car position:", self.car.hitbox.position[:3])

            # changement de buffer d'affichage pour éviter un effet de scintillement
            glfw.swap_buffers(self.window)
            # gestion des évènements
            glfw.poll_events()


    def key_callback(self, win, key, scancode, action, mods):
        # sortie du programme si appui sur la touche 'echap'
        if key == glfw.KEY_ESCAPE and action == glfw.PRESS:
            glfw.set_window_should_close(win, glfw.TRUE)

        if key == glfw.KEY_R and action == glfw.PRESS:
            # Reset the car position and velocity
            self.car.hitbox.velocity = np.array([0.0, 0.0, 0.0, 1.0])
            self.car.hitbox.position = np.array([0.0, 3.0, -190.0, 1.0])
            self.car.hitbox.angle = np.zeros(3) 

        if key == glfw.KEY_T and action == glfw.PRESS:
            self.car.hitbox.velocity = np.array([0.0, 0.0, 0.0, 1.0])
            self.car.hitbox.position = np.array([-260.0, 2.0, -390.0, 1])
            self.car.hitbox.angle = np.zeros(3) 

        if key == glfw.KEY_SPACE and action == glfw.PRESS:
            self.car.jump()

        # change the skybox texture
        if key == glfw.KEY_1 and action == glfw.PRESS:
            self.objects_manager.change_skybox(1)

        if key == glfw.KEY_2 and action == glfw.PRESS:
            self.objects_manager.change_skybox(2)

        if key == glfw.KEY_3 and action == glfw.PRESS:
            self.objects_manager.change_skybox(3)

        if key == glfw.KEY_4 and action == glfw.PRESS:
            self.objects_manager.change_skybox(4)


def main():
    g = Game()
    g.run()

if __name__ == '__main__':
    main()