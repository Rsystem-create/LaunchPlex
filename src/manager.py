import os
import importlib
import inspect


class PluginManager():
    def __init__(self):
        self.plugins = self.load_plugins()
    

    def load_plugins(self):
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
                file = os.path.splitext(file)[0]
                plugins[file] = contents

        return plugins

    def list_plugins(self):
        print("Available plugins:")
        for i in self.plugins.keys():
            print(f"- {i}")
    
    def run_plugin(self, name):
        if name in self.plugins:
            plugin = self.plugins[name]
            if 'main' in plugin:
                plugin['main']()
            else:
                print(f"Plugin '{name}' does not have a 'main' function.")
        else:
            print(f"Plugin '{name}' not found.")
    
    def kill_plugin(self, name):
        if name in self.plugins:
            plugin = self.plugins[name]
            if 'kill' in plugin:
                plugin['kill']()
            else:
                print(f"Plugin '{name}' does not have a 'kill' function.")
        else:
            print(f"Plugin '{name}' not found.")