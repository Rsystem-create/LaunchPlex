import launchplex as lpx
import time

def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)
    
    while True:
        color = 0
        for row in range(8):
            for col in range(8):
                pad.shader.set_color(row, col, color=color)
                color += 1
                time.sleep(0.1)
        pad.update()
