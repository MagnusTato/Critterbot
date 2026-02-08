import cv2
import mss
import numpy as np
from typing import Tuple, Optional


class VisionService:
    def __init__(self):
        self.sct = mss.mss()
        # Define the monitor area (adjust 'monitor' index if you have multiple screens)
        self.monitor = self.sct.monitors[1]

    def capture_screen(self) -> np.ndarray:
        """
        Captures the screen and returns a BGR image (compatible with OpenCV).
        Fastest method available (MSS).
        """
        screenshot = self.sct.grab(self.monitor)
        img = np.array(screenshot)
        # Convert BGRA to BGR (remove alpha channel)
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

    def find_template(self, haystack: np.ndarray, template_path: str, threshold: float = 0.8) -> Optional[
        Tuple[int, int]]:
        """
        Locates an image (template) on the screen.
        Returns: (x, y) center coordinates or None.
        """
        # Load template in grayscale to speed up matching
        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        if template is None:
            print(f"[ERROR] Template not found: {template_path}")
            return None

        # Convert screen to grayscale
        gray_haystack = cv2.cvtColor(haystack, cv2.COLOR_BGR2GRAY)

        result = cv2.matchTemplate(gray_haystack, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val >= threshold:
            # Calculate center of the found match
            h, w = template.shape
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)

        return None

    def find_color_mass(self, frame: np.ndarray, color_lower: np.array, color_upper: np.array) -> bool:
        """
        Checks if a specific color exists in significant quantity (e.g., Red Health Bar).
        Useful for 'HealingState' or checking if an enemy is alive.
        """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, color_lower, color_upper)

        # Count how many pixels match the color
        pixel_count = cv2.countNonZero(mask)

        # If more than 50 pixels match, we assume the object is there
        return pixel_count > 50

vision_service = VisionService()