import launchplex as lpx
import time

def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)
    
    plugin_number = 0
    for plugin in pad.manager.plugins:
        if plugin_number == 16:
            break
        pad.shader.draw_rect((plugin_number//4, plugin_number%4), (plugin_number//4+1, plugin_number%4+1), 5)
        pad.shader.clear_note_color(plugin_number//4+1, plugin_number%4+1)
        plugin_number += 1
    
    while True:
        pad.update()


        
    


        

        

