import Python.tool as tool
from Python.KartFactory import create_kart
from Python.Object3D import Object3D
from Basics.sol import generate_sol
from Basics.mystery import sommets_mystery, index_mystery
from Basics.skybox import skybox_vertices
from Basics.wall import generate_wall
from Basics.rectangle import generate_rectangle
import OpenGL.GL as GL
from Python.CollisionManager import CollisionManager
from Python.TextureManager import TextureManager
import glfw
import pyrr
import numpy as np

class ObjectManager:
    def __init__(self,window, shaders):
        self.objects = []
        self.window = window
        self.shaders = shaders

        self.texture = TextureManager()
        self.collision_manager = CollisionManager()

        # Chargement des VAOs
        self.vao_route1 = tool.load_to_gpu(*generate_sol(400.0, 20.0))
        self.vao_route2 = tool.load_to_gpu(*generate_sol(200.0, 20.0))
        self.vao_route3 = tool.load_to_gpu(*generate_sol(100.0, 20.0))
        self.vao_mystery = tool.load_to_gpu(sommets_mystery, index_mystery)
        self.vao_skybox = tool.load_skybox_to_gpu(skybox_vertices)
        self.vao_wall = tool.load_to_gpu(*generate_wall(20.0, 2.0, 1.0))
        self.vao_finish_line = tool.load_to_gpu(*generate_wall(20.0, 5.0, 2.0))
        self.vao_digit = tool.load_to_gpu(*generate_rectangle(0.2, 0.2))

        # Création des objets

        self.kart = create_kart(self.shaders[0], self.window)

        self.speed_unit = Object3D(self.vao_digit, np.array([0.0, 1.5, -190.0, 1.0], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.zero, 6, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, False)
        self.speed_decade = Object3D(self.vao_digit, np.array([0.0, 1.5, -190.0, 1.0], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.zero, 6, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, False)
        self.speed_cent = Object3D(self.vao_digit, np.array([1.0, 1.5, -190.0, 1.0], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.zero, 6, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, False)
        self.digits = [self.speed_cent, self.speed_decade, self.speed_unit]

        self.skybox = Object3D(self.vao_skybox, np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[2], self.texture.skybox1, 12*3, np.array([1000.0, 1000.0, 1000.0], dtype=np.float32), self.window, False, True)

        self.route1 = Object3D(self.vao_route1, np.array([0, 1, 0, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 400], dtype=np.float32),self.window, False)
        self.route2 = Object3D(self.vao_route2, np.array([0, 3, 300, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 200], dtype=np.float32),self.window, False)
        self.route3 = Object3D(self.vao_route2, np.array([-90, 3, 410, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([200, 0, 20], dtype=np.float32),self.window, False)
        self.route4 = Object3D(self.vao_route3, np.array([-200, 3, 370, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route5 = Object3D(self.vao_route2, np.array([-290, 3, 310, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([200, 0, 20], dtype=np.float32),self.window, False)
        self.route6 = Object3D(self.vao_route3, np.array([-440, 5, 310, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route7 = Object3D(self.vao_route1, np.array([-500, 5, 120, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 400], dtype=np.float32),self.window, False)
        self.route8 = Object3D(self.vao_route3, np.array([-460, 5, -90, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route9 = Object3D(self.vao_route2, np.array([-310, 3, -90, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([200, 0, 20], dtype=np.float32),self.window, False)
        self.route10 = Object3D(self.vao_route3, np.array([-200, 3, -130, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route11 = Object3D(self.vao_route2, np.array([-200, 1, -280, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 200], dtype=np.float32),self.window, False)
        self.route12 = Object3D(self.vao_route3, np.array([-240, 1, -390, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route12 = Object3D(self.vao_route3, np.array([-240, 1, -390, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route13 = Object3D(self.vao_route3, np.array([-340, 3, -390, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route14 = Object3D(self.vao_route3, np.array([-400, 3, -430, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route15 = Object3D(self.vao_route3, np.array([-400, 5, -530, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route16 = Object3D(self.vao_route2, np.array([-310, 5, -590, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([200, 0, 20], dtype=np.float32),self.window, False)
        self.route17 = Object3D(self.vao_route2, np.array([-220, 5, -480, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 200], dtype=np.float32),self.window, False)
        self.route18 = Object3D(self.vao_route3, np.array([-220, 5, -380, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route19 = Object3D(self.vao_route3, np.array([-180, 5, -320, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route20 = Object3D(self.vao_route3, np.array([-80, 3, -315, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route21 = Object3D(self.vao_route3, np.array([20, 1, -310, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)
        self.route22 = Object3D(self.vao_route3, np.array([80, 1, -270, 1], dtype=np.float32), np.array([0, 0, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([20, 0, 100], dtype=np.float32),self.window, False)
        self.route23 = Object3D(self.vao_route3, np.array([40, 1, -210, 1], dtype=np.float32), np.array([0, np.pi/2, 0], dtype=np.float32), self.shaders[0], self.texture.route, 2*3, np.array([100, 0, 20], dtype=np.float32),self.window, False)

        self.routes = [self.route1, self.route2, self.route3, self.route4, self.route5, self.route6, self.route7, self.route8, self.route9, self.route10, self.route11, self.route12, self.route13, self.route14, self.route15, self.route16, self.route17, self.route18, self.route19, self.route20, self.route21, self.route22, self.route23]

        self.cube_item1 = Object3D(self.vao_mystery, np.array([0.0, 1.0, 100.0, 1], dtype=np.float32),np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.mystery, len(index_mystery)*3, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, True)
        self.cube_item2 = Object3D(self.vao_mystery, np.array([-300.0, 3.0, 310.0, 1], dtype=np.float32),np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.mystery, len(index_mystery)*3, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, True)
        self.cube_item3 = Object3D(self.vao_mystery, np.array([-195.0, 1.0, -290.0, 1], dtype=np.float32),np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.mystery, len(index_mystery)*3, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, True)
        self.cube_item4 = Object3D(self.vao_mystery, np.array([-330.0, 3.0, -385.0, 1], dtype=np.float32),np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[1], self.texture.mystery, len(index_mystery)*3, np.array([2.0, 2.0, 2.0], dtype=np.float32), self.window, True)
        self.cubes = [self.cube_item1, self.cube_item2, self.cube_item3, self.cube_item4]

        self.finish_line = Object3D(self.vao_finish_line, np.array([0, 3.49, 0, 1], dtype=np.float32), np.array([0.0, np.pi/2, 0.0], dtype=np.float32), self.shaders[1], self.texture.line, 12*3, np.array([20.0, 5.0, 2.0], dtype=np.float32), self.window, True)
        self.finish_line.change_color(np.array([1.0, 1.0, 1.0, 0.5], dtype=np.float32)) 
        self.last_warning_time = 0.0

        self.wall1 = Object3D(self.vao_wall, np.array([0, 1.99, 200, 1], dtype=np.float32), np.array([0.0, np.pi/2, 0.0], dtype=np.float32), self.shaders[0], self.texture.wall, 12*3, np.array([20.0, 2.0, 1.0], dtype=np.float32), self.window, False)
        self.wall2 = Object3D(self.vao_wall, np.array([-390, 3.99, 310, 1], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[0], self.texture.wall, 12*3, np.array([1.0, 2.0, 20.0], dtype=np.float32), self.window, False)
        self.wall3 = Object3D(self.vao_wall, np.array([-290, 1.99, -390, 1], dtype=np.float32), np.array([0.0, 0.0, 0.0], dtype=np.float32), self.shaders[0], self.texture.wall, 12*3, np.array([1.0, 2.0, 20.0], dtype=np.float32), self.window, False)
        self.wall4 = Object3D(self.vao_wall, np.array([-400, 3.99, -480, 1], dtype=np.float32), np.array([0.0, np.pi/2, 0.0], dtype=np.float32), self.shaders[0], self.texture.wall, 12*3, np.array([20.0, 2.0, 1.0], dtype=np.float32), self.window, False)

        self.walls = [self.wall1, self.wall2, self.wall3, self.wall4]

        self.objects.extend([self.kart, self.skybox])
        self.objects.extend(self.digits)
        self.objects.extend(self.routes)
        self.objects.extend(self.walls)
        self.objects.extend([self.finish_line])

    def send_car(self, car):
        """ Envoie l'objet car à l'ObjectManager pour qu'il puisse être utilisé dans les méthodes de rendu et de mise à jour """
        self.car = car

    def camera(self):
        """ Met à jour la position de la caméra en fonction de la position et de la direction du kart """
        pos3 = np.array(self.kart.position[:3], dtype=np.float32)
        dir3 = np.array(self.kart.dir[:3], dtype=np.float32)
        self.camera_pos = pos3 - 7.0 * dir3 + np.array([0, 2.0, 0.0], dtype=np.float32)
        camera_target = pos3
        camera_target_skybox = pos3 + np.array([0, 0.0, 0.0], dtype=np.float32)

        # Envoie la matrice de vue au shader
        for prog_id in self.shaders:
            if prog_id == self.shaders[2]:  # Skybox shader
                view = pyrr.matrix44.create_look_at(eye=self.camera_pos, target=camera_target_skybox, up=np.array([0, 1, 0], dtype=np.float32), dtype=np.float32)
            else:  # Autres shaders
                 view = pyrr.matrix44.create_look_at(eye=self.camera_pos, target=camera_target, up=np.array([0, 1, 0], dtype=np.float32), dtype=np.float32)

            GL.glUseProgram(prog_id)
            loc = GL.glGetUniformLocation(prog_id, "view")
            GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, view)

    def render(self):
        """ Rendu de tous les objets """
        self.camera()

        # Rendu de la skybox
        self.skybox_render()

        # Rendu des objets
        for obj in self.objects:
            if obj is not self.skybox:
                obj.render()

        for cube in self.cubes:
            if cube.timer is None:
                cube.float()
                cube.render()

    def update(self):
        """ Met à jour les objets du jeu """
        self.collision()
        self.check_finish_line()
        self.show_speed()
        self.speed_digits_follow_car()
        self.render()

    def skybox_render(self):
        """ Rendu de la skybox """
        # Désactive la profondeur pour le rendu de la skybox
        GL.glDepthMask(GL.GL_FALSE)
        self.skybox.render()
        # Réactive la profondeur après le rendu de la skybox
        GL.glDepthMask(GL.GL_TRUE)


    def change_skybox(self, skybox_number):
        """ Change la texture de la skybox en fonction du numéro passé en paramètre """
        if skybox_number == 1:
            self.skybox.change_skybox_texture(self.texture.skybox1)
        elif skybox_number == 2:
            self.skybox.change_skybox_texture(self.texture.skybox2)
        elif skybox_number == 3:
            self.skybox.change_skybox_texture(self.texture.skybox3)
        elif skybox_number == 4:
            self.skybox.change_skybox_texture(self.texture.skybox4)


    def collision(self):
        """ Gère les collisions entre le kart et les objets du jeu """
        self.check_on_ground()
        for route in self.routes:
            self.collision_manager.apply_collision(self.kart, route)

        # Définit les axes de collision pour les murs en fonction de leur orientation
        for wall in self.walls:
            if wall.angle[1] == 0.0:
                self.collision_manager.apply_collision(self.kart, wall, axe='x')
            if wall.angle[1] == np.pi/2:
                self.collision_manager.apply_collision(self.kart, wall, axe='z')

        self.check_mystery_cube_collision()


    def check_on_ground(self):
        """ Vérifie si le kart est sur le sol ou non """
        for route in self.routes:
            if self.collision_manager.detect_collision_and_axe(self.kart, route) == 'y':
                self.kart.on_ground = True
                return
            self.kart.on_ground = False


    def check_mystery_cube_collision(self):
        """ Vérifie les collisions entre le kart et les cubes mystères """
        for cube in self.cubes:
            if self.collision_manager.detect_collision(self.kart, cube):
                self.car.jump_activate = True
                cube.checkpoint = True
                cube.timer = glfw.get_time()

            if cube.timer is not None:
                elapsed_time = glfw.get_time() - cube.timer
                if elapsed_time > 3.0:
                    cube.timer = None


    def check_finish_line(self):
        """ Vérifie si le kart a franchi la ligne d'arrivée dans les bonnes conditions """
        if not self.finish_line.checkpoint:
            if self.collision_manager.detect_collision(self.kart, self.finish_line):
                self.finish_line.checkpoint = True
                self.finish_line.timer = glfw.get_time()
        
        else:
            if all(cube.checkpoint for cube in self.cubes):
                self.finish_line.change_color(np.array([0.0, 1.0, 0.0, 0.5], dtype=np.float32))
                if self.collision_manager.detect_collision(self.kart, self.finish_line):
                    final_time = glfw.get_time() - self.finish_line.timer
                    print(f"Congratulations! You finished in {final_time:.2f} seconds!")
                    self.car.keybinds_activate = False
                    self.car.reset()
                    self.reset()
            else:
                self.finish_line.change_color(np.array([1.0, 0.0, 0.0, 0.5], dtype=np.float32))
                if glfw.get_time() > self.finish_line.timer + 3.0 and (glfw.get_time() - self.last_warning_time > 3.0):
                    if self.collision_manager.detect_collision(self.kart, self.finish_line):
                        print("You need to collect all mystery cubes before finishing!")
                        self.last_warning_time = glfw.get_time()


    def reset(self):
        """ Réinitialise l'état des objets du jeu """
        self.finish_line.checkpoint = False
        self.finish_line.color = np.array([1.0, 1.0, 1.0, 0.5], dtype=np.float32)
        for cube in self.cubes:
            cube.checkpoint = False


    def speed_digits_follow_car(self):
        """ Met à jour la position des chiffres de la vitesse pour qu'ils suivent le kart """
        # Décalages relatifs pour chaque chiffre (cent, decade, unit)
        offsets = [
            np.array([0.2, 0.5, -1.5, 0.0], dtype=np.float32),  # cent à gauche
            np.array([0.0, 0.5, -1.5, 0.0], dtype=np.float32),   # decade au centre
            np.array([-0.2, 0.5, -1.5, 0.0], dtype=np.float32)    # unit à droite
        ]
        for digit, offset in zip(self.digits, offsets):
            rotation_matrix = pyrr.matrix44.create_from_y_rotation(self.kart.angle[1])
            rotated_offset = pyrr.matrix44.apply_to_vector(rotation_matrix, offset)
            digit.position = self.kart.position + rotated_offset
            digit.angle = np.array([0.0, self.kart.angle[1], 0.0], dtype=np.float32)
        

    def show_speed(self):
        """ Met à jour les textures des chiffres de la vitesse en fonction de la vitesse actuelle du kart """
        speed_str = f"{int(self.car.speed_norm):03d}"
        for i, digit in enumerate(self.digits):
            digit.texture = self.texture.digits[int(speed_str[i])]