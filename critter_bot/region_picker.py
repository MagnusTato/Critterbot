import cv2
from screen_capture import ScreenCapture

cap = ScreenCapture()

# Grab ONE screenshot
frame = cap.get_full_frame().copy()
points = []

def mouse_callback(event, x, y, flags, param):
    global points, frame

    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        print(f"Point {len(points)}: {x}, {y}")

        # Draw point
        cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)

        if len(points) == 2:
            x1, y1 = points[0]
            x2, y2 = points[1]

            left = min(x1, x2)
            top = min(y1, y2)
            width = abs(x2 - x1)
            height = abs(y2 - y1)

            print("\n--- REGION ---")
            print(f"x = {left}")
            print(f"y = {top}")
            print(f"width = {width}")
            print(f"height = {height}")
            print("--------------\n")

            # Draw rectangle
            cv2.rectangle(
                frame,
                (left, top),
                (left + width, top + height),
                (0, 255, 0),
                2
            )

            points = []

cv2.namedWindow("Region Picker")
cv2.setMouseCallback("Region Picker", mouse_callback)

while True:
    cv2.imshow("Region Picker", frame)

    if cv2.waitKey(1) == ord("q"):
        break

cv2.destroyAllWindows()
