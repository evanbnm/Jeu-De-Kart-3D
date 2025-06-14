import numpy as np
import glfw

class Car:
    def __init__(self, hitbox):
        self.hitbox = hitbox
        self.friction = 0.995
        self.gravity = np.array([0.0, -9.81, 0.0, 0.0], dtype=np.float32)
        self.rotation_speed = 2
        self.speed = 50
        self.jetpack_active = True
        self.speed_norm = 1

    def move(self, dt):
        # Gestion des inputs
        window = self.hitbox.window
        dir = self.hitbox.dir
        velocity = self.hitbox.velocity

        if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
            velocity += dir * self.speed * dt
        if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
            velocity -= dir * self.speed * dt
        if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
            self.hitbox.angle[1] -= self.rotation_speed * dt * np.exp(-self.speed_norm**2/4000)
        if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
            self.hitbox.angle[1] += self.rotation_speed * dt * np.exp(-self.speed_norm**2/4000)

        # Calcul de la vitesse horizontale projetée sur la nouvelle direction
        horizontal_velocity = np.array([velocity[0], 0.0, velocity[2], 0.0], dtype=np.float32)
        horizontal_speed = np.dot(horizontal_velocity[:3], dir[:3])
        horizontal_velocity = dir * horizontal_speed
        horizontal_velocity *= self.friction

        # Appliquer la gravité uniquement à la composante verticale
        vertical_velocity = np.array([0.0, velocity[1], 0.0, 0.0], dtype=np.float32)
        vertical_velocity += self.gravity * dt

        # Recomposer la vélocité totale
        self.hitbox.velocity = horizontal_velocity + vertical_velocity

        # self.jump(dt)

        # Mettre à jour la position
        self.hitbox.position += self.hitbox.velocity * dt

        # print(f"Position: {self.hitbox.position}, Angle: {self.hitbox.angle}")
        self.speed_norm = np.linalg.norm(self.hitbox.velocity[:3])

    def jump(self):
        if self.hitbox.on_ground:
            self.hitbox.position[1] += 0.01  # Pour éviter de coller au sol après le saut
            self.hitbox.velocity[1] += 7
            

    def jetpack(self, dt):
        # Implémentation du jetpack
        if self.jetpack_active:
            # On vérifie si le cube ne touche pas le sol avant d'appliquer la poussée
            if self.hitbox.position[1] - self.hitbox.size[1] / 2 > 0.1:
                if glfw.get_key(self.hitbox.window, glfw.KEY_SPACE) == glfw.PRESS:
                    self.hitbox.velocity[1] += 20 * dt