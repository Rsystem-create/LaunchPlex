import mido
import time

outport = mido.open_output('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 24:1')
inport = mido.open_input('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 24:1')

# 点亮
for note in range(11, 100):
    outport.send(mido.Message('note_on', note=note, velocity=note))

# 非阻塞监听
try:
    while True:
        for msg in inport.iter_pending():  # 非阻塞
            if msg:
                print(msg)
        time.sleep(0.01)
except KeyboardInterrupt:
    for note in range(11, 100):
        outport.send(mido.Message('note_on', note=note, velocity=0)

    print("\n退出")
