# TeleOpLab — Robotic Teleoperation, Perception & Data Labeling

TeleOpLab is a Python-based robotics simulation and data collection project developed using PyBullet. It simulates a Franka Panda robotic arm and explores key concepts in robotic teleoperation, RGB-D perception, point cloud processing, object annotation, and dataset quality validation.

**Project type:** Robotics simulation and educational portfolio project  
**Language:** Python  
**Simulation:** PyBullet

## Project Overview

The project provides a simulated robotic environment where users can control a seven-joint robotic arm, operate its gripper, interact with a simulated conveyor and cube, capture camera data, and process perception datasets.

The goal is to demonstrate a practical workflow combining robot control, simulated sensor data, and data labeling.

## Features

### 1. Robot Simulation
- Franka Panda robotic arm.
- PyBullet physics simulation.
- Seven controllable arm joints.
- Simulated gripper.

### 2. Keyboard Teleoperation

| Key | Action |
|---|---|
| Q / A | Joint 1 |
| I / K | Joint 2 |
| E / D | Joint 3 |
| R / F | Joint 4 |
| T / B | Joint 5 |
| Y / H | Joint 6 |
| U / J | Joint 7 |
| O | Open gripper |
| P | Close gripper |
| N | Reset robot |
| X | Reset cube |
| C | Capture camera images |
| ESC | Exit simulation |

### 3. RGB-D Camera Capture
- RGB image capture.
- Depth image capture.
- 640 × 480 image resolution.
- Saved camera images for later processing.

### 4. Robot Data
- Joint-position information.
- Timestamped live robot-position data.
- JSON and CSV project data files.

### 5. 3D Point Cloud Processing
- Point cloud generation from simulated depth data.
- RGB-colored point cloud output.
- Open3D visualization.
- PLY file export.

*Note: The current point cloud is an approximate reconstruction from simulated camera data, not a calibrated metric reconstruction.*

### 6. Object Annotation
- Manual bounding-box annotation.
- Object labels.
- JSON annotation export.

### 7. Dataset Quality Validation
- Annotation field validation.
- Bounding-box boundary checks.
- Valid and invalid annotation counts.
- JSON quality report generation.

## Technologies Used

- Python 3.11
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
├── Reports/
│   ├── quality_report.json
│   └── joint_movement.png
│
├── Scripts/
│   ├── robot_test.py
│   ├── generate_pointcloud.py
│   ├── annotate_objects.py
│   ├── check_dataset.py
│   ├── visualize_data.py
│   ├── camera_worker.py
│   └── side_camera_viewer.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```powershell
git clone https://github.com/abdulsammmir56-cloud/TeleOpLab.git
cd TeleOpLab
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

## How to Run

Start the robot simulation:

```powershell
python Scripts/robot_test.py
```

Generate a 3D point cloud:

```powershell
python Scripts/generate_pointcloud.py
```

Annotate objects:

```powershell
python Scripts/annotate_objects.py
```

Validate the dataset:

```powershell
python Scripts/check_dataset.py
```

Visualize robot joint movements:

```powershell
python Scripts/visualize_data.py
```

## Example Results
### PyBullet Robot Simulation

![TeleOpLab Robot Simulation](data/images/robot_simulation.png)
### Object Annotation Example

![Annotated Robot Camera Image](data/images/robot_annotated.png)
### Dataset Quality Validation
### Project Demonstration

[Watch or download the TeleOpLab Demo Video](data/TeleOpLab_Demo.mp4)
The annotation quality checker successfully validated the project dataset.

| Metric | Result |
|---|---:|
| Image resolution | 640 × 480 |
| Total annotations | 1 |
| Valid annotations | 1 |
| Invalid annotations | 0 |
| Validation status | PASSED |
The project includes generated outputs such as:

- Simulated robot camera images.
- Depth images.
- Annotated object images.
- JSON annotation data.
- Colored 3D point cloud.
- Dataset quality report.
- Robot joint movement visualization.

## Skills Demonstrated

- Robotic simulation.
- Keyboard-based teleoperation.
- Joint-space control.
- RGB-D camera data processing.
- 3D point cloud generation.
- Computer vision.
- Object annotation.
- Dataset quality assurance.
- Python programming.
- Data visualization.

## Future Improvements

- Cartesian end-effector control using inverse kinematics.
- Automated object detection.
- Improved camera calibration and point cloud reconstruction.
- Synchronized RGB-D and robot-state recording.
- More advanced dataset validation.
- ROS 2 integration.

## Project Status

The core simulation, keyboard teleoperation, gripper control, camera capture, point cloud generation, object annotation, and dataset quality validation have been implemented and tested in simulation.

This is a simulation-based educational project. It does not control physical robot hardware.
