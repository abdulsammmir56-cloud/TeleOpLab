
import os
import json
import cv2

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IMAGE_PATH = os.path.join(
    PROJECT_DIR, "data", "images", "robot_camera.png"
)

ANNOTATION_PATH = os.path.join(
    PROJECT_DIR, "data", "annotations", "annotations.json"
)

REPORT_DIR = os.path.join(PROJECT_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

REPORT_PATH = os.path.join(
    REPORT_DIR, "quality_report.json"
)

# --------------------------------------------------
# 2. CHECK REQUIRED FILES
# --------------------------------------------------

print("\nTELEOPLAB - DATASET QUALITY CHECK")
print("----------------------------------")

if not os.path.exists(IMAGE_PATH):
    print("ERROR: Camera image missing!")
    raise SystemExit

if not os.path.exists(ANNOTATION_PATH):
    print("ERROR: Annotation file missing!")
    raise SystemExit

print("Camera image: FOUND")
print("Annotation file: FOUND")

# --------------------------------------------------
# 3. LOAD IMAGE AND ANNOTATIONS
# --------------------------------------------------

image = cv2.imread(IMAGE_PATH)

if image is None:
    print("ERROR: Image could not be opened!")
    raise SystemExit

height, width = image.shape[:2]

with open(ANNOTATION_PATH, "r") as file:
    annotations = json.load(file)

print("Image dimensions:", width, "x", height)
print("Total annotations:", len(annotations))

# --------------------------------------------------
# 4. VALIDATE ANNOTATIONS
# --------------------------------------------------

valid_count = 0
error_count = 0

for index, annotation in enumerate(annotations):

    print(f"\nChecking annotation {index + 1}...")

    required_fields = [
        "label", "x", "y", "width", "height"
    ]

    missing_fields = [
        field for field in required_fields
        if field not in annotation
    ]

    if missing_fields:
        print("ERROR: Missing fields:", missing_fields)
        error_count += 1
        continue

    label = annotation["label"]
    x = annotation["x"]
    y = annotation["y"]
    box_width = annotation["width"]
    box_height = annotation["height"]

    if not isinstance(label, str) or not label.strip():
        print("ERROR: Invalid label!")
        error_count += 1
        continue

    coordinates = [x, y, box_width, box_height]

    if not all(
        isinstance(value, int) and not isinstance(value, bool)
        for value in coordinates
    ):
        print("ERROR: Coordinates must be integers!")
        error_count += 1
        continue

    if box_width <= 0 or box_height <= 0:
        print("ERROR: Invalid bounding box dimensions!")
        error_count += 1
        continue

    if (
        x < 0 or y < 0
        or x + box_width > width
        or y + box_height > height
    ):
        print("ERROR: Bounding box outside image!")
        error_count += 1
        continue

    print("Label:", label)
    print("Bounding box: VALID")

    valid_count += 1

# --------------------------------------------------
# 5. GENERATE QUALITY REPORT
# --------------------------------------------------

result = (
    "PASSED"
    if error_count == 0 and valid_count > 0
    else "NEEDS REVIEW"
)

report = {
    "image": IMAGE_PATH,
    "total_annotations": len(annotations),
    "valid_annotations": valid_count,
    "invalid_annotations": error_count,
    "result": result
}

with open(REPORT_PATH, "w") as file:
    json.dump(report, file, indent=4)

print("\n----------------------------------")
print("DATASET QUALITY REPORT")
print("----------------------------------")
print("Valid annotations:", valid_count)
print("Invalid annotations:", error_count)
print("RESULT:", result)
print("Report saved:", REPORT_PATH)
