import numpy as np
import glfw

class Car:
    def __init__(self, object3d):
        self.object3d = object3d
        self.friction = 0.995
        self.gravity = np.array([0.0, -9.81, 0.0, 0.0], dtype=np.float32)
        self.rotation_speed = 2
        self.speed = 20
        self.jetpack_active = False

    def move(self, dt):
        # Gestion des inputs
        window = self.object3d.window
        dir = self.object3d.dir
        velocity = self.object3d.velocity

        if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
            velocity += dir * self.speed * dt
        if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
            velocity -= dir * self.speed * dt
        if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
            self.object3d.angle[1] -= self.rotation_speed * dt
        if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
            self.object3d.angle[1] += self.rotation_speed * dt

        # Calcul de la vitesse horizontale projetée sur la nouvelle direction
        horizontal_velocity = np.array([velocity[0], 0.0, velocity[2], 0.0], dtype=np.float32)
        horizontal_speed = np.dot(horizontal_velocity[:3], dir[:3])
        horizontal_velocity = dir * horizontal_speed
        horizontal_velocity *= self.friction

        # Appliquer la gravité uniquement à la composante verticale
        vertical_velocity = np.array([0.0, velocity[1], 0.0, 0.0], dtype=np.float32)
        vertical_velocity += self.gravity * dt

        # Recomposer la vélocité totale
        self.object3d.velocity = horizontal_velocity + vertical_velocity

        # Mettre à jour la position
        self.object3d.position += self.object3d.velocity * dt

    def jetpack(self, dt):
        # Implémentation du jetpack
        if self.jetpack_active:
            # On vérifie si le cube ne touche pas le sol avant d'appliquer la poussée
            if self.object3d.position[1] - self.object3d.size[1] / 2 > 0.1:
                if glfw.get_key(self.object3d.window, glfw.KEY_SPACE) == glfw.PRESS:
                    self.object3d.velocity[1] += 20 * dt