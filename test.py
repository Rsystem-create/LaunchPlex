import mido
import time
import pyautogui

dictionary = {73:"w", 63:"s", 62:"a", 64:"d", 26:"space", 27:"space", 28:"space", 36:"space", 37:"space", 38:"space", 74:"e", 72:"esc"}

outport = mido.open_output('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 16:1')
inport = mido.open_input('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 16:1')

# 点亮
for note in range(11, 100):
    outport.send(mido.Message('note_on', note=note, velocity=0))

outport.send(mido.Message('note_on', note=73, velocity=11))
outport.send(mido.Message('note_on', note=63, velocity=11))
outport.send(mido.Message('note_on', note=62, velocity=11))
outport.send(mido.Message('note_on', note=64, velocity=11))

outport.send(mido.Message('note_on', note=72, velocity=20))
outport.send(mido.Message('note_on', note=74, velocity=20))



outport.send(mido.Message('note_on', note=36, velocity=60))
outport.send(mido.Message('note_on', note=37, velocity=60))
outport.send(mido.Message('note_on', note=38, velocity=60))
outport.send(mido.Message('note_on', note=26, velocity=60))
outport.send(mido.Message('note_on', note=27, velocity=60))
outport.send(mido.Message('note_on', note=28, velocity=60))

a = 0

outport.send(mido.Message("sysex", data=[0x00, 0x20, 0x29,
