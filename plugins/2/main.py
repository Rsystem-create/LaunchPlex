import launchplex as lpx
import time

def main(ctx):
    a = lpx.LaunchpadKeyboard(context=ctx)
    fps = 10
    frame_time = 1.0 / fps
    
    while True:
        frame_start = time.time()
        
        # 一次性设置所有格子的颜色
        for i in range(8):
            for j in range(8):
                a.shader.set_color(row=i, col=j, color=i*8+j)
        
                # 只更新一次，发送完整的帧
                a.update()
                time.sleep(0.1)
        
        # 计算本帧花费的时间，然后sleep剩余时间
        elapsed = time.time() - frame_start
        sleep_time = max(0, frame_time - elapsed)
        time.sleep(sleep_time)
        
        # 可选：打印实际FPS
        actual_fps = 1.0 / (time.time() - frame_start)
        print(f"实际FPS: {actual_fps:.2f}")
