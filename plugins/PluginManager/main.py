import launchplex as lpx
import time
import queue

def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)

    def present_state():
        pad.shader.clear(target="all")
        pad.shader.set_window_color(10)
        plugin_num = 0
        for plugin in pad.manager.plugins:
            if plugin_num >= 16:
                break
            pos = plugin_num*2
            row, col = (pos//8)*2, pos%8
            pad.shader.draw_rect((row, col), (row+1, col+1), 5)
            pad.shader.clear_note_color(row+1, col+1)
            if plugin.state == "running":
                pad.shader.set_note_color(row+1, col+1, 21)
            plugin_num += 1
        pad.update()
    
    def plugin_onoff(key):
        row, col = key
        plugin_index = (row//2)*4 + col//2
        if len(pad.manager.plugins) > plugin_index:
            plugin = pad.manager.plugins[plugin_index]
            if plugin.state == "running":
                pad.manager.kill_plugin(plugin.name)
            else:
                plugin.state = "stop"
                pad.manager.run_plugin(plugin.name)
            present_state()




    def key_response(msg):
        if msg.type == "key":
            if msg.data["velocity"] == 0:
                if msg.data["type"] == "note":
                    plugin_onoff(msg.data["value"])
                elif msg.data["type"] == "control":
                    pad.manager.switch_to_plugin("PluginManager")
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
                print(msg)
                key_response(msg)
            except queue.Empty:
                pass
        time.sleep(0.1)