# Robot Description (ROS 2)

Dự án này chứa mô hình URDF/Xacro cho một robot di chuyển 2 bánh vi sai (differential drive) được trang bị tay máy 2 bậc tự do (2-DOF) và các cảm biến cơ bản: **LiDAR**, **IMU**, và **Encoder (Odometry)**. Dự án đã được cấu hình đầy đủ để mô phỏng trên **Gazebo** và hiển thị trên **RViz 2**.

## 1. Yêu cầu hệ thống (Prerequisites)
- Hệ điều hành: Ubuntu 22.04 (Khuyên dùng)
- ROS 2: Humble / Iron / Jazzy
- Các package ROS 2 cần thiết:
  ```bash
  sudo apt update
  sudo apt install ros-$ROS_DISTRO-gazebo-ros-pkgs \
                   ros-$ROS_DISTRO-ros2-control \
                   ros-$ROS_DISTRO-gazebo-ros2-control \
                   ros-$ROS_DISTRO-ros2-controllers \
                   ros-$ROS_DISTRO-joint-state-publisher-gui \
                   ros-$ROS_DISTRO-teleop-twist-keyboard
  ```

## 2. Hướng dẫn Build (Biên dịch)
Mở terminal, trỏ tới thư mục workspace của bạn (ở đây là `robot_ws`) và chạy lệnh build:
```bash
cd ~/robot_ws
colcon build --packages-select robot_description
```
Sau khi build xong, đừng quên source môi trường:
```bash
source install/setup.bash
```

## 3. Chạy Mô phỏng (Gazebo & RViz)

**Mở Gazebo (Mô phỏng vật lý & Cảm biến):**
Chạy lệnh sau để mở Gazebo và spawn robot:
```bash
killall -9 gzserver gzclient

source install/setup.bash
export GAZEBO_MODEL_PATH=$GAZEBO_MODEL_PATH:~/robot_ws/install/robot_description/share
ros2 launch robot_description gazebo.launch.py
```

**Mở RViz 2 (Hiển thị và kiểm tra TF/Khớp):**
Mở một tab terminal khác (nhớ `source install/setup.bash`) và chạy:
```bash
ros2 launch robot_description display.launch.py
```

## 4. Điều khiển Robot

**Di chuyển robot (2 bánh vi sai):**
Mở một tab terminal mới và chạy node điều khiển bàn phím:
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
Sử dụng các phím `i`, `,`, `j`, `l`, `k` để điều khiển hướng đi của robot.

## 5. Đọc dữ liệu Cảm biến
Bạn có thể theo dõi dữ liệu của các cảm biến bằng lệnh `ros2 topic echo`:

- **LiDAR (Laser Scan):**
  ```bash
  ros2 topic echo /scan
  ```
- **IMU:**
  ```bash
  ros2 topic echo /imu/data
  ```
- **Encoder (Odometry - Tính toán từ Diff Drive):**
  ```bash
  ros2 topic echo /odom
  ```
- **Trạng thái các khớp (Joint States):**
  ```bash
  ros2 topic echo /joint_states
  ```

---

