import keyboard
import time
import launchplex as lpx
import queue

def main(ctx):
    pad = lpx.LaunchpadKeyboard(ctx)
    pad.shader.set_color(row=1, col=3, color=13)
    pad.shader.set_color(row=2, col=2, color=13)
    pad.shader.set_color(row=2, col=3, color=13)
    pad.shader.set_color(row=2, col=4, color=13)

    pad.shader.draw_rect((3, 0), (4, 1), color=9)
    pad.shader.set_color(row=1, col=2, color=33)
    pad.shader.set_color(row=1, col=4, color=33)
    
    pad.shader.draw_rect((4, 5), (6, 7), color=43)
    pad.update()
    while True:
        while not pad.input.empty():
            try:
                msg = pad.input.get_nowait()
                if msg.type == "key":
                    if msg.data["type"] == "note":
                        if msg.data["velocity"] > 0:
                            pos = msg.data["value"]
                            if pos == (1, 2):
                                keyboard.press("q")
                                pad.shader.set_color(row=1, col=2, color=21)
                            elif pos == (1, 3):
                                keyboard.press("w")
                                pad.shader.set_color(row=1, col=3, color=21)
                            elif pos == (1, 4):
                                keyboard.press("e")
                                pad.shader.set_color(row=1, col=4, color=21)
                            elif pos == (2, 2):
                                keyboard.press("a")
                                pad.shader.set_color(row=2, col=2, color=21)
                            elif pos == (2, 3):
                                keyboard.press("s")
                                pad.shader.set_color(row=2, col=3, color=21)
                            elif pos == (2, 4):
                                keyboard.press("d")
                                pad.shader.set_color(row=2, col=4, color=21)
                            elif pos == (3, 0) or pos == (4, 0) or pos == (3, 1) or pos == (4, 1):
                                keyboard.press("shift")
                                pad.shader.draw_rect((3, 0), (4, 1), color=21)
                                pad.shader.set_color(row=4, col=1, color=21)
                            elif pos == (4, 5) or pos == (5, 5) or pos == (4, 6) or pos == (5, 6) or pos == (4, 7) or pos == (5, 7):
                                keyboard.press("space")
                                pad.shader.draw_rect((4, 5), (6, 7), color=21)
                        else:
                            pos = msg.data["value"]
                            if pos == (1, 2):
                                keyboard.release("q")
                                pad.shader.set_color(row=1, col=2, color=33)
                            elif pos == (1, 3):
                                keyboard.release("w")
                                pad.shader.set_color(row=1, col=3, color=13)
                            elif pos == (1, 4):
                                keyboard.release("e")
                                pad.shader.set_color(row=1, col=4, color=33)
                            elif pos == (2, 2):
                                keyboard.release("a")
                                pad.shader.set_color(row=2, col=2, color=13)
                            elif pos == (2, 3):
                                keyboard.release("s")
                                pad.shader.set_color(row=2, col=3, color=13)
                            elif pos == (2, 4):
                                keyboard.release("d")
                                pad.shader.set_color(row=2, col=4, color=13)
                            elif pos == (3, 0) or pos == (4, 0) or pos == (3, 1) or pos == (4, 1):
                                keyboard.release("shift")
                                pad.shader.draw_rect((3, 0), (4, 1), color=9)
                            elif pos == (4, 5) or pos == (5, 5) or pos == (4, 6) or pos == (5, 6) or pos == (4, 7) or pos == (5, 7):
                                keyboard.release("space")
                                pad.shader.draw_rect((4, 5), (6, 7), color=43)
                pad.update()
                time.sleep(0.01)
            except queue.Empty:
                pass