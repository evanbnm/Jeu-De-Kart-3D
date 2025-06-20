import tool

class TextureManager:
    def __init__(self):
        self.default = tool.load_texture('Textures/white.png')
        self.cube = tool.load_texture('Textures/cube.png')
        self.sol = tool.load_texture('Textures/sol.jpg')
        self.diamond = tool.load_texture('Textures/diamond.png')
        self.mystery = tool.load_texture('Textures/mystery3.png')
        self.route = tool.load_texture('Textures/route.png')
        self.wall = tool.load_texture('Textures/wall.jpg')
        self.line = tool.load_texture('Textures/line.png')

        skybox_faces1 = [
        "textures/skybox1/px.png",
        "textures/skybox1/nx.png",
        "textures/skybox1/py.png",
        "textures/skybox1/ny.png",
        "textures/skybox1/pz.png",
        "textures/skybox1/nz.png"
        ]

        skybox_faces2 = [
        "textures/skybox2/px.png",
        "textures/skybox2/nx.png",
        "textures/skybox2/py.png",
        "textures/skybox2/ny.png",
        "textures/skybox2/pz.png",
        "textures/skybox2/nz.png"
        ]

        skybox_faces3 = [
        "textures/skybox3/px.png",
        "textures/skybox3/nx.png",
        "textures/skybox3/py.png",
        "textures/skybox3/ny.png",
        "textures/skybox3/pz.png",
        "textures/skybox3/nz.png"
        ]

        skybox_faces4 = [
        "textures/skybox4/px.png",
        "textures/skybox4/nx.png",
        "textures/skybox4/py.png",
        "textures/skybox4/ny.png",
        "textures/skybox4/pz.png",
        "textures/skybox4/nz.png"
        ]

        self.skybox1 = tool.load_cubemap(skybox_faces1)
        self.skybox2 = tool.load_cubemap(skybox_faces2)
        self.skybox3 = tool.load_cubemap(skybox_faces3)
        self.skybox4 = tool.load_cubemap(skybox_faces4)