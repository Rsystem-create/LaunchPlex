import threading
import queue

import mido

import shader
import time
import plugin_manager
import launchplex.key as key


class Pad:
    def __init__(self):
        self.inport = self.get_inport()
        self.outport = self.get_outport()
        print(self.inport)

        self.key_queue = queue.Queue()
        self.shader_input_queue = queue.Queue()
        self.log_queue = queue.Queue()

        self.render = shader.Render(self.outport, self.shader_input_queue)
        self.key_monitor = key.KeyMonitor(self.inport, self.key_queue)
        self.plugin_manager = plugin_manager.PluginManager(self.key_queue, self.shader_input_queue, self.log_queue)
    
    def get_inport(self):
        keywords = ['Launchpad', 'Mini', 'MK3', 'MI']
        while True:
            inports = mido.get_input_names()

            for port in inports:
                if all(keyword in port for keyword in keywords):
                    return mido.open_input(port)
            
            print("No Launchpad found.")
            return None
    
    def get_outport(self):
        keywords = ['Launchpad', 'Mini', 'MK3', 'MI']
        while True:
            outports = mido.get_output_names()

            for port in outports:
                if all(keyword in port for keyword in keywords):
                    return mido.open_output(port)
            
            print("No Launchpad found.")
            return None

    def run(self):
        key_monitor_thread = threading.Thread(target=self.key_monitor.run)
        shader_thread = threading.Thread(target=self.render.run)
        plugin_manager_thread = threading.Thread(target=self.plugin_manager.run)

        key_monitor_thread.start()
        shader_thread.start()
        plugin_manager_thread.start()
        
        while True:
            time.sleep(0.1)

if __name__ == "__main__":
    p = Pad()
    p.run()
