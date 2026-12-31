
import os
import pybullet as p
import pybullet_data
import numpy as np
import open3d as o3d

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OUTPUT_DIR = os.path.join(
    PROJECT_DIR, "data", "pointclouds"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# --------------------------------------------------
# 2. START SIMULATION
# --------------------------------------------------

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.loadURDF("plane.urdf")

robot_id = p.loadURDF(
    "franka_panda/panda.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

p.loadURDF(
    "cube_small.urdf",
    basePosition=[0.55, 0, 0.03]
)

print("Robot environment loaded!")

# --------------------------------------------------
# 3. CAMERA SETTINGS
# --------------------------------------------------

width = 640
height = 480
near = 0.1
far = 10.0
fov = 60.0

view_matrix = p.computeViewMatrix(
    cameraEyePosition=[1.5, 1.5, 1.2],
    cameraTargetPosition=[0.4, 0, 0.3],
    cameraUpVector=[0, 0, 1]
)

projection_matrix = p.computeProjectionMatrixFOV(
    fov=fov,
    aspect=width / height,
    nearVal=near,
    farVal=far
)

# --------------------------------------------------
# 4. CAPTURE RGB AND DEPTH
# --------------------------------------------------

images = p.getCameraImage(
    width,
    height,
    viewMatrix=view_matrix,
    projectionMatrix=projection_matrix
)

rgb = np.array(
    images[2], dtype=np.uint8
).reshape(height, width, 4)[:, :, :3]

depth_buffer = np.array(
    images[3], dtype=np.float32
).reshape(height, width)

depth = far * near / (
    far - (far - near) * depth_buffer
)

print("RGB and depth captured!")

# --------------------------------------------------
# 5. CONVERT PIXELS INTO 3D POINTS
# --------------------------------------------------

fx = width / (2 * np.tan(np.radians(fov / 2)))
fy = fx

cx = width / 2
cy = height / 2

u, v = np.meshgrid(
    np.arange(width),
    np.arange(height)
)

z = depth

x = (u - cx) * z / fx
y = -(v - cy) * z / fy

points = np.stack(
    (x, y, z),
    axis=-1
).reshape(-1, 3)

colors = rgb.reshape(-1, 3) / 255.0

valid = (
    np.isfinite(points).all(axis=1)
    & (points[:, 2] > near)
    & (points[:, 2] < far)
)

points = points[valid]
colors = colors[valid]

# --------------------------------------------------
# 6. CREATE COLORED POINT CLOUD
# --------------------------------------------------

point_cloud = o3d.geometry.PointCloud()

point_cloud.points = o3d.utility.Vector3dVector(points)
point_cloud.colors = o3d.utility.Vector3dVector(colors)

output_path = os.path.join(
    OUTPUT_DIR, "robot_pointcloud_colored.ply"
)

o3d.io.write_point_cloud(
    output_path,
    point_cloud
)

print("Colored point cloud saved:", output_path)
print("Number of points:", len(points))

# --------------------------------------------------
# 7. VISUALIZE POINT CLOUD
# --------------------------------------------------

visualizer = o3d.visualization.Visualizer()

visualizer.create_window(
    window_name="TeleOpLab - Colored Point Cloud",
    width=1024,
    height=768
)

visualizer.add_geometry(point_cloud)

visualizer.get_render_option().point_size = 2.0

visualizer.run()
visualizer.destroy_window()

# --------------------------------------------------
# 8. CLOSE SIMULATION
# --------------------------------------------------

p.disconnect()

print("Point cloud generation complete!")
