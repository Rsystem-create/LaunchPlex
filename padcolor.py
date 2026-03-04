import mido
import time

outport = mido.open_output('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 16:1')
inport = mido.open_input('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 16:1')


def color_represent(initial_color):
    color = initial_color
    outport.send(mido.Message('control_change', control=99, value=color))
    for row in range(8, 0, -1):
        for col in range(0, 8):
            note = 1 + 10*row + col
            outport.send(mido.Message("note_on", note=note, velocity=color%128))
            color += 1
def quit_color_represent():
    for note in range(11, 100):
        outport.send(mido.Message('note_on', note=note, velocity=0))

    print("\n退出")


icr, icc = 0, 0
initial_color = (icr * 8 + icc)%128
color_represent(initial_color)
print(f"x: {icc%8}, y: {icr%16}, initial_color: {initial_color}")
running = True
try:
    while running:
        for msg in inport.iter_pending():  # 非阻塞
            print(type(msg))
            if msg.type == 'control_change' and msg.value==0:
                if msg.control == 91:
                    icr += 1
                elif msg.control == 92:
                    icr -= 1
                    if icr < 0:
                        icr += 16
                elif msg.control == 93:
                    icc += 1
                elif msg.control == 94:
                    icc -= 1
                elif msg.control == 19:
                    quit_color_represent()
                    running = False
                    break
                initial_color = icr * 8 + icc
                if initial_color < 0:
                    initial_color += 128
                initial_color = initial_color % 128
                color_represent(initial_color)
                print(f"x: {icc%8}, y: {icr%16}, initial_color: {initial_color}")

        
                    
        time.sleep(0.01)
except KeyboardInterrupt:
    quit_color_represent()
