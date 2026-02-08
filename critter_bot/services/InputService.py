import pydirectinput
import time
import random

class InputService:
    def __init__(self):
        # Fail-safe: Drag mouse to top-left corner to kill the bot immediately
        pydirectinput.FAILSAFE = True
        pydirectinput.PAUSE = 0.1  # Default pause between actions

    def click(self, x: int, y: int):
        """
        Moves mouse to (x,y) with slight randomization and clicks.
        """
        # Add slight randomness to look human (±3 pixels)
        rx = x + random.randint(-3, 3)
        ry = y + random.randint(-3, 3)

        pydirectinput.moveTo(rx, ry)
        time.sleep(random.uniform(0.05, 0.15))  # Small hesitation
        pydirectinput.click()

    def press_key(self, key: str):
        """
        Presses a keyboard key (e.g., '1', 'w', 'space').
        """
        print(f"[Input] Pressing key: {key}")
        pydirectinput.press(key)
        # Random delay after pressing to simulate reaction time
        time.sleep(random.uniform(0.2, 0.5))

    def hold_key(self, key: str, duration: float):
        """
        Holds a key down for 'duration' seconds (useful for walking).
        """
        print(f"[Input] Holding {key} for {duration}s")
        pydirectinput.keyDown(key)
        time.sleep(duration)
        pydirectinput.keyUp(key)

    def random_sleep(self, min_seconds: float = 0.5, max_seconds: float = 1.5):
        """
        Sleeps for a random amount of time.
        Crucial for loops to avoid being flagged as a bot.
        """
        time.sleep(random.uniform(min_seconds, max_seconds))

input_service = InputService()