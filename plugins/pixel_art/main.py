import launchplex as lpx

class PixelArt(lpx.Plugin):
    pass

class Picture:
    def __init__(self, width, height, backgroud="black"):
        self.pixels = [[0 for _ in range(height)] for _ in range(width)]
        self.width = width
        self.height = height
        self.background = backgroud