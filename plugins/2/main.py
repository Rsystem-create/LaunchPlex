import launchplex as lpx
import time

def main(ctx):
    a = lpx.LaunchpadKeyboard(context=ctx)
    a.shader.set_control_color(1, False, 5)
    while True:
        for i in range(8):
            for j in range(8):
                a.shader.set_color(row = i, col = j, color = i * 8 + j)
                a.update()
                time.sleep(0.1)

        

        

