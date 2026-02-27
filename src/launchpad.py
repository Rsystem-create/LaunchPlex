import time
import os
import importlib
import inspect

import mido
import shader

class Pad():
    def __init__(self):
        self.inport, self.outport = self.get_ports()
        self.shader = shader.Shader(inport=self.inport, outport=self.outport)
        self.plugins = self.get_plugins()

    def get_ports(self):
        keywords = ['Launchpad', 'Mini', 'MK3', 'MI']
        while True:
            inports = mido.get_input_names()
            outports = mido.get_output_names()

            inport = None
            outport = None

            for port in inports:
                if all(keyword in port for keyword in keywords):
                    inport = mido.open_input(port)
                    break
    
            for port in outports:
                if all(keyword in port for keyword in keywords):
                    outport = mido.open_output(port)
                    break
    
            if inport and outport:
                return inport, outport  
            else:
                print("Waiting for Launchpad...")
                time.sleep(1)  
    
    def get_plugins(self):
        plugins = {}
        for file in os.listdir("plugins"):
            if file.endswith(".py"):
                path = os.path.join("plugins", file)

                spec = importlib.util.spec_from_file_location(file, path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
            
                contents = {}
                for name, obj in inspect.getmembers(module):
                    if not name.startswith("__") and (inspect.isclass(obj) or inspect.isfunction(obj)):
                        contents[name] = obj
                plugins[file] = contents

        return plugins

    def run(self):
        pass
