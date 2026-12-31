
import os
import json
import time

import cv2
import numpy as np
import pybullet as p
import pybullet_data


# ==========================================
# PROJECT SETTINGS
# ==========================================

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    PROJECT_DIR,
    "data",
    "robot_live_positions.json"
)

WIDTH = 480
HEIGHT = 360


# ==========================================
# START SEPARATE CAMERA SIMULATION
# ==========================================

client = p.connect(p.DIRECT)

p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")

robot = p.loadURDF(
    "franka_panda/panda.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

cube_collision = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.025, 0.025, 0.025]
)

cube_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.025, 0.025, 0.025],
    rgbaColor=[1, 0, 0, 1]
)

cube = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=cube_collision,
    baseVisualShapeIndex=cube_visual,
    basePosition=[0.65, 0, 0.03]
)

belt_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.55, 0.22, 0.025],
    rgbaColor=[0.2, 0.2, 0.24, 1]
)

p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=belt_visual,
    basePosition=[0.75, 0.35, 0.025]
)


# ==========================================
# SIDE CAMERA
# ==========================================

view_matrix = p.computeViewMatrix(
    cameraEyePosition=[0.0, -2.0, 0.65],
    cameraTargetPosition=[0.5, 0.0, 0.45],
    cameraUpVector=[0, 0, 1]
)

left = -0.35
right = 1.35
bottom = -0.05
top = 1.25
near = 0.1
far = 5.0

projection_matrix = [
    2 / (right - left), 0, 0, 0,
    0, 2 / (top - bottom), 0, 0,
    0, 0, -2 / (far - near), 0,
    -(right + left) / (right - left),
    -(top + bottom) / (top - bottom),
    -(far + near) / (far - near),
    1
]


# ==========================================
# LIVE CAMERA LOOP
# ==========================================

print("TeleOpLab live side camera started.")
print("Press ESC in the camera window to close it.")

try:

    while True:

        try:
            with open(DATA_PATH, "r") as file:
                data = json.load(file)

            joint_angles = data["joint_angles"]
            cube_position = data["cube_position"]

            # Synchronize robot joints
            for joint, angle in enumerate(joint_angles):
                p.resetJointState(
                    robot,
                    joint,
                    targetValue=angle
                )

            # Synchronize gripper joints
            # The main simulation uses finger joints 9 and 10.
            # Their positions are read from the main simulation
            # in a later synchronization improvement.

            # Synchronize cube position
            p.resetBasePositionAndOrientation(
                cube,
                cube_position,
                [0, 0, 0, 1]
            )

        except (FileNotFoundError, json.JSONDecodeError, KeyError):
            time.sleep(0.1)
            continue

        # Render the side camera
        image_data = p.getCameraImage(
            WIDTH,
            HEIGHT,
            viewMatrix=view_matrix,
            projectionMatrix=projection_matrix,
            renderer=p.ER_TINY_RENDERER
        )

        image = np.asarray(
            image_data[2],
            dtype=np.uint8
        ).reshape((HEIGHT, WIDTH, 4))[:, :, :3]

        image = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2BGR
        )

        cv2.imshow(
            "TeleOpLab - Live 2D Side Camera",
            image
        )

        if cv2.waitKey(1) & 0xFF == 27:
            break

        time.sleep(0.05)

except KeyboardInterrupt:
    print("Camera stopped.")

finally:
    cv2.destroyAllWindows()

    if p.isConnected(client):
        p.disconnect(client)

    print("Live side camera closed.")
