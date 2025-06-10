import numpy as np
import glfw

class Car:
    def __init__(self, object3D):
        self.object3D = object3D
        self.gravity = np.array([0.0, -9.81, 0.0, 0.0], dtype=np.float32)  # Gravity vector
        self.friction = 0.995  # Friction coefficient
        self.rotation_speed = 2  # Speed of rotation
        self.speed = 5.0
        self.velocity = object3D.velocity
        self.angle = object3D.angle
        self.dir = object3D.dir
        self.position = object3D.position
        self.window = object3D.window

    def move(self, dt):
        if glfw.get_key(self.window, glfw.KEY_W) == glfw.PRESS:
            self.velocity += self.dir * self.speed * dt
        if glfw.get_key(self.window, glfw.KEY_S) == glfw.PRESS:
            self.velocity -= self.dir * self.speed * dt
        if glfw.get_key(self.window, glfw.KEY_A) == glfw.PRESS:
            self.angle[1] -= self.rotation_speed * dt
        if glfw.get_key(self.window, glfw.KEY_D) == glfw.PRESS:
            self.angle[1] += self.rotation_speed * dt

        horizontal_velocity = np.array([self.velocity[0], 0.0, self.velocity[2], 0.0], dtype=np.float32)
        vertical_velocity = np.array([0.0, self.velocity[1], 0.0, 1.0], dtype=np.float32)

        horizontal_speed = np.dot(horizontal_velocity[:3], self.dir[:3])  # Peut être négatif si on recule
        horizontal_velocity = self.dir * horizontal_speed
        horizontal_velocity *= self.friction  # Appliquer la friction

        vertical_velocity += self.gravity * dt
        
        self.velocity = horizontal_velocity + vertical_velocity
        self.position += self.velocity * dt
