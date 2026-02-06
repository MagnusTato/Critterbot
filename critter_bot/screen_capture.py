# screen_capture.py

import mss
import numpy as np

class ScreenCapture:
    def __init__(self, monitor_number=1):
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[monitor_number]

    def get_full_frame(self):
        screenshot = self.sct.grab(self.monitor)
        frame = np.array(screenshot)
        frame = frame[:, :, :3]
        return frame

    def get_region(self, x, y, width, height):
        region = {
            "top": y,
            "left": x,
            "width": width,
            "height": height
        }

        screenshot = self.sct.grab(region)
        frame = np.array(screenshot)
        frame = frame[:, :, :3]
        return frame
