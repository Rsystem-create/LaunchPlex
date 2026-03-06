import launchplex as lpx
import time
import mido
def main(ctx):
    o = mido.open_output('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 24:1')
    a = lpx.LaunchpadKeyboard(context=ctx)
    fps = 10
    time_duration = 1.0/fps
    while True:
        start_time = time.time()
        for i in range(8):
            for j in range(8):
                a.shader.set_color(row=i, col=j, color=i*8+j)
                o.send("note_on", note=81 - i * 10 + j, velocity=i*8+j)
                end_time = time.time()
                time.sleep(max(0, 1-(end_time - start_time)))
                print(end_time - start_time)