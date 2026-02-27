for note in range(11, 100):
        outport.send(mido.Message('note_on', note=note, velocity=0))