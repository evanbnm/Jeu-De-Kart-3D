import numpy as np
import OpenGL.GL as GL
import pyrr
import glfw

from KeyManager import KeyManager
class Object3D:
    def __init__(self, vao, position, angle, shader_program, texture, nb_sommets, size, window):
        self.vao = vao
        self.model_matrix = None
        self.angle = angle  
        self.position = position
        self.velocity = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float32)
        self.shader_program = shader_program
        self.texture = texture  
        self.nb_sommets = nb_sommets
        self.dir = np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float32) 
        self.size = size
        self.key_manager = KeyManager(window)  # Initialize KeyManager for input handling
        self.gravity = np.array([0.0, -9.81, 0.0, 0.0], dtype=np.float32)  # Gravity vector
        self.friction = 0.995  # Friction coefficient
        self.rotation_speed = 2  # Speed of rotation

    def move(self, speed, dt):
        if self.key_manager.is_key_pressed(glfw.KEY_W):
            self.velocity += self.dir * speed * dt
        if self.key_manager.is_key_pressed(glfw.KEY_S):
            self.velocity -= self.dir * speed * dt
        if self.key_manager.is_key_pressed(glfw.KEY_A):
            self.angle[1] -= self.rotation_speed * dt
        if self.key_manager.is_key_pressed(glfw.KEY_D):
            self.angle[1] += self.rotation_speed * dt

        horizontal_velocity = np.array([self.velocity[0], 0.0, self.velocity[2], 0.0], dtype=np.float32)
        vertical_velocity = np.array([0.0, self.velocity[1], 0.0, 1.0], dtype=np.float32)

        horizontal_speed = np.dot(horizontal_velocity[:3], self.dir[:3])  # Peut être négatif si on recule
        horizontal_velocity = self.dir * horizontal_speed
        horizontal_velocity *= self.friction  # Appliquer la friction

        vertical_velocity += self.gravity * dt
        
        self.velocity = horizontal_velocity + vertical_velocity
        self.position += self.velocity * dt


        # if np.linalg.norm(self.velocity) < 1:
        #     self.velocity = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float32)








        

    def render(self, position=None, angle=None):
        if position is not None:
            self.position = position
        if angle is not None:
            self.angle = angle

        
        GL.glUseProgram(self.shader_program)

        rot4x = pyrr.matrix44.create_from_x_rotation(self.angle[0])
        rot4y = pyrr.matrix44.create_from_y_rotation(self.angle[1])
        rot4z = pyrr.matrix44.create_from_z_rotation(self.angle[2])
        rot4 = pyrr.matrix44.multiply(rot4x,rot4y)
        rot4 = pyrr.matrix44.multiply(rot4, rot4z)

        self.dir = pyrr.matrix44.apply_to_vector(rot4, np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float32))

        trans = pyrr.matrix44.create_from_translation(self.position)

        self.model_matrix = rot4 @ trans

        GL.glBindTexture(GL.GL_TEXTURE_2D, self.texture) 

        prog = GL.glGetIntegerv(GL.GL_CURRENT_PROGRAM)
        loc = GL.glGetUniformLocation(prog, "model")
        if loc == -1:
            print("Uniform 'model' not found in shader program.")
            return
        GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, self.model_matrix)

        GL.glBindVertexArray(self.vao)
        GL.glDrawElements(GL.GL_TRIANGLES, self.nb_sommets, GL.GL_UNSIGNED_INT, None)
        

