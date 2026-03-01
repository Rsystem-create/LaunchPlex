import threading
import queue
import importlib
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

class Plugin:
    def __init__ (self, name):
        self.name = name
        self.key_queue = None
        self.output_queue = None
        self.module = self.load()
        
    
    def load(self):
        module = importlib.import_module(f"plugins.{self.name}")
        return module

    def run(self):
        self.module.main()

        

class PluginManager:
    def __init__(self, key_queue:queue.Queue, output_queue:queue.Queue):
        self.plugins = []
        self.loaded_plugins = []
        self.key_queue = key_queue
        self.plugin_output_queue = output_queue

        self.scan_plugins()

    def scan_plugins(self):
        self.plugins = []
        for file in os.listdir("plugins"):
            self.plugins.append(file)
            
    def list_plugins(self):
        print("Available plugins:")
        for plugin in self.plugins:
            print(f"- {plugin}")
        
    def run_plugin(self, plugin_name:str):
        plugin = Plugin(plugin_name)
        plugin.key_queue = queue.Queue()
        plugin.output_queue = self.plugin_output_queue
        self.loaded_plugins.append(plugin)

        t = threading.Thread(target=plugin.run)
        t.start()
    
    def kill_plugin(self, plugin_name:str):
        for plugin in self.loaded_plugins:
            if plugin.name == plugin_name:
                plugin.key_queue.put("exit")
                self.loaded_plugins.remove(plugin)

    def run(self):
        while True:
            while not self.key_queue.empty():
                try:
                    key_msg = self.key_queue.get()
                    print(f"Received key message: {key_msg}")
                    for plugin in self.loaded_plugins:
                        plugin.key_queue.put(key_msg)
                except queue.Empty:
                    pass

if __name__ == "__main__":
    q1 = queue.Queue()
    q2 = queue.Queue()
    pm = PluginManager(key_queue=q1, output_queue=q2)
    pm.list_plugins()
    pm.run_plugin("plugin_test")