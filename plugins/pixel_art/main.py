import queue
import time

import launchplex as lpx


PALETTE = [0, 3, 5, 9, 13, 21, 33, 41]


def _blank_canvas():
    return [[0 for _ in range(8)] for _ in range(8)]


def _render(pad, canvas, color_index, erase_mode):
    for row in range(8):
        for col in range(8):
            pad.shader.set_note_color(row, col, canvas[row][col])

    # Top controls: 0/1 color +/- , 2 erase toggle, 3 clear.
    pad.shader.set_top_control_color(0, PALETTE[color_index])
    pad.shader.set_top_control_color(1, PALETTE[(color_index - 1) % len(PALETTE)])
    pad.shader.set_top_control_color(2, 5 if erase_mode else 3)
    pad.shader.set_top_control_color(3, 9)



def main(ctx):
    pad = lpx.LaunchpadKeyboard(context=ctx)

    canvas = _blank_canvas()
    color_index = 1
    erase_mode = False
    dirty = True

    while True:
        while True:
            try:
                msg = pad.input.get_nowait()
            except queue.Empty:
                break

            if msg.type != "key":
                continue

            if msg.data["type"] == "note" and msg.data["velocity"] > 0:
                row, col = msg.data["value"]
                canvas[row][col] = 0 if erase_mode else PALETTE[color_index]
                dirty = True

            elif msg.data["type"] == "top_control" and msg.data["velocity"] > 0:
                index = msg.data["value"]
                if index == 0:
                    color_index = (color_index + 1) % len(PALETTE)
                elif index == 1:
                    color_index = (color_index - 1) % len(PALETTE)
                elif index == 2:
                    erase_mode = not erase_mode
                elif index == 3:
                    canvas = _blank_canvas()
                dirty = True

        if dirty:
            _render(pad, canvas, color_index, erase_mode)
            pad.update()
            dirty = False

        time.sleep(0.01)
