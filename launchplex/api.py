import copy

from shader import Shader

class LaunchpadKeyboard:
    def __init__ (self, context):
        self.key_queue = context['key_queue']
        self.output_queue = context['output_queue']
        self.shader = Shader()
        self.manager = context['manager']

    def update(self):
        self.output_queue.put(copy.deepcopy(self.shader))
    