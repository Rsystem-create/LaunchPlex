import launchplex as lpx
import time

def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)
    plugin_num = 0
    for plugin in pad.manager.plugins:
        if plugin_num >= 16:
            break
        pos = plugin_num*2
        pad.shader.draw_rect((pos//8, pos%8), (pos//8+1, pos%8+1), 5)
        pad.shader.clear_note_color(pos//8+1, pos%8+1)
        print(plugin.name, plugin.state)
        if plugin.state == "running":
            pad.shader.set_note_color(pos//8+1, pos%8+1, 21)
        plugin_num += 1
    pad.update()
    while True:
        while not pad.input.empty():
            msg = pad.input.get()
            print(msg)