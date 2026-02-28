import time
import os
import importlib
import threading
import queue

import mido

class PortManager:
    def __init__(self):
        self.inport = None
        self.outport = None
    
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

class PadKeyMonitor:
    def __init__(self, inport):
        self.inport = inport
        print(self.inport)
    
    def get_inport(self):
        keywords = ['Launchpad', 'Mini', 'MK3', 'MI']
        while True:
            inports = mido.get_input_names()

            for port in inports:
                if all(keyword in port for keyword in keywords):
                    return mido.open_input(port)
            
            print("No Launchpad found.")
            return None
    
    def run(self):
        if not self.inport:
            return
        
        # clean previous messages
        for msg in self.inport.iter_pending():
            pass
        
        # Monitor incoming messages
        while True:
            for msg in self.inport.iter_pending():
                print(msg)

class PluginManager:
    def __init__(self):
        self.plugins = self.scan_plugins()
        self.loaded_plugins = {}
    
    def scan_plugins(self):
        plugins = []
        for item in os.listdir('plugins'):
            item_path = os.path.join("plugins", item)
            if os.path.isdir(item_path):
                plugins.append(item)
        
        return plugins
    
    def update_plugins(self):
        self.plugins = self.scan_plugins()

    def list_plugins(self):
        print("Available plugins:")
        for plugin in self.plugins:
            print(f"- {plugin}")
    
    def load_plugin(self, plugin_name):
        if plugin_name not in self.plugins:
            print(f"Plugin '{plugin_name}' not found.")
            return None

        try:
            module = importlib.import_module(f"plugins.{plugin_name}")
            plugin = module.Plugin()
            self.loaded_plugins[plugin_name] = plugin
            return plugin
        except Exception as e:
            print(f"Error loading plugin '{plugin_name}': {e}")
            return None
    
    def unload_plugin(self, plugin_name):
        if plugin_name in self.loaded_plugins:
            del self.loaded_plugins[plugin_name]
            print(f"Plugin '{plugin_name}' unloaded.")
        else:
            print(f"Plugin '{plugin_name}' is not loaded.")
    
    def run(self):
        self.update_plugins()
        self.list_plugins()
        pass

class Pad:
    def __init__(self):
        self.port_manager = PortManager()
        self.plugin_manager = PluginManager()
        self.inport = self.port_manager.get_inport()
        self.outport = self.port_manager.get_outport()
        self.key_monitor = PadKeyMonitor(self.inport)
        self.message_queue = queue.Queue()
    
    def run(self):
        if not self.inport or not self.outport:
            print("Failed to initialize ports.")
            return
        
        # Start monitoring key presses
        self.key_monitor.run()




if __name__ == "__main__":
    pad = Pad()
    pad.run()