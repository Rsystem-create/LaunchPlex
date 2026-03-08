import threading
import queue
import importlib
import os
import sys
import time
from datetime import datetime
import json

from key import KeyboardLayout
from shader import *
from message import Message

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

class Plugin:
    def __init__ (self, name):
        self.name = name
        self.permission = None
        self.input = None
        self.output = None
        self.state = "stop"
        self.module = None
        
    
    def load(self):
        module = importlib.import_module(f"plugins.{self.name}")
        return module

    def run(self, manager=None):
        self.module = self.load()
        context = {
            "input": self.input,
            "output": self.output,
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
        self.frame = Frame()
        self.frames = {}
        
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
            if plugin.permission == "admin":
                self.plugins.insert(0, plugin)
            else:
                self.plugins.insert(-1, plugin)
            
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
        plugin.input = queue.Queue()
        plugin.output = queue.Queue()
        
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
        self.log_queue.put({"operation": "run_plugin", "plugin": plugin_name})
    
    def kill_plugin(self, plugin_name:str):
        for plugin in self.loaded_plugins:
            if plugin.name == plugin_name:
                # plugin.key_queue.put("exit")
                plugin.state = "stop"
                self.loaded_plugins.remove(plugin)
                del self.frames[plugin_name] # desert left plugin frame
                self.log_queue.put({"operation": "kill_plugin", "plugin": plugin_name})
    
    def switch_to_plugin(self, plugin_name:str):
        for plugin in self.loaded_plugins:
            if plugin.name == plugin_name:
                self.loaded_plugins.remove(plugin)
                self.loaded_plugins.insert(0, plugin)
        self.log_queue.put({"operation": "switch_to_plugin", "plugin": plugin_name})
    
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

    def process_key_msg(self):        
        while True:
            loop_start = time.time()

            # key messages
            while True:
                try:
                    key_msg = self.key_queue.get_nowait()
                    # first layer plugin gets all notes and directions
                    if key_msg.type == "note_on":
                        if self.loaded_plugins:
                            row = 8 - key_msg.note // 10
                            col = key_msg.note % 10 - 1
                            self.loaded_plugins[0].input.put(Message(
                                type="key", 
                                data={"type": "note", 
                                      "value": (row, col), 
                                      "velocity": key_msg.velocity}))
                    elif key_msg.control in self.keys.directions:
                        if self.loaded_plugins:
                            index = key_msg.control % 10 - 1
                            self.loaded_plugins[0].input.put(Message(
                                type="key", 
                                data={"type": "top_control", 
                                      "value": index, 
                                      "velocity": key_msg.value}))

                    # admin plugin gets all other control messages
                    elif key_msg.control in self.keys.tabs or key_msg.control == self.keys.home:
                        for plugin in self.loaded_plugins:
                            if plugin.permission == "admin":
                                index = (SIDE_CONTROL_INITIAL - key_msg.control) // 10
                                plugin.input.put(Message(
                                    type="key", 
                                    data={"type": "side_control", 
                                          "value": index, 
                                          "velocity": key_msg.value}))
                except queue.Empty:
                    break

            loop_elapsed = time.time() - loop_start
            if loop_elapsed > 0.01:
                print(f"[WARNING] key_msg_thread time consumeing: {loop_elapsed*1000:.1f}ms")
            time.sleep(0.001)
                

    def process_frame_msg(self):
        last_frame_time = time.time()
        min_frame_interval = 0.01
        while True:
            loop_start = time.time()
            frame_updated = False
            
            if self.loaded_plugins:
                finnal_output = self.frame
                frame_updated = False

                # get first layer plugin output
                if self.loaded_plugins[0].permission == "admin":
                    try:
                        finnal_output = self.loaded_plugins[0].output.get_nowait().data
                        self.frames[self.loaded_plugins[0].name] = finnal_output
                        frame_updated = True
                    except queue.Empty:
                        try:
                            finnal_output = self.frames[self.loaded_plugins[0].name]
                            frame_updated = True
                        except KeyError:
                            pass
                else:
                    try:
                        plugin_output = self.loaded_plugins[0].output.get_nowait().data
                        self.frames[self.loaded_plugins[0].name] = plugin_output
                        finnal_output.note = plugin_output.note
                        finnal_output.top_control = plugin_output.top_control
                        frame_updated = True
                    except queue.Empty:
                        try:
                            plugin_output = self.frames[self.loaded_plugins[0].name]
                            finnal_output.note = plugin_output.note
                            finnal_output.top_control = plugin_output.top_control
                            frame_updated = True
                        except KeyError:
                            pass

                    # get admin side control output
                    for plugin in self.loaded_plugins:
                        if plugin.permission == "admin":
                            try:
                                admin_frame = plugin.output.get_nowait().data
                                self.frames[plugin.name] = admin_frame
                            except queue.Empty:
                                try:
                                    admin_frame = self.frames[plugin.name]
                                except KeyError:    
                                    pass
                            finnal_output.side_control = admin_frame.side_control
                            frame_updated = True

                # desert left shader_output
                for plugin in self.loaded_plugins:
                    while True:
                        try:
                            other_frame = plugin.output.get_nowait().data
                            self.frames[plugin.name] = other_frame
                        except queue.Empty:
                            break

                if frame_updated:
                    # send final output to the output queue
                    self.finnal_output_queue.put(finnal_output)

                    # send admin output to admin plugins
                    for plugin in self.loaded_plugins:
                        if plugin.permission == "admin":
                            plugin.input.put(Message(type="frame", data=finnal_output))

            loop_elapsed = time.time() - loop_start
            if loop_elapsed > 0.01:
                print(f"[WARNING] frame_msg_thread time consuming: {loop_elapsed*1000:.1f}ms")
            
            
            elapsed = time.time() - last_frame_time
            if elapsed < min_frame_interval:
                time.sleep(min_frame_interval - elapsed)
            last_frame_time = time.time()
    
    def process_log_msg(self):

        log_time = datetime.now().strftime("%Y-%m-%d")
        
        while True:
            loop_start = time.time()

            # get log messages
            if not self.log_queue.empty():
                while True:
                    try:
                        log_msg = self.log_queue.get_nowait()

                        # send log messages to admin plugins
                        for plugin in self.loaded_plugins:
                            if plugin.permission == "admin":
                                plugin.input.put(Message(type="log", data=log_msg))

                        # write log messages to file
                        current_time = datetime.now().strftime("[%H:%M:%S]")
                        with open(f"logs/log-{log_time}.txt", "a") as log_file:
                            log_file.write(f"{current_time}{log_msg}\n")
                    except queue.Empty:
                        break

            # time consuming check
            loop_elapsed = time.time() - loop_start
            if loop_elapsed > 0.1:
                    print(f"[WARNING] log_msg_thread time consuming: {loop_elapsed*1000:.1f}ms")
            time.sleep(0.05)

    def _startup(self):
        for plugin in self.startup:
            self.run_plugin(plugin)
    
    def run(self):
        interface_thread = threading.Thread(target=self.interface)
        interface_thread.start()

        key_msg_thread = threading.Thread(target=self.process_key_msg)
        key_msg_thread.start()

        self.frame_msg_thread = threading.Thread(target=self.process_frame_msg)
        self.frame_msg_thread.start()

        self.log_msg_thread = threading.Thread(target=self.process_log_msg)
        self.log_msg_thread.start()

        self._startup()
        
        while True:
            time.sleep(0.1)

