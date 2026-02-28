import mido

NOTE_INITIAL = 81
TOP_CONTROL_INITIAL = 91
SIDE_CONTROL_INITIAL = 89
WINDOW = 0

class Shader:
    def __init__(self, outport):
        self.outport = outport
        self.note_colors = [[0 for _ in range(8)] for _ in range(8)]
        self.top_control_colors = [0 for _ in range(8)]
        self.side_control_colors = [0 for _ in range(8)]
        self.window_colors = 0
    
    def set_note_color(self, row, col, color:int=0):
        self.note_colors[row][col] = color
    
    def set_control_color(self, index, if_top:bool = True, color:int=0):
        if if_top:
            self.top_control_colors[index] = color
        else:
            self.side_control_colors[index] = color
        
    def set_window_color(self, color:int=0):
        self.window_colors = color

    def render(self):
        for row in range(8):
            for col in range(8):
                note = NOTE_INITIAL + col - row * 8
                self.outport.send(mido.Message('note_on', note=note, velocity=self.note_colors[row][col]))
        for i in range(8):
            self.outport.send(mido.Message('control_change', control=i, value=self.top_control_colors[i]))