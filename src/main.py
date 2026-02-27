import time
import os
import importlib

import mido

import launchpad
import shader

if __name__ == '__main__':
    pad = launchpad.Pad()
    try:
        print(pad.plugins)
        pad.plugins['padcolor.py']['regiseter']()
    except KeyboardInterrupt:
        pad.shader.clear()
        pad.shader.update()     




    
