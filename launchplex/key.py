import mido
import queue
import threading
import time



class KeyboardLayout:
    def __init__(self):
        self.K_up, self.K_down, self.K_left, self.K_right= 91, 92, 93, 94
        self.directions = [self.K_up, self.K_down, self.K_left, self.K_right]
        self.window = 99
        self.tabs = [tab*10 + 29 for tab in range(7)]
        self.home = 19
        self.notes = [[row*10 + col + 11 for col in range(8)] for row in range(8)]


class KeyMonitor:
    def __init__(self, inport, key_queue:queue.Queue):
        self.key_queue = key_queue
        self.inport = inport
    
    def key_monitoring(self):
        for msg in self.inport.iter_pending():
            self.key_queue.put(msg)

    def clear_message(self):
        for msg in self.inport.iter_pending():
            pass

    def run(self):
        self.clear_message()

        try:
            while True:
                self.key_monitoring()
                time.sleep(0.01)
        except KeyboardInterrupt:
            print("KeyboardInterrupt -> Exiting")

if __name__ == "__main__":
    key_queue = queue.Queue()
    km = KeyMonitor(mido.open_input('Launchpad Mini MK3:Launchpad Mini MK3 LPMiniMK3 MI 16:1'), key_queue)
    km.run()