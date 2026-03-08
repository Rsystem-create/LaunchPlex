import launchplex as lpx
import time
import queue
import json


def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)
    side_present_loaded_plugins = []

    for plugin in pad.manager.loaded_plugins:
        side_present_loaded_plugins.append(plugin)

    with open("plugins/PluginManager/config/color.txt", "r") as f:
        colors = json.load(f)
    
    def color(plugin_name):
        try:
            return colors[plugin_name]
        except:
            return 3
        
    def present_note_state():
        plugin_num = 0
        for plugin in pad.manager.plugins:
            if plugin_num >= 16:
                break
            pos = plugin_num*2
            row, col = (pos//8)*2, pos%8
            pad.shader.draw_rect((row, col), (row+1, col+1), color(plugin.name))
            pad.shader.clear_note_color(row+1, col+1)
            if plugin.state == "running":
                pad.shader.set_note_color(row+1, col+1, 21)
            plugin_num += 1
    
    def present_control_state():
        loaded_plugin_num = 0
        for plugin in side_present_loaded_plugins:
            if loaded_plugin_num >= 7:
                break
            pad.shader.set_side_control_color(loaded_plugin_num, color(plugin.name))
            loaded_plugin_num += 1


    def present_state():
        pad.shader.clear(target="all")
        pad.shader.set_window_color(10)

        # update notes
        present_note_state()
        
        # update side controls
        present_control_state()

        pad.update()
    
    def plugin_control(key):
        row, col = key
        if row % 2 == 1 and col % 2 == 1:   # section 4: plugin on/off
            plugin_index = (row//2)*4 + col//2
            if len(pad.manager.plugins) > plugin_index:
                plugin = pad.manager.plugins[plugin_index]
                if plugin.state == "running":
                    pad.manager.kill_plugin(plugin.name)
                    side_present_loaded_plugins.remove(plugin)
                else:
                    plugin.state = "stop"
                    pad.manager.run_plugin(plugin.name)
                    side_present_loaded_plugins.append(plugin)

                present_state()




    def key_response(msg):
        if msg.type == "key":
            if msg.data["velocity"] == 0:
                if msg.data["type"] == "note":
                    plugin_control(msg.data["value"])
                elif msg.data["type"] == "side_control":
                    if msg.data["value"] == 7:
                        pad.manager.switch_to_plugin("PluginManager")
                    else:
                        try:
                            pad.manager.switch_to_plugin(side_present_loaded_plugins[msg.data["value"]].name)
                        except IndexError:
                            pass
                        present_control_state()
            pad.update()
        elif msg.type == "frame":
            pass
        elif msg.type == "log":
            if msg.data["operation"] == "switch_to_plugin" and msg.data["plugin"] == "PluginManager":
                present_state()
        else:
            pass


    present_state()
    while True:
        while not pad.input.empty():
            try:    
                msg = pad.input.get_nowait()
                key_response(msg)
            except queue.Empty:
                pass
        time.sleep(0.1)