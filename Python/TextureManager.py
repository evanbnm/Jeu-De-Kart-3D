import Python.tool as tool

class TextureManager:
    def __init__(self):
        self.default = tool.load_texture('Textures/white.png')
        self.cube = tool.load_texture('Textures/cube.png')
        self.sol = tool.load_texture('Textures/sol.jpg')
        self.diamond = tool.load_texture('Textures/diamond.png')
        self.mystery = tool.load_texture('Textures/mystery.png')
        self.route = tool.load_texture('Textures/route.png')
        self.line = tool.load_texture('Textures/line.png')

        skybox_faces1 = [
        "Textures/skybox1/px.png",
        "Textures/skybox1/nx.png",
        "Textures/skybox1/py.png",
        "Textures/skybox1/ny.png",
        "Textures/skybox1/pz.png",
        "Textures/skybox1/nz.png"
        ]

        skybox_faces2 = [
        "Textures/skybox2/px.png",
        "Textures/skybox2/nx.png",
        "Textures/skybox2/py.png",
        "Textures/skybox2/ny.png",
        "Textures/skybox2/pz.png",
        "Textures/skybox2/nz.png"
        ]

        skybox_faces3 = [
        "Textures/skybox3/px.png",
        "Textures/skybox3/nx.png",
        "Textures/skybox3/py.png",
        "Textures/skybox3/ny.png",
        "Textures/skybox3/pz.png",
        "Textures/skybox3/nz.png"
        ]

        skybox_faces4 = [
        "Textures/skybox4/px.png",
        "Textures/skybox4/nx.png",
        "Textures/skybox4/py.png",
        "Textures/skybox4/ny.png",
        "Textures/skybox4/pz.png",
        "Textures/skybox4/nz.png"
        ]

        self.skybox1 = tool.load_cubemap(skybox_faces1)
        self.skybox2 = tool.load_cubemap(skybox_faces2)
        self.skybox3 = tool.load_cubemap(skybox_faces3)
        self.skybox4 = tool.load_cubemap(skybox_faces4)

        self.zero = tool.load_texture('Textures/zero.png')
        self.one = tool.load_texture('Textures/one.png')
        self.two = tool.load_texture('Textures/two.png')
        self.three = tool.load_texture('Textures/three.png')
        self.four = tool.load_texture('Textures/four.png')
        self.five = tool.load_texture('Textures/five.png')
        self.six = tool.load_texture('Textures/six.png')
        self.seven = tool.load_texture('Textures/seven.png')
        self.eight = tool.load_texture('Textures/eight.png')
        self.nine = tool.load_texture('Textures/nine.png')

        self.digits = {
            0: self.zero,
            1: self.one,
            2: self.two,
            3: self.three,
            4: self.four,
            5: self.five,
            6: self.six,
            7: self.seven,
            8: self.eight,
            9: self.nine
        }