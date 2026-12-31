
import os
import time
import csv
import json

import numpy as np
import pybullet as p
import pybullet_data
from PIL import Image


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IMAGE_DIR = os.path.join(PROJECT_DIR, "data", "images")
DEPTH_DIR = os.path.join(PROJECT_DIR, "data", "depth")

os.makedirs(IMAGE_DIR, exist_ok=True)
os.makedirs(DEPTH_DIR, exist_ok=True)

RGB_PATH = os.path.join(IMAGE_DIR, "robot_camera.png")
DEPTH_PATH = os.path.join(DEPTH_DIR, "robot_depth.png")
SIDE_PATH = os.path.join(IMAGE_DIR, "robot_side_view.png")

CSV_PATH = os.path.join(PROJECT_DIR, "data", "robot_data.csv")
SCHEMATIC_DATA_PATH = os.path.join(
    PROJECT_DIR, "data", "robot_live_positions.json"
)


# ==================================================
# SIMULATION SETTINGS
# ==================================================

TIME_STEP = 1.0 / 240.0
STEP_SIZE = 0.10
MAX_VELOCITY = 1.0

START_POSITION = [0.65, 0.0, 0.03]

CONVEYOR_CENTER = [0.75, 0.35, 0.025]
CONVEYOR_HALF_SIZE = [0.55, 0.22, 0.025]


# ==================================================
# START PYBULLET
# ==================================================

physics_client = p.connect(p.GUI)

if physics_client < 0:
    raise RuntimeError("Could not start PyBullet.")

p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(TIME_STEP)
p.setRealTimeSimulation(0)

p.loadURDF("plane.urdf")


# ==================================================
# LOAD ROBOT
# ==================================================

robot = p.loadURDF(
    "franka_panda/panda.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

arm_joints = list(range(7))
finger_joints = [9, 10]

home_positions = [
    p.getJointState(robot, joint)[0]
    for joint in arm_joints
]

joint_positions = home_positions.copy()


# ==================================================
# CREATE RED CUBE
# ==================================================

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
    baseMass=0.08,
    baseCollisionShapeIndex=cube_collision,
    baseVisualShapeIndex=cube_visual,
    basePosition=START_POSITION
)

p.changeDynamics(cube, -1, lateralFriction=1.5)


# ==================================================
# CREATE CONVEYOR
# ==================================================

belt_collision = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=CONVEYOR_HALF_SIZE
)

belt_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=CONVEYOR_HALF_SIZE,
    rgbaColor=[0.20, 0.20, 0.24, 1]
)

p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=belt_collision,
    baseVisualShapeIndex=belt_visual,
    basePosition=CONVEYOR_CENTER
)


# ==================================================
# GREEN STARTING MARKER
# ==================================================

for x_offset, y_offset, size_x, size_y in [
    (0, 0.035, 0.035, 0.002),
    (0, -0.035, 0.035, 0.002),
    (0.035, 0, 0.002, 0.035),
    (-0.035, 0, 0.002, 0.035)
]:
    marker_visual = p.createVisualShape(
        p.GEOM_BOX,
        halfExtents=[size_x, size_y, 0.002],
        rgbaColor=[0, 1, 0, 1]
    )

    p.createMultiBody(
        baseMass=0,
        baseVisualShapeIndex=marker_visual,
        basePosition=[
            START_POSITION[0] + x_offset,
            START_POSITION[1] + y_offset,
            0.001
        ]
    )


# ==================================================
# CONVEYOR VISUAL MARKERS
# ==================================================

belt_markers = []

for i in range(12):
    marker = p.createVisualShape(
        p.GEOM_BOX,
        halfExtents=[0.008, 0.008, 0.002],
        rgbaColor=[1, 0.8, 0, 1]
    )

    marker_id = p.createMultiBody(
        baseMass=0,
        baseVisualShapeIndex=marker,
        basePosition=[
            CONVEYOR_CENTER[0] - 0.50 + i * 0.09,
            CONVEYOR_CENTER[1],
            CONVEYOR_CENTER[2] + 0.027
        ]
    )

    belt_markers.append(marker_id)


# ==================================================
# LIVE DATA FOR 2D SCHEMATIC
# ==================================================

def save_live_robot_data():

    joint_angles = [
        p.getJointState(robot, joint)[0]
        for joint in arm_joints
    ]

    link_positions = [
        list(p.getLinkState(
            robot,
            joint,
            computeForwardKinematics=True
        )[0])
        for joint in arm_joints
    ]

    cube_position, _ = p.getBasePositionAndOrientation(cube)

    data = {
        "joint_angles": joint_angles,
        "link_positions": link_positions,
        "cube_position": list(cube_position),
        "timestamp": time.time()
    }

    temp_path = SCHEMATIC_DATA_PATH + ".tmp"

    with open(temp_path, "w") as file:
        json.dump(data, file)

    os.replace(temp_path, SCHEMATIC_DATA_PATH)


