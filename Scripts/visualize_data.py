
import os
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSV_PATH = os.path.join(
    PROJECT_DIR, "data", "robot_data.csv"
)

REPORT_DIR = os.path.join(
    PROJECT_DIR, "reports"
)

os.makedirs(REPORT_DIR, exist_ok=True)

OUTPUT_PATH = os.path.join(
    REPORT_DIR, "joint_movement.png"
)

# --------------------------------------------------
# 2. LOAD ROBOT DATA
# --------------------------------------------------

if not os.path.exists(CSV_PATH):
    print("ERROR: Robot CSV file not found!")
    raise SystemExit

data = pd.read_csv(CSV_PATH)

if data.empty:
    print("ERROR: CSV file contains no data!")
    raise SystemExit

print("Robot data loaded successfully!")
print("Total recorded samples:", len(data))

# --------------------------------------------------
# 3. CALCULATE ELAPSED TIME
# --------------------------------------------------

data["elapsed_time"] = (
    data["timestamp"] - data["timestamp"].iloc[0]
)

# --------------------------------------------------
# 4. PLOT SEVEN ROBOT JOINTS
# --------------------------------------------------

plt.figure(figsize=(12, 6))

for i in range(1, 8):

    column = f"joint_{i}"

    plt.plot(
        data["elapsed_time"],
        data[column],
        label=f"Joint {i}"
    )

plt.title("TeleOpLab - Robot Joint Movement")
plt.xlabel("Time (seconds)")
plt.ylabel("Joint Angle (radians)")

plt.legend()
plt.grid(True)

plt.tight_layout()

# --------------------------------------------------
# 5. SAVE GRAPH
# --------------------------------------------------

plt.savefig(
    OUTPUT_PATH,
    dpi=150
)

print("Joint movement graph saved:", OUTPUT_PATH)

plt.show()
