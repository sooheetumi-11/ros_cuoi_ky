# ROS 2 Robot Project

Project ROS 2 mô phỏng robot sử dụng Gazebo và RViz.

## Yêu cầu hệ thống

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo
- colcon build

---

# Clone repository

```bash
git clone https://github.com/sooheetumi-11/ros_cuoi_ky.git
```

---

# Tạo workspace

```bash
mkdir -p ~/robot_ws/src
cd ~/robot_ws/src
```

---

# Copy project vào workspace

```bash
git clone https://github.com/sooheetumi-11/ros_cuoi_ky.git
```

---

# Build project

```bash
cd ~/robot_ws

source /opt/ros/humble/setup.bash

colcon build
```

---

# Source workspace

```bash
source install/setup.bash
```
---

# Run Gazebo

```bash
ros2 launch robot_description gazebo.launch.py
```
---
# Run RViz

```bash
rviz2
```

---
