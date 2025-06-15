import numpy as np
import glfw
from collections import deque

class Car:
    def __init__(self, hitbox):
        # Références
        self.hitbox = hitbox

        # Physique de base
        self.friction = 0.7
        self.gravity  = np.array([0.0, -9.81, 0.0, 0.0], dtype=np.float32)
        self.rotation_speed = 2
        self.speed = 50
        self.speed_norm = 1

        # Buffers & timers
        self.ground_buffer = deque()      # [(pos, age)]
        self.ground_memory_duration = 2.5  # stocke 2.5 s d’historique
        self.fall_timer   = 0.0           # temps passé en l’air
        self.fall_limit   = 2.0           # déclenche le respawn après 2 s
        self.is_respawning = False
        self.respawn_t   = 0.0
        self.respawn_dur = 1.5            # temps d'animation de respawn

    # ------------------------------------------------------------------
    def move(self, dt):
        # Si en animation de retour → on ignore les contrôles
        if self.is_respawning:
            self.update_respawn(dt)
            return

        win = self.hitbox.window
        d   = self.hitbox.dir
        v   = self.hitbox.velocity

        # ---- Entrées clavier ----
        if glfw.get_key(win, glfw.KEY_W) == glfw.PRESS: 
            v += d * self.speed * dt
        if glfw.get_key(win, glfw.KEY_RIGHT_SHIFT) == glfw.PRESS or glfw.get_key(win, glfw.KEY_S) == glfw.PRESS: 
            v -= d * self.speed * dt
        if glfw.get_key(win, glfw.KEY_A) == glfw.PRESS:
            self.hitbox.angle[1] -= self.rotation_speed * dt * np.exp(-self.speed_norm**2 / 4000)
        if glfw.get_key(win, glfw.KEY_D) == glfw.PRESS:
            self.hitbox.angle[1] += self.rotation_speed * dt * np.exp(-self.speed_norm**2 / 4000)

        # ---- Physique basique ----
        horiz = np.array([v[0], 0, v[2], 0], dtype=np.float32)
        horiz = d * np.dot(horiz[:3], d[:3]) * self.friction ** dt 
        vert  = np.array([0, v[1], 0, 0], dtype=np.float32) + self.gravity * dt
        self.hitbox.velocity = horiz + vert
        self.hitbox.position += self.hitbox.velocity * dt
        self.speed_norm = np.linalg.norm(self.hitbox.velocity[:3])

        # ---- Buffer de positions au sol ----
        if self.hitbox.on_ground:
            self.fall_timer = 0.0
            # Ajoute la position avec un âge = 0
            self.ground_buffer.append((self.hitbox.position.copy(), 0.0))
        else:
            self.fall_timer += dt

        # Met à jour l’âge de chaque entrée
        for i in range(len(self.ground_buffer)):
            pos, age = self.ground_buffer[i]
            self.ground_buffer[i] = (pos, age + dt)

        # Supprime les entrées > mémoire
        while self.ground_buffer and self.ground_buffer[0][1] > self.ground_memory_duration:
            self.ground_buffer.popleft()

        # ---- Déclenchement du respawn ----
        if self.fall_timer > self.fall_limit:
            self.start_respawn()

    # ------------------------------------------------------------------
    def start_respawn(self):
        self.is_respawning = True
        self.respawn_t = 0.0
        self.start_pos = self.hitbox.position.copy()

        # Si le buffer contient encore des positions, on prend la plus ancienne
        if self.ground_buffer:
            self.end_pos = self.ground_buffer[0][0].copy()
        else:
            # Dernier recours : on se remet à une hauteur fixe au centre
            self.end_pos = np.array([0.0, 5.0, 0.0, 0.0], dtype=np.float32)

        self.end_pos[1] += 0.5          # arrive 50 cm au-dessus du sol
        self.hitbox.velocity[:] = 0.0

    # ------------------------------------------------------------------
    def update_respawn(self, dt):
        self.respawn_t += dt
        alpha = min(self.respawn_t / self.respawn_dur, 1.0)
        self.hitbox.position = (1 - alpha) * self.start_pos + alpha * self.end_pos
        self.hitbox.angle[1] += 2 / self.respawn_dur * np.pi * dt  # petit effet visuel

        if alpha >= 1.0:
            self.is_respawning = False
            self.fall_timer    = 0.0
            self.hitbox.velocity[:] = 0.0
            self.ground_buffer.clear()  # réinitialise l’historique

    # ------------------------------------------------------------------
    # jump / jetpack inchangés (ajoute-les si tu en as besoin)


    def jump(self):
        if self.hitbox.on_ground:
            self.hitbox.position[1] += 0.01
            self.hitbox.velocity[1] += 7

    def jetpack(self, dt):
        if self.jetpack_active:
            if self.hitbox.position[1] - self.hitbox.size[1] / 2 > 0.1:
                if glfw.get_key(self.hitbox.window, glfw.KEY_SPACE) == glfw.PRESS:
                    self.hitbox.velocity[1] += 20 * dt
