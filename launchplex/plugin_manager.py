import threading
import queue
import importlib
import os
import sys
import time
import json

from key import KeyboardLayout
from shader import Shader
from message import Message

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

class Plugin:
    def __init__ (self, name):
        self.name = name
        self.permission = None
        self.key_queue = None
        self.output_queue = None
        self.state = "stop"
        self.module = None
        
    
    def load(self):
        module = importlib.import_module(f"plugins.{self.name}")
        return module

    def run(self, manager=None):
        self.module = self.load()
        context = {
            "input": self.key_queue,
            "output": self.output_queue,
            "permisson": self.permission,
            "manager": manager
        }
        self.module.main(context)

        

        

class PluginManager:
    def __init__(self, key_queue:queue.Queue, output_queue:queue.Queue, log_queue:queue.Queue):
        self.plugins = []
        self.loaded_plugins = []
        self.key_queue = key_queue
        self.finnal_output_queue = output_queue
        self.log_queue = log_queue
        self.keys = KeyboardLayout()
        self.frame = Shader()
        
        with open("config/permission/admin.txt", "r") as admin:
            self.admin = json.load(admin)

        with open("config/start/auto_start.txt", "r") as startup:
            self.startup = json.load(startup)

        self.scan_plugins()

        self.interface_code = ["scan", "list", "run <plugin_name>", "kill <plugin_name>", "clear", "exit"]

    def scan_plugins(self):
        self.plugins = []
        for file in os.listdir("plugins"):
            plugin = Plugin(file)
            self.plugins.append(plugin)
            
    def list_plugins(self):
        print("Available plugins:")
        for plugin in self.plugins:
            print(f"- {plugin.name}")
        print("Loaded plugins:")
        for plugin in self.loaded_plugins:
            print(f"- {plugin.name}")
        
    def run_plugin(self, plugin_name:str):
        # find plugin
        plugin = None
        for plugin in self.plugins:
            if plugin.name == plugin_name:
                if plugin.state == "running":
                    print(f"Plugin {plugin_name} is already running")
                    return
                break
        else:
            print(f"Plugin {plugin_name} does not exist")
            return
        
        # plugin queue settings
        plugin.key_queue = queue.Queue()
        plugin.output_queue = queue.Queue()
        
        # plugin permisson settings
        manager = None 
        if plugin_name in self.admin:
            plugin.permission = "admin"
            manager = self
        else:
            # in case of plugin who used to be "admin" , we need to reset it "user" here.
            plugin.permission = "user" 

        plugin.state = "running"
        t = threading.Thread(target=plugin.run, args=(manager,))
        t.start()

        self.loaded_plugins.insert(0, plugin)
        self.log_queue.put({"run_plugin": plugin_name})
    
    def kill_plugin(self, plugin_name:str):
        for plugin in self.loaded_plugins:
            if plugin.name == plugin_name:
                plugin.key_queue.put("exit")
                plugin.state = "stop"
                self.loaded_plugins.remove(plugin)
                self.log_queue.put({"kill_plugin": plugin_name})
    
    def switch_to_plugin(self, plugin_name:str):
        for plugin in self.loaded_plugins:
            if plugin.name == plugin_name:
                self.loaded_plugins.remove(plugin)
                self.loaded_plugins.insert(0, plugin)
        self.log_queue.put({"switch_to_plugin": plugin_name})

    def interface(self):
        while True:
            command = input("[PluginManager] > ")
            command_list = command.split()
            if not command_list:
                continue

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
                ifExist = False
                for plugin in self.loaded_plugins:
                    if plugin.name == command_list[1]:
                        self.loaded_plugins.remove(plugin)
                        ifExist = True
                if not ifExist:
                    print(f"Plugin {command_list[1]} not found")
            
            elif command_list[0] == "switch_to":
                if len(command_list) != 2:
                    print(f"""Unknown Command: {command}, 
                          Usage: switch_to <plugin_name>""")
                    continue
                ifExist = False
                for plugin in self.loaded_plugins:
                    if plugin.name == command_list[1]:
                        self.loaded_plugins.remove(plugin)
                        self.loaded_plugins.insert(0, plugin)
                        ifExist = True
                if not ifExist:
                    print(f"Plugin {command_list[1]} not found")
            
            elif command_list[0] == "permission":
                if len(command_list) < 3:
                    print(f"""Unknown Command: {command}, 
                          Usage: pemission <operation> <plugin_name> <arg>""")
                if command_list[1] == "list":
                    plugin_name = command_list[2]
                    if plugin_name not in self.plugins:
                        print(f"""Plugin {plugin_name} not exist""")
                        continue
                    if command_list[2] in self.admin:
                        print("admin")
                    else:
                        print("user")
                elif command_list[1] == "set":
                    plugin_name = command_list[2]
                    if plugin_name not in self.plugins:
                        print(f"""Plugin {plugin_name} not exist""")
                        continue
                    if len(command_list) != 4:
                        print(f"""Unknown Command: {command}, 
                          Usage: pemission <operation> <plugin_name> <arg>""")
                        continue
                    if command_list[3] == "admin":
                        if plugin_name not in self.admin:
                            self.admin.append(plugin_name)
                            with open("config/permission/admin.txt", "w") as admin:
                                admin.write(json.dumps(self.admin))
                    elif command_list[3] == "user":
                        if plugin_name in self.admin:
                            self.admin.remove(plugin_name)
                            with open("config/permission/admin.txt", "w") as admin:
                                admin.write(json.dumps(self.admin))
                    else:
                        print(f"""Unknown Command: {command}, 
                          Usage: pemission <operation> <plugin_name> <arg>""")
                        continue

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
                print(f"Unknown Command: {command}")

    def send_msg_to_plugins(self):
        msg = Message()
        while not self.key_queue.empty():
                try:
                    key_msg = self.key_queue.get()
                    if key_msg.type == "note_on" or key_msg.control in self.keys.directions:
                        if self.loaded_plugins:
                            self.loaded_plugins[0].key_queue.put(key_msg)
                    else:
                        if key_msg.control in self.keys.tabs or key_msg.control == self.keys.home:
                            for plugin in self.loaded_plugins:
                                if plugin.permission == "admin":
                                    plugin.key_queue.put(key_msg)
                except queue.Empty:
                    pass
    
    def get_plugin_output(self):
        if self.loaded_plugins:
            # get admin plugin output (this will get output of the first admin, then desert else admin output)
            admin_output = Shader()
            for plugin in self.loaded_plugins:
                if plugin.permission == "admin":
                    if plugin.output_queue.empty():
                        continue
                    while not plugin.output_queue.empty():
                        admin_output = plugin.output_queue.get()
                    if admin_output:
                        break
            
            # pick out the output of the top layer plugin
            plugin_output = None
            if self.loaded_plugins[0].permission == "admin":
                plugin_output = admin_output
            else:
                while not self.loaded_plugins[0].output_queue.empty():
                    plugin_output = self.loaded_plugins[0].output_queue.get()
            
            # desert left shader_output
            for plugin in self.loaded_plugins:
                while not plugin.output_queue.empty():
                    _ = plugin.output_queue.get()
            
            # send final output to shader
            if plugin_output:
                final_output = plugin_output
                final_output.side_control_colors = admin_output.side_control_colors
                self.finnal_output_queue.put(final_output)

    def _startup(self):
        for plugin in self.startup:
            self.run_plugin(plugin)
    
    def run(self):
        interface_thread = threading.Thread(target=self.interface)
        interface_thread.start()

        self._startup()
        
        while True:

            # send key messages to running plugins
            self.send_msg_to_plugins()
            self.get_plugin_output()
            time.sleep(0.1)




if __name__ == "__main__":
    q1 = queue.Queue()
    q2 = queue.Queue()
    pm = PluginManager(key_queue=q1, output_queue=q2)
    pm.list_plugins()
    pm.run_plugin("plugin_test")
