import mido
import time

NOTE_INITIAL = 81
TOP_CONTROL_INITIAL = 91
SIDE_CONTROL_INITIAL = 89
WINDOW = 0

class Frame:
    def __init__(self):
        self.note_colors = [[0 for _ in range(8)] for _ in range(8)]
        self.top_control_colors = [0 for _ in range(8)]
        self.side_control_colors = [0 for _ in range(8)]
        self.window_colors = 0

class Shader:
    def __init__(self):      
        self.frame = Frame()
      
    # set color

    def set_note_color(self, row, col, color:int=0):
        self.frame.note_colors[row][col] = color
    
    def set_control_color(self, index, if_top:bool = True, color:int=0):
        if if_top:
            self.frame.top_control_colors[index] = color
        else:
            self.frame.side_control_colors[index] = color
        
    def set_window_color(self, color:int=0):
        self.frame.window_colors = color

    def set_color(self, row=0, col=0, index=0, target:str = "note", if_top:bool = True, color:int=0):
        valid_target = ["note", "control", "window"]
        if target not in valid_target:
            print("Invalid target. Valid targets are: {valid_target}")
            return
        if target == "note":
            self.set_note_color(row, col, color)
        elif target == "control":
            self.set_control_color(index, if_top, color)
        elif target == "window":
            self.set_window_color(color)
    
    # get color

    def get_note_color(self, row, col):
        return self.frame.note_colors[row][col]
    
    def get_control_color(self, index, if_top:bool = True):
        if if_top:
            return self.frame.top_control_colors[index]
        else:
            return self.frame.side_control_colors[index]
    
    def get_window_color(self, color:int=0):
        return self.frame.window_colors
    
    def get_color(self, row, col, index, target:str = "note", if_top:bool = True):
        valid_target = ["note", "control", "window"]
        if target not in valid_target:
            print("Invalid target. Valid targets are: {valid_target}")
            return
        if target == "note":
            return self.get_note_color(row, col)
        elif target == "control":
            return self.get_control_color(index, if_top)
        elif target == "window":
            return self.get_window_color()
    
    # clear color

    def clear_note_color(self, row, col):
        self.frame.note_colors[row][col] = 0
    
    def clear_control_color(self, index, if_top:bool = True):
        if if_top:
            self.frame.top_control_colors[index] = 0
        else:
            self.frame.side_control_colors[index] = 0
        
    def clear_window_color(self):
        self.frame.window_colors = 0
    
    def clear(self, row, col, index, target:str = "note", if_top:bool = True):
        valid_target = ["note", "control", "window"]
        if target not in valid_target:
            print("Invalid target. Valid targets are: {valid_target}")
            return
        if target == "note":
            self.clear_note_color(row, col)
        elif target == "control":
            self.clear_control_color(index, if_top)
        elif target == "window":
            self.clear_window_color()
    
    # graphics

    def draw_rect(self, pos1:tuple[int, int], pos2:tuple[int, int], color:int=0):
        row1, col1 = pos1
        row2, col2 = pos2
        for row in range(row1, row2+1):
            for col in range(col1, col2+1):
                self.set_note_color(row, col, color)

    


class Render:
    def __init__(self, outport, shader_input_queue):
        self.outport = outport
        self.shader_input_queue = shader_input_queue
        self.frame = Frame()
    
    def _render_note(self):
        note_colors = self.frame.note_colors
        for row in range(8):
            for col in range(8):
                note = NOTE_INITIAL - row * 10 + col
                self.outport.send(mido.Message('note_on', note=note, velocity=note_colors[row][col]))
    
    def _render_top_control(self):  
        top_control_colors = self.frame.top_control_colors
        for i in range(8):
            self.outport.send(mido.Message('control_change', control=TOP_CONTROL_INITIAL + i, value=top_control_colors[i]))
    
    def _render_side_control(self):
        side_control_colors = self.frame.side_control_colors
        for i in range(8):
            self.outport.send(mido.Message('control_change', control=SIDE_CONTROL_INITIAL - i * 10, value=side_control_colors[i]))
    
    def _render_window(self):
        window_colors = self.frame.window_colors
        self.outport.send(mido.Message('control_change', control=WINDOW, value=window_colors))
    
    def _render(self):
        self._render_note()
        self._render_top_control()
        self._render_side_control()
        self._render_window()
    
    def run(self):
        while True:
            while not self.shader_input_queue.empty():
                self.frame = self.shader_input_queue.get()
            self._render()
            time.sleep(0.1)

            
