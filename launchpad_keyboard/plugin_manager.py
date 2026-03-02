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
        context = {
            "key_queue": self.key_queue,
            "output_queue": self.output_queue
        }
        self.module.main(context)
        

        

class PluginManager:
    def __init__(self, key_queue:queue.Queue, output_queue:queue.Queue):
        self.plugins = []
        self.loaded_plugins = []
        self.key_queue = key_queue
        self.plugin_output_queue = output_queue

        self.scan_plugins()

        self.interface_code = ["scan", "list", "run <plugin_name>", "kill <plugin_name>", "clear", "exit"]

    def scan_plugins(self):
        self.plugins = []
        for file in os.listdir("plugins"):
            self.plugins.append(file)
            
    def list_plugins(self):
        print("Available plugins:")
        for plugin in self.plugins:
            print(f"- {plugin}")
        print("Loaded plugins:")
        for plugin in self.loaded_plugins:
            print(f"- {plugin.name}")
        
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
    
    def interface(self):
        while True:
            command = input("[PluginManager] > ")
            command_list = command.split()
            if command_list[0] == "scan":
                if len(command_list) != 1:
                    print(f"""Unknown Command: {command}, 
                            Usage: scan""")
                    continue
                self.scan_plugins()
            elif command_list[0] == "list":
                if len(command_list) != 1:
                    print(f"""Unknown Command: {command}, 
                            Usage: list""")
                    continue
                self.list_plugins()
            elif command_list[0] == "run":
                if len(command_list) != 2:
                    print(f"""Unknown Command: {command}, 
                            Usage: run <plugin_name>""")
                    continue
                if command_list[1] in self.loaded_plugins:
                    print(f"Plugin {command_list[1]} is already running")
                    continue
                if command_list[1] not in self.plugins:
                    print(f"Plugin {command_list[1]} does not exist")
                    continue
                self.run_plugin(command_list[1])
                    
            elif command_list[0] == "kill":
                if len(command_list) != 2:
                    print(f"""Unknown Command: {command}, 
                          Usage: kill <plugin_name>""")
                    continue
                if command_list[1] not in self.loaded_plugins:
                    print(f"Plugin {command_list[1]} is not running")
                    continue
                self.kill_plugin(command_list[1])
            elif command_list[0] == "clear":
                if len(command_list) != 1:
                    print(f"""Unknown Command: {command}, 
                          Usage: clear""")
                    continue
                os.system("clear")
            elif command_list[0] == "exit":
                if len(command_list) != 1:
                    print(f"""Unknown Command: {command}, 
                          Usage: exit""")
                break
            else:
                print(f"Unkown Command: {command}")

    def run(self):
        interface_thread = threading.Thread(target=self.interface)
        interface_thread.start()
        while True:
            
            # send key messages to running plugins
            while not self.key_queue.empty():
                try:
                    key_msg = self.key_queue.get()
                    for plugin in self.loaded_plugins:
                        plugin.key_queue.put(key_msg)
                except queue.Empty:
                    pass

            # recieve output messages from running plugins
            for plugin in self.loaded_plugins:
                try:
                    output_msg = plugin.output_queue.get(timeout=0.1)
                    print(output_msg)
                except queue.Empty:
                    pass

if __name__ == "__main__":
    q1 = queue.Queue()
    q2 = queue.Queue()
    pm = PluginManager(key_queue=q1, output_queue=q2)
    pm.list_plugins()
    pm.run_plugin("plugin_test")
