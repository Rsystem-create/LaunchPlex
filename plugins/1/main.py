import launchplex as lpx
import time

def main(ctx):
    a = lpx.LaunchpadKeyboard(context=ctx)
    while True:
        a.shader.set_color(0, 0, color=12)
        a.update()
        time.sleep(0.1)


        

        

