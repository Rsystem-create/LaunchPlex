import mido

TOP_CONTROL_INITIAL = 91
SIDE_CONTROL_INITIAL = 19
NOTE_INITIAL = 11
WINDOW = 99

class Shader:

    def __init__(self, inport, outport):
        self.inport = inport
        self.outport = outport

        self.notes = [[0 for _ in range(8)] for _ in range(8)]
        self.top_control = [0 for _ in range(8)]
        self.side_control = [0 for _ in range(8)]
        self.window = 0
    
    # set color

    def set_note_color(self, x, y, color: int):
        try:
            self.notes[y][x] = color
        except IndexError:
            print(f"Invalid coordinates: x={x}, y={y}")

    def set_control_color(self, index:int, color:int, is_top:bool=True):
        try:
            if is_top:
                self.top_control[index] = color
            else:
                self.side_control[index] = color
        except IndexError:
            print(f"Invalid index: {index}")

    def set_window_color(self, color:int):
        self.window = color

    def set_color(self, mode="note", x=0, y=0, index=0, color=0, is_top=True):
        if mode == "note":
            self.set_note_color(x, y, color)
        elif mode == "control":
            self.set_control_color(index, color, is_top=is_top)
        elif mode == "window":
            self.set_window_color(color)
        else:
            print(f"Invalid mode: {mode}")

    # get color

    def get_note_color(self, x, y):
        return self.notes[y][x]
    
    def get_control_color(self, index:int, is_top:bool=True):
        if is_top:
            return self.top_control[index]
        else:
            return self.side_control[index]

    def get_window_color(self):
        return self.window
    
    def get_color(self, mode="note", x=0, y=0, index=0, is_top=True):
        if mode == "note":
            return self.get_note_color(x, y)
        elif mode == "control":
            return self.get_control_color(index, is_top=is_top)
        elif mode == "window":
            return self.get_window_color()
        else:
            print(f"Invalid mode: {mode}")
            return None
        
    # clear color

    def clear_note(self):
        self.notes = [[0 for _ in range(8)] for _ in range(8)]
    
    def clear_control(self):
        self.top_control = [0 for _ in range(8)]
        self.side_control = [0 for _ in range(8)]
    
    def clear_window(self):
        self.window = 0
    
    def clear(self):
        self.clear_note()
        self.clear_control()
        self.clear_window()
    
    # update

    def update_note(self):
        for row in range(8):
            for col in range(8):
                note = 11 + (row * 10) + col
                velocity = self.notes[row][col]
                self.outport.send(mido.Message('note_on', note=note, velocity=velocity))

    def update_control(self, target='all'):
        valid_targets = ['top', 'side', 'all']
        if target not in valid_targets:
            print(f"Invalid target: {target}. Valid options are: {valid_targets}")
            return
        else:
            if target == 'top':
                for index in range(8):
                    self.outport.send(mido.Message('control_change', control=index+TOP_CONTROL_INITIAL, value=self.top_control[index]))
            elif target == 'side':
                for index in range(8):
                    self.outport.send(mido.Message('control_change', control=index*10+SIDE_CONTROL_INITIAL, value=self.side_control[index]))
            elif target == 'all':
                for index in range(0, 8):
                    self.outport.send(mido.Message('control_change', control=index+TOP_CONTROL_INITIAL, value=self.top_control[index]))
                for index in range(8):
                    self.outport.send(mido.Message('control_change', control=index*10+SIDE_CONTROL_INITIAL, value=self.side_control[index]))

    def update_window(self):
        self.outport.send(mido.Message('control_change', control=WINDOW, value=self.window))

    def update(self):
        self.update_note()
        self.update_control()
        self.update_window()
    
    
    