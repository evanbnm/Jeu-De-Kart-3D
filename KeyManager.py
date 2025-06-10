import glfw

class KeyManager:
    def __init__(self, window):
        self.window = window

    def is_key_pressed(self, key):
        return glfw.get_key(self.window, key) == glfw.PRESS
    
        