# ==================================================
# GRIPPER CONTROL
# ==================================================

def open_gripper():

    for joint in finger_joints:
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=0.04,
            force=40
        )

    print("Gripper opened")


def close_gripper():

    for joint in finger_joints:
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=0.0,
            force=40
        )

    print("Gripper closed")


open_gripper()


# ==================================================
# RESET CUBE
# ==================================================

def reset_cube():

    p.resetBasePositionAndOrientation(
        cube,
        START_POSITION,
        [0, 0, 0, 1]
    )

    p.resetBaseVelocity(
        cube,
        [0, 0, 0],
        [0, 0, 0]
    )

    print("Cube returned to green starting marker")


# ==================================================
# RESET ROBOT
# ==================================================

def reset_robot():

    global joint_positions

    joint_positions = home_positions.copy()

    for i, joint in enumerate(arm_joints):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=joint_positions[i],
            force=100,
            maxVelocity=MAX_VELOCITY
        )

    print("Robot returning to original position")


# ==================================================
# SIDE CAMERA IMAGE
# ==================================================

def get_side_camera_image():

    width = 320
    height = 240

    view_matrix = p.computeViewMatrix(
        cameraEyePosition=[0.0, -2.0, 0.65],
        cameraTargetPosition=[0.0, 0.0, 0.05],
        cameraUpVector=[0, 0, 1]
    )

    left = -0.35
    right = 1.05
    bottom = -0.05
    top = 1.15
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

    image_data = p.getCameraImage(
        width,
        height,
        viewMatrix=view_matrix,
        projectionMatrix=projection_matrix,
        renderer=p.ER_TINY_RENDERER
    )

    side_image = np.asarray(
        image_data[2],
        dtype=np.uint8
    ).reshape((height, width, 4))[:, :, :3]

    return side_image


# ==================================================
# CAPTURE RGB, DEPTH AND SIDE IMAGES
# ==================================================

def capture_camera():

    width = 640
    height = 480

    view_matrix = p.computeViewMatrix(
        cameraEyePosition=[1.2, -1.2, 1.0],
        cameraTargetPosition=[0.5, 0.2, 0.1],
        cameraUpVector=[0, 0, 1]
    )

    projection_matrix = p.computeProjectionMatrixFOV(
        fov=60,
        aspect=width / height,
        nearVal=0.1,
        farVal=3.0
    )

    image_data = p.getCameraImage(
        width,
        height,
        viewMatrix=view_matrix,
        projectionMatrix=projection_matrix,
        renderer=p.ER_BULLET_HARDWARE_OPENGL
    )

    rgb = np.asarray(
        image_data[2],
        dtype=np.uint8
    ).reshape((height, width, 4))[:, :, :3]

    depth = np.asarray(
        image_data[3],
        dtype=np.float32
    ).reshape((height, width))

    Image.fromarray(rgb, mode="RGB").save(RGB_PATH)

    depth_normalized = (
        (depth - depth.min()) /
        (depth.max() - depth.min() + 1e-8) * 255
    ).astype(np.uint8)

    Image.fromarray(
        depth_normalized,
        mode="L"
    ).save(DEPTH_PATH)

    side_image = get_side_camera_image()

    Image.fromarray(
        side_image,
        mode="RGB"
    ).save(SIDE_PATH)

    print("Camera images saved:")
    print(RGB_PATH)
    print(DEPTH_PATH)
    print(SIDE_PATH)


# ==================================================
# MANUAL JOINT CONTROLS
# ==================================================

controls = {
    ord("q"): (0, 1),
    ord("a"): (0, -1),

    ord("i"): (1, 1),
    ord("k"): (1, -1),

    ord("e"): (2, 1),
    ord("d"): (2, -1),

    ord("r"): (3, 1),
    ord("f"): (3, -1),

    ord("t"): (4, 1),
    ord("b"): (4, -1),

    ord("y"): (5, 1),
    ord("h"): (5, -1),

    ord("u"): (6, 1),
    ord("j"): (6, -1)
}


def move_joint(joint_index, direction):

    joint_positions[joint_index] += direction * STEP_SIZE

    p.setJointMotorControl2(
        robot,
        arm_joints[joint_index],
        p.POSITION_CONTROL,
        targetPosition=joint_positions[joint_index],
        force=100,
        maxVelocity=MAX_VELOCITY
    )


# ==================================================
# CONVEYOR ANIMATION
# ==================================================

belt_offset = 0.0


