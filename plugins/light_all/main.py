import launchplex as lpx
import time

def main(ctx):
    a = lpx.LaunchpadKeyboard(context=ctx)
    
    while True:
        for i in range(8):
            for j in range(8):
                a.shader.set_color(row=i, col=j, color=i*8+j)
                a.update()      # 每画一个格子就推一帧
                time.sleep(0.1) # 让你能看清过程
            
            # 可选的：一行画完后稍停
            time.sleep(0.1)