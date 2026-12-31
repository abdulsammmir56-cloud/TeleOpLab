
import os
import cv2
import json

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IMAGE_PATH = os.path.join(
    PROJECT_DIR, "data", "images", "robot_camera.png"
)

ANNOTATION_DIR = os.path.join(
    PROJECT_DIR, "data", "annotations"
)

os.makedirs(ANNOTATION_DIR, exist_ok=True)

# --------------------------------------------------
# 2. LOAD CAMERA IMAGE
# --------------------------------------------------

image = cv2.imread(IMAGE_PATH)

if image is None:
    print("ERROR: Could not load camera image!")
    print("Expected:", IMAGE_PATH)
    raise SystemExit

print("Camera image loaded successfully!")

height, width = image.shape[:2]

# Keep original image unchanged
display_image = image.copy()

annotations = []

# --------------------------------------------------
# 3. OBJECT ANNOTATION
# --------------------------------------------------

print("\nTELEOPLAB OBJECT ANNOTATION")
print("Draw a rectangle around an object.")
print("Press ENTER or SPACE to confirm.")
print("Press ESC to finish.\n")

while True:

    box = cv2.selectROI(
        "TeleOpLab - Object Annotation",
        display_image,
        fromCenter=False,
        showCrosshair=True
    )

    x, y, w, h = map(int, box)

    if w == 0 or h == 0:
        break

    label = input("Enter object label: ").strip()

    if not label:
        print("Empty label. Skipping annotation.")
        continue

    annotation = {
        "label": label,
        "x": x,
        "y": y,
        "width": w,
        "height": h
    }

    annotations.append(annotation)

    cv2.rectangle(
        display_image,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

    cv2.putText(
        display_image,
        label,
        (x, max(y - 10, 20)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "TeleOpLab - Annotated Image",
        display_image
    )

    cv2.waitKey(500)

cv2.destroyAllWindows()

# --------------------------------------------------
# 4. SAVE ANNOTATIONS
# --------------------------------------------------

annotation_path = os.path.join(
    ANNOTATION_DIR, "annotations.json"
)

with open(annotation_path, "w") as file:
    json.dump(annotations, file, indent=4)

# --------------------------------------------------
# 5. SAVE ANNOTATED IMAGE
# --------------------------------------------------

output_image_path = os.path.join(
    PROJECT_DIR, "data", "images", "robot_annotated.png"
)

cv2.imwrite(output_image_path, display_image)

print("\nANNOTATION COMPLETE!")
print("Annotations saved:", annotation_path)
print("Image saved:", output_image_path)
print("Total annotations:", len(annotations))
