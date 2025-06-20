import numpy as np
import OpenGL.GL as GL
import pyrr
import glfw
class Object3D:
    def __init__(self, vao, position, angle, shader_program, texture, nb_sommets, size, window, transparent, skybox=False):
        self.vao = vao
        self.model_matrix = None
        self.angle = angle  
        self.position = position
        self.y = position[1] + size[1] / 2.0 + 0.2 # Pour pas que le mystery cube passe sous le sol 
        self.velocity = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float32)
        self.shader_program = shader_program
        self.texture = texture  
        self.nb_sommets = nb_sommets
        self.dir = np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float32) 
        self.size = size
        self.window = window 
        self.transparent = transparent
        self.skybox = skybox
        self.color = None
        self.on_ground = False  # Indique si l'objet est au sol
        self.timer = None
        self.checkpoint = False

    def render(self, position=None, angle=None):
        if position is not None:
            self.position = position
        if angle is not None:
            self.angle = angle

        if self.color is None:
            self.color = np.array([1.0, 1.0, 1.0, 1.0], dtype=np.float32)

        if self.transparent:
            GL.glEnable(GL.GL_BLEND)
            GL.glDepthFunc(GL.GL_LEQUAL)
            GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
            GL.glDepthMask(GL.GL_FALSE)
            GL.glDisable(GL.GL_CULL_FACE)
        else:
            GL.glDisable(GL.GL_BLEND)
            GL.glDepthMask(GL.GL_TRUE)

        GL.glUseProgram(self.shader_program)

        if self.skybox:
            self.model_matrix = pyrr.matrix44.create_identity(dtype=np.float32)

        else:
            rot4x = pyrr.matrix44.create_from_x_rotation(self.angle[0])
            rot4y = pyrr.matrix44.create_from_y_rotation(self.angle[1])
            rot4z = pyrr.matrix44.create_from_z_rotation(self.angle[2])
            rot4 = pyrr.matrix44.multiply(rot4x,rot4y)
            rot4 = pyrr.matrix44.multiply(rot4, rot4z)

            self.dir = pyrr.matrix44.apply_to_vector(rot4, np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float32))

            trans = pyrr.matrix44.create_from_translation(self.position)

            self.model_matrix = rot4 @ trans

        if not self.skybox:
            GL.glBindTexture(GL.GL_TEXTURE_2D, self.texture)
            GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_WRAP_S, GL.GL_REPEAT)
            GL.glTexParameteri(GL.GL_TEXTURE_2D, GL.GL_TEXTURE_WRAP_T, GL.GL_REPEAT)

        if self.skybox:
            GL.glBindTexture(GL.GL_TEXTURE_CUBE_MAP, self.texture)

        prog = GL.glGetIntegerv(GL.GL_CURRENT_PROGRAM)

        loc = GL.glGetUniformLocation(prog, "u_color")
        GL.glUniform4fv(loc, 1, self.color)

        loc = GL.glGetUniformLocation(prog, "model")
        if loc == -1:
            pass
            #print("Uniform 'model' not found in shader program.")
        GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, self.model_matrix)

        GL.glBindVertexArray(self.vao)
        if self.skybox:
            GL.glDepthFunc(GL.GL_LEQUAL)  # La skybox doit passer le test de profondeur à l'infini
            GL.glDrawArrays(GL.GL_TRIANGLES, 0, 36)
            GL.glDepthFunc(GL.GL_LESS)    # Restaure le comportement normal
        else:
            GL.glDrawElements(GL.GL_TRIANGLES, self.nb_sommets, GL.GL_UNSIGNED_INT, None)

            # Réinitialiser l'état OpenGL
        if self.transparent:
            GL.glDisable(GL.GL_BLEND)
            GL.glDepthFunc(GL.GL_LESS)
            GL.glDepthMask(GL.GL_TRUE)

    def float(self):
        t = glfw.get_time()
        r = 0.1 + 0.9 * (0.5 + 0.5 * np.sin(t * 2.0))
        g = 0.1 + 0.9 * (0.5 + 0.5 * np.sin(t * 1.5 + 2))
        b = 0.1 + 0.9 * (0.5 + 0.5 * np.sin(t * 1.3 + 4))
        a = 0.5  # transparence constante

        self.color = np.array([r, g, b, a], dtype=np.float32)
        y_offset = 0.2 * np.sin(2.0 * t)

        angle = t % (2 * np.pi)
        self.angle[1] = angle

        self.position[1] = self.y + y_offset
    
    def change_color(self, color):
        self.color = color


    def change_skybox_texture(self, texture):
        if self.skybox:
            self.texture = texture
            GL.glBindTexture(GL.GL_TEXTURE_CUBE_MAP, self.texture)


