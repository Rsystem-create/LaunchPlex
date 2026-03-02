import launchpad_keyboard as lpk

def main(ctx):
    a = lpk.LaunchpadKeyboard(context=ctx)
    while True:
        a.shader.set_color(0, 0, color=12)
        a.update()

        

        

