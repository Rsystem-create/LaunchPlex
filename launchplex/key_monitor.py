import mido
import queue
import threading
import time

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