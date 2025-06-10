import numpy as np
import OpenGL.GL as GL
import pyrr
import glfw
class Object3D:
    def __init__(self, vao, position, angle, shader_program, texture, nb_sommets, size, window, transparent):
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
        self.window = window 
        self.transparent = transparent

    def render(self, color=None, position=None, angle=None):
        if position is not None:
            self.position = position
        if angle is not None:
            self.angle = angle

        if color is None:
            color = np.array([1.0, 1.0, 1.0, 1.0], dtype=np.float32)

        if self.transparent:
            GL.glEnable(GL.GL_BLEND)
            GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
            GL.glDepthMask(GL.GL_FALSE)
        else:
            GL.glDisable(GL.GL_BLEND)
            GL.glDepthMask(GL.GL_TRUE)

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

        loc = GL.glGetUniformLocation(prog, "u_color")
        GL.glUniform4fv(loc, 1, color)

        loc = GL.glGetUniformLocation(prog, "model")
        if loc == -1:
            print("Uniform 'model' not found in shader program.")
            return
        GL.glUniformMatrix4fv(loc, 1, GL.GL_FALSE, self.model_matrix)

        GL.glBindVertexArray(self.vao)
        GL.glDrawElements(GL.GL_TRIANGLES, self.nb_sommets, GL.GL_UNSIGNED_INT, None)

            # Réinitialiser l'état OpenGL
        if self.transparent:
            GL.glDisable(GL.GL_BLEND)
            GL.glDepthMask(GL.GL_TRUE)
        

