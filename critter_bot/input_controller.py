import pyautogui
import pydirectinput
import random
import time

class InputController:
    def __init__(self):
        pass

    def click(self, x, y):
        """
        Moves the mouse to (x,y) and clicks.
        Adds small random delays to simulate human movement.
        """
        # Random small offsets
        offset_x = random.randint(-3, 3)
        offset_y = random.randint(-3, 3)

        # Move mouse
        pydirectinput.moveTo(x + offset_x, y + offset_y, duration=random.uniform(0.05, 0.2))

        # Small pause
        time.sleep(random.uniform(0.05, 0.15))

        # Click
        pydirectinput.click()
        # Small post-click pause
        time.sleep(random.uniform(0.05, 0.2))
