import launchplex as lpx
import time

def main(ctx):
    a = lpx.LaunchpadKeyboard(context=ctx)
    if_stop = False
    while True:
        if if_stop:
            time.sleep(1)
        else:
            for i in range(8):
                for j in range(8):
                    a.shader.set_color(row = i, col = j, color = i * 8 + j)
                    a.update()
                    time.sleep(0.1)
            if_stop = True

