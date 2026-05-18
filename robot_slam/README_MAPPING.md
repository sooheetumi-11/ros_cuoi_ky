# Hướng Dẫn Vẽ Bản Đồ Robot SLAM

Tài liệu này hướng dẫn các bước chạy quá trình vẽ bản đồ (mapping) cho robot sử dụng SLAM Toolbox.

## Yêu Cầu

- ROS 2 Humble (hoặc phiên bản tương thích)
- Gói `slam_toolbox` đã được cài đặt
- Gói `robot_localization` đã được cài đặt
- Robot sẽ chạy trong môi trường mô phỏng (Gazebo) hoặc thực tế

## Cấu Trúc Thư Mục

```
robot_slam/
├── launch/
│   └── mapping.launch.py         # File khởi chạy mapping
├── config/
│   ├── ekf.yaml                  # Cấu hình EKF (Kalman Filter)
│   └── mapper_params_online_async.yaml  # Cấu hình SLAM Toolbox
├── rviz/
│   └── mapping.rviz              # Cấu hình RViz2 để hiển thị bản đồ
├── maps/
│   └── [các file bản đồ đã lưu]  # Thư mục lưu bản đồ
└── README_MAPPING.md             
```

## Các Bước Chạy Mapping

### Bước 1: Thiết Lập Môi Trường

```bash
# Mở Terminal tại workspace robot
cd ~/robot_ws
# Source setup file
source install/setup.bash
```
### Bước 2: Khởi Động Gazebo Simulator 

Mở Terminal 1 khác:

```bash
cd ~/robot_ws
killall -9 gzserver gzclient

source install/setup.bash
export GAZEBO_MODEL_PATH=$GAZEBO_MODEL_PATH:~/robot_ws/install/robot_description/share
ros2 launch robot_description gazebo.launch.py

# Khởi động Gazebo với world mong muốn
# Vào gazebo.launch.py
# Chọn một trong các world sau:
world_file_path = os.path.join(pkg_share, 'worlds', 'hallway.world')
# Hoặc
world_file_path = os.path.join(pkg_share, 'worlds', 'office_loop.world')
# Hoặc
world_file_path = os.path.join(pkg_share, 'worlds', 'room_10x10.world')
```

### Bước 3: Khởi Động Mapping
Mở Terminal 2 và chạy lệnh:

```bash
cd ~/robot_ws
source install/setup.bash
ros2 launch robot_slam mapping.launch.py
```
Lệnh này sẽ khởi động:
- **EKF Filter Node**: Xử lý dữ liệu định vị từ odometry và IMU
- **SLAM Toolbox**: Thuật toán vẽ bản đồ
- **RViz2**: Giao diện trực quan hóa bản đồ đang được vẽ

### Bước 4: Điều Khiển Robot Di Chuyển

Mở Terminal 3 để điều khiển robot:

```bash
cd ~/robot_ws
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

### Bước 5: Lưu Bản Đồ
Sau khi vẽ xong bản đồ (hoặc bất cứ lúc nào muốn lưu):

```bash
# Mở Terminal mới
# Lưu bản đồ (thay ten_ban_do bằng tên bản đồ)
ros2 run nav2_map_server map_saver_cli -f ~/my_robot_ws/src/robot_slam/maps/ten_ban_do
```
Ví dụ:
```bash
ros2 run nav2_map_server map_saver_cli -f ~/my_robot_ws/src/robot_slam/maps/my_map
```
Bản đồ sẽ được lưu dưới dạng:
- `my_map.pgm` - Hình ảnh bản đồ
- `my_map.yaml` - Metadata của bản đồ

## Cấu Hình Chính

### File: `config/mapper_params_online_async.yaml`

Các thông số quan trọng:

| Thông Số | Giá Trị | Ý Nghĩa |
|----------|--------|---------|
| `use_sim_time` | `true` | Sử dụng thời gian mô phỏng |
| `resolution` | `0.05` | Độ phân giải bản đồ (5cm/pixel) |
| `max_laser_range` | `3.5` | Tầm quét laser tối đa (3.5m) |
| `do_loop_closing` | `true` | Bật phát hiện vòng lặp |
| `mode` | `mapping` | Chế độ hoạt động (mapping hoặc localization) |

## Khắc Phục Sự Cố

### 1. "Cannot transform" error
**Nguyên nhân**: Vấn đề về frame transforms hoặc time sync
**Giải pháp**:
- Kiểm tra ROS 2 clock: `ros2 topic echo /clock`
- Đảm bảo Gazebo đang chạy trước khi khởi động SLAM

### 2. Bản đồ không cập nhật
**Nguyên nhân**: Robot không di chuyển hoặc cảm biến không hoạt động
**Giải pháp**:
- Kiểm tra topic `/scan`: `ros2 topic echo /scan`
- Đảm bảo robot di chuyển: `ros2 topic echo /odom`

### 3. RViz không hiển thị bản đồ
**Nguyên nhân**: Lỗi cấu hình RViz
**Giải pháp**:
- Thêm "Map" layer trong RViz: Add → Map
- Đặt Topic là `/map`

## Các Lệnh Hữu Ích

```bash
# Xem các topic đang hoạt động
ros2 topic list

# Xem thông tin chi tiết topic /map
ros2 topic info /map

# Xem dữ liệu từ LiDAR
ros2 topic echo /scan

# Xem odometry
ros2 topic echo /odom

# Liệt kê các service SLAM Toolbox
ros2 service list | grep slam

# Xem log
ros2 topic echo /rosout
```

## Xem Bản Đồ Đã Lưu

Các bản đồ được lưu trong thư mục `robot_slam/maps/`:
```bash
# Danh sách các bản đồ
ls -la ~/robot_ws/src/robot_slam/maps/
# Xem hình ảnh bản đồ
eog office_loop.pgm  # Eye of GNOME image viewer
# Hoặc
display office_loop.pgm  # ImageMagick
```

## Ghi Chú Quan Trọng

1. **Thời gian thực**: Mapping chất lượng cao cần thời gian đủ. Quét ít nhất 2-3 lần qua mỗi khu vực để bắt được chi tiết tốt.

2. **Loop Closure**: Khi robot quay trở lại nơi đã đi, SLAM sẽ phát hiện và sửa chữa sai lệch tích lũy.

3. **Công suất tính toán**: SLAM Toolbox có thể tốn CPU, đặc biệt với các bản đồ lớn.

4. **Resolution**: Độ phân giải thấp (0.05m) = bản đồ chi tiết hơn nhưng tốn bộ nhớ hơn.

## Tham Khảo

- [SLAM Toolbox Documentation](https://github.com/StanleyInnovation/slam_toolbox)
- [ROS 2 Navigation](https://navigation.ros.org/)
- [ROS 2 Documentation](https://docs.ros.org/)

---

**Cập nhật lần cuối**: 18/05/2026
