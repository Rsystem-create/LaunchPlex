from pynput.keyboard import Controller, Key
import os
import queue
import time
import launchplex as lpx
import json
import tkinter as tk


class Mapper:
    def __init__(self, dict=None):
        self.mapper = {}
        
        if dict:
            self.mapper = dict
        else:
            for row in range(8):
                for col in range(8):
                    self.mapper[(row, col)] = {"type": None, "value": None, "color": 3}


class MapperManager:
    def __init__(self, launchpad):
        self.pad = launchpad
        self.mappers = []
        self.mode = "run" # "run" or "edit"
        self.current_mapper_index = 0
        self.keyboard = Controller()
    
    def load_mappers(self):
        for mapper in os.listdir("keymappers"):
            with open(f"plugins/PluginManager/config/{mapper}.txt", "r") as f:
                try:
                    mapper_dict = json.load(f)
                    self.mappers.append(Mapper(mapper_dict))
                except json.JSONDecodeError:
                    print(f"Error decoding {mapper}.txt")

    def mapper_run_func(self, key, velocity):
        if velocity == 0:
            if self.mapper[self.current_mapper_index][key]["type"] == "key":
                key = self.mapper[self.current_mapper_index][key]["value"]
                self.keyboard.release(key)
            elif self.mapper[self.current_mapper_index][key]["type"] == "type":
                msg = self.mapper[self.current_mapper_index][key]["value"]
                self.keyboard.type(msg)
        else:
            if self.mapper[self.current_mapper_index][key]["type"] == "key":
                key = self.mapper[self.current_mapper_index][key]["value"]
                self.keyboard.press(key)

    def run(self):
        while True:
            if self.mode == "run":
                while True:
                    try:
                        msg = self.pad.input.get_nowait()
                        if msg.type == "key":
                            if msg.data["type"] == "note":
                                key = msg.data["value"]
                                velocity = msg.data["velocity"]
                                self.mapper_run_func(key, velocity)
                        elif msg.type == "top_control":
                            if msg.data["value"] == 0:
                                self.current_mapper_index = self.current_mapper_index - 1 if (self.current_mapper_index > 0) else 0                            
                            elif msg.data["value"] == 1:
                                self.current_mapper_index = self.current_mapper_index + 1 if (self.current_mapper_index < len(self.mappers) - 1) else len(self.mappers) - 1
                            elif msg.data["value"] == 2:
                                self.mode = "run"
                            elif msg.data["value"] == 3:
                                self.mode = "edit"
                    except queue.Empty:
                        break
            elif self.mode == "edit":
                while True:
                    try:
                        msg = self.pad.input.get_nowait()
                        if msg.type == "key":
                            if msg.data["type"] == "note":
                                key = msg.data["value"]
                                velocity = msg.data["velocity"]
                                self.mapper_edit_func(key, velocity)
                        elif msg.type == "top_control":
                            pass
                    except queue.Empty:
                        break
            time.sleep(0.1)


    



def main(ctx):
    pad = lpx.LaunchpadKeyboard(ctx)
    mapper_manager = MapperManager(pad)


    