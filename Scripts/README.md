
# TeleOpLab
### Robotic Teleoperation, Perception & Data Labeling Platform

TeleOpLab is a Python-based robotics simulation and data collection project built using PyBullet.

The project simulates a Franka Panda robotic arm and provides keyboard-based teleoperation, RGB-D camera capture, robot state recording, 3D point cloud generation, object annotation, and dataset quality validation.

## Project Objectives

- Simulate a robotic manipulator in a physics environment.
- Implement keyboard-based robot teleoperation.
- Capture RGB and depth camera data.
- Record robot joint states during operation.
- Generate 3D point clouds from depth images.
- Annotate objects using bounding boxes.
- Validate annotation quality.

## Features

### 1. Robot Simulation
- Franka Panda robotic arm.
- PyBullet physics simulation.
- Seven-joint control.

### 2. Keyboard Teleoperation

| Key | Robot Joint |
|---|---|
| Q / A | Joint 1 |
| W / S | Joint 2 |
| E / D | Joint 3 |
| R / F | Joint 4 |
| T / G | Joint 5 |
| Y / H | Joint 6 |
| U / J | Joint 7 |

### 3. RGB-D Camera Capture
- RGB image capture.
- Depth image capture.
- 640 × 480 image resolution.

### 4. Robot Data Collection
- Timestamped joint positions.
- CSV-based data storage.
- Seven joint measurements.

### 5. 3D Point Cloud Generation
- Depth-to-3D conversion.
- RGB-colored point clouds.
- Open3D visualization.
- PLY file export.

### 6. Object Annotation
- Manual bounding box annotation.
- Object labels.
- JSON annotation export.

### 7. Dataset Quality Validation
- Annotation field validation.
- Bounding box boundary checks.
- Quality report generation.

## Technologies Used

- Python
- PyBullet
- NumPy
- Pillow
- OpenCV
- Open3D
- Pandas
- Matplotlib

## Project Structure

```text
TeleOpLab/
│
├── data/
│   ├── images/
│   ├── depth/
│   ├── annotations/
│   ├── pointclouds/
│   └── robot_data.csv
│
├── scripts/
│   ├── robot_test.py
│   ├── generate_pointcloud.py
│   ├── annotate_objects.py
│   ├── check_dataset.py
│   └── visualize_data.py
│
├── reports/
│   ├── quality_report.json
│   └── joint_movement.png
│
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TeleOpLab
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install pybullet numpy pillow open3d opencv-python pandas matplotlib
```

## How to Run

Start the robot simulation:

```bash
python scripts/robot_test.py
```

Generate a 3D point cloud:

```bash
python scripts/generate_pointcloud.py
```

Annotate objects:

```bash
python scripts/annotate_objects.py
```

Validate the dataset:

```bash
python scripts/check_dataset.py
```

Visualize robot joint movements:

```bash
python scripts/visualize_data.py
```

## Skills Demonstrated

- Robotic simulation
- Robot teleoperation
- Joint-space control
- RGB-D perception
- 3D point cloud processing
- Computer vision
- Object annotation
- Dataset quality assurance
- Python programming
- Data visualization

## Future Improvements

- Cartesian end-effector control using inverse kinematics.
- Automated object detection.
- Synchronized RGB-D and robot-state recording.
- More advanced dataset validation.
- ROS 2 integration.

## Project Status

Core simulation, teleoperation, image capture, point cloud generation, annotation, and dataset validation implemented.

This is a simulation-based educational project and does not control physical robot hardware.
