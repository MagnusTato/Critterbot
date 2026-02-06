import cv2
import numpy as np

class Vision:
    def __init__(self):
        pass

    def match_template(self, region_image, template_path, threshold=0.8):
        template = cv2.imread(template_path)

        result = cv2.matchTemplate(
            region_image,
            template,
            cv2.TM_CCOEFF_NORMED
        )

        _, max_val, _, _ = cv2.minMaxLoc(result)

        return max_val >= threshold, max_val