def update_conveyor():

    global belt_offset

    belt_offset += 0.002

    if belt_offset > 0.09:
        belt_offset = 0

    for i, marker_id in enumerate(belt_markers):

        x = (
            CONVEYOR_CENTER[0]
            - 0.50
            + i * 0.09
            + belt_offset
        )

        if x > CONVEYOR_CENTER[0] + 0.50:
            x -= 1.0

        p.resetBasePositionAndOrientation(
            marker_id,
            [
                x,
                CONVEYOR_CENTER[1],
                CONVEYOR_CENTER[2] + 0.027
            ],
            [0, 0, 0, 1]
        )


# ==================================================
# MOVE CUBE ON CONVEYOR
# ==================================================

def move_cube_on_belt():

    position, _ = p.getBasePositionAndOrientation(cube)

    x, y, z = position

    belt_left = CONVEYOR_CENTER[0] - CONVEYOR_HALF_SIZE[0]
    belt_right = CONVEYOR_CENTER[0] + CONVEYOR_HALF_SIZE[0]

    belt_front = CONVEYOR_CENTER[1] - CONVEYOR_HALF_SIZE[1]
    belt_back = CONVEYOR_CENTER[1] + CONVEYOR_HALF_SIZE[1]

    on_belt = (
        belt_left < x < belt_right
        and belt_front < y < belt_back
        and CONVEYOR_CENTER[2] < z < CONVEYOR_CENTER[2] + 0.12
    )

    if on_belt:
        p.applyExternalForce(
            cube,
            -1,
            [0.8, 0, 0],
            position,
            p.WORLD_FRAME
        )


# ==================================================
# RETURN CUBE AT CONVEYOR END
# ==================================================

def check_conveyor_end():

    position, _ = p.getBasePositionAndOrientation(cube)

    x, y, z = position

    belt_right = CONVEYOR_CENTER[0] + CONVEYOR_HALF_SIZE[0]

    inside_belt_width = (
        CONVEYOR_CENTER[1] - CONVEYOR_HALF_SIZE[1]
        < y <
        CONVEYOR_CENTER[1] + CONVEYOR_HALF_SIZE[1]
    )

    if (
        x >= belt_right - 0.03
        and inside_belt_width
        and z < CONVEYOR_CENTER[2] + 0.12
    ):
        reset_cube()


# ==================================================
# RESET CUBE IF IT FALLS
# ==================================================

def check_cube_position():

    position, _ = p.getBasePositionAndOrientation(cube)

    if position[2] < -0.05:
        reset_cube()


# ==================================================
# KEYBOARD INSTRUCTIONS
# ==================================================

print("\n===================================")
print("          TELEOPLAB")
print("===================================")
print("Q/A  - Joint 1")
print("I/K  - Joint 2")
print("E/D  - Joint 3")
print("R/F  - Joint 4")
print("T/B  - Joint 5")
print("Y/H  - Joint 6")
print("U/J  - Joint 7")
print("P    - Close gripper")
print("O    - Open gripper")
print("N    - Reset robot")
print("X    - Reset cube")
print("C    - Capture RGB, depth and side images")
print("ESC  - Exit")
print("===================================\n")


# ==================================================
# MAIN SIMULATION LOOP
# ==================================================

try:

    last_data_update = 0.0

    while p.isConnected():

        keys = p.getKeyboardEvents()

        for key, movement in controls.items():

            if key in keys and keys[key] & p.KEY_WAS_TRIGGERED:
                move_joint(movement[0], movement[1])

        if ord("p") in keys and keys[ord("p")] & p.KEY_WAS_TRIGGERED:
            close_gripper()

        if ord("o") in keys and keys[ord("o")] & p.KEY_WAS_TRIGGERED:
            open_gripper()

        if ord("x") in keys and keys[ord("x")] & p.KEY_WAS_TRIGGERED:
            reset_cube()

        if ord("n") in keys and keys[ord("n")] & p.KEY_WAS_TRIGGERED:
            reset_robot()

        if ord("c") in keys and keys[ord("c")] & p.KEY_WAS_TRIGGERED:
            capture_camera()

        if 27 in keys and keys[27] & p.KEY_WAS_TRIGGERED:
            break

        if not p.isConnected():
            break

        update_conveyor()
        move_cube_on_belt()
        check_conveyor_end()
        check_cube_position()

        p.stepSimulation()

        # Save live data 10 times per second
        if time.time() - last_data_update >= 0.1:
            save_live_robot_data()
            last_data_update = time.time()

        time.sleep(TIME_STEP)


except p.error as error:

    print("PyBullet stopped:", error)

finally:

    if p.isConnected():
        p.disconnect()

    print("TeleOpLab simulation closed.")
