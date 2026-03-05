import copy

from shader import Shader
from message import Message

class LaunchpadKeyboard:
    def __init__ (self, context):
        self.input = context['input']
        self.output = context['output']
        self.shader = Shader()
        self.manager = context['manager']
        self.message = None

    def update(self):
        self.output.put(Message(type="frame", data=copy.deepcopy(self.shader.frame)))
        print("update")

    