import copy

from shader import Shader

class LaunchpadKeyboard:
    def __init__ (self, context):
        self.input = context['input']
        self.output = context['output']
        self.shader = Shader()
        self.manager = context['manager']
        self.message = None

    def update(self):
        self.output.put(copy.deepcopy(self.shader))

    