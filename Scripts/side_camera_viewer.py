import os
import time
import cv2

PROJECT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IMAGE_PATH = os.path.join(
    PROJECT_FOLDER,
    "data",
    "images",
    "robot_side_view_live.png"
)

WINDOW_NAME = "Robot Side Camera"


def main():
    print("Side camera viewer started.")
    print("Waiting for the simulation camera...")
    print("Press Q to close this viewer.")

    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

    while True:
        if os.path.exists(IMAGE_PATH):
            frame = cv2.imread(IMAGE_PATH)

            if frame is not None:
                cv2.imshow(WINDOW_NAME, frame)

        key = cv2.waitKey(30) & 0xFF

        if key == ord("q"):
            break

        time.sleep(0.03)

    cv2.destroyAllWindows()
    print("Side camera viewer closed.")


if __name__ == "__main__":
    main()