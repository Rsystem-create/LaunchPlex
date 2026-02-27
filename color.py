import mido
import time

outport = mido.open_output('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 24:1')
inport = mido.open_input('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 24:1')


def color_represent(initial_color):
    color = initial_color
    for row in range(0, 8):
        for col in range(0, 8):
            note = 11 + 10*row + col
            outport.send(mido.Message("note_on", note=note, velocity=color%128))
            color += 1


icr, icc = 0, 0
running = True
try:
    while running:
        for msg in inport.iter_pending():  # 非阻塞
            if msg.type == 'control_change' and msg.value==0:
                if msg.control == 91:
                    icr -= 1
                    if icr < 0:
                        icr += 15
                elif msg.control == 92:
                    icr += 1
                elif msg.control == 93:
                    icc += 1
                elif msg.control == 94:
                    icc -= 1
                initial_color = icr * 8 + icc
                if initial_color < 0:
                    initial_color += 128
                print(f"icr: {icr}, icc: {icc}, initial_color: {initial_color}")
                color_represent(initial_color)

        
                    
        time.sleep(0.01)
except KeyboardInterrupt:
    for note in range(11, 100):
        outport.send(mido.Message('note_on', note=note, velocity=0))

    print("\n退出")
