import time
import os
import sys
import importlib
sys.path.insert(0, os.path.dirname(__file__))

import mido

import pad
import shader



if __name__ == '__main__':
    pad = pad.Pad()
    try:
        pad.run()
    except KeyboardInterrupt:
        pad.shader.clear()
        pad.shader.update()    




    
