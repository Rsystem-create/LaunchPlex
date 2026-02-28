import time
import os
import importlib
import inspect

import mido
import shader
import manager

class Pad():
    def __init__(self):
        self.inport, self.outport = self.get_ports()
        self.shader = shader.Shader(inport=self.inport, outport=self.outport)
        self.manager = manager.PluginManager()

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


    def run(self):
        # clean previous messages
        for msg in self.inport.iter_pending():
            pass
        
        self.manager.list_plugins()


        # main loop
        while True:
            # process incoming messages
            for msg in self.inport.iter_pending():
                print(msg)

            # send messages to output
            self.shader.update()
            time.sleep(0.01)

