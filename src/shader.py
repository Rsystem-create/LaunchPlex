import mido

class Shader:

    def __init__(self, inport, outport):
        self.inport = inport
        self.outport = outport
        self.matrix = [[0 for _ in range(9)] for _ in range(9)]
    
    def set_color(self, x, y, color: int):
        try:
            self.matrix[y][x] = color
        except IndexError:
            print(f"Invalid coordinates: x={x}, y={y}")
    
    def get_color(self, x, y):
        try:
            return self.matrix[y][x]
        except IndexError:
            print(f"Invalid coordinates: x={x}, y={y}")
            return None
    
    def clear(self):
        self.matrix = [[0 for _ in range(9)] for _ in range(9)]
    
    def update(self):
        for row in range(9):
            for col in range(9):
                note = 11 + (row * 10) + col
                velocity = self.matrix[row][col]
                self.outport.send(mido.Message('note_on', note=note, velocity=velocity))
                if velocity:
                    print(f"Note on: {note}, Velocity: {velocity}")


    def draw(self, matrix, color:int):
        for row in range(9):
            for col in range(9):
                if matrix[row][col] == 1:
                    self.set_color(col, row, color)
    
    