import os

def color_represent(initial_color):
    color = initial_color
    outport.send(mido.Message('control_change', control=99, value=color))
    for row in range(8, 0, -1):
        for col in range(0, 8):
            note = 1 + 10*row + col
            outport.send(mido.Message("note_on", note=note, velocity=color%128))
            color += 1


class PadColor:
    def __init__(self):
        self.launchpad = 1