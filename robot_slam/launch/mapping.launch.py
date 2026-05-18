import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_dir = get_package_share_directory('robot_slam')
    
    ekf_config_path = os.path.join(pkg_dir, 'config', 'ekf.yaml')
    slam_config_path = os.path.join(pkg_dir, 'config', 'mapper_params_online_async.yaml')
    rviz_config_path = os.path.join(pkg_dir, 'rviz', 'mapping.rviz') # Cần lưu file cấu hình rviz trước

    # Node Robot Localization (EKF)
    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[ekf_config_path]
    )

    # Node SLAM Toolbox
    slam_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[slam_config_path]
    )

    # Node RViz2
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_path],
        output='screen'
    )

    return LaunchDescription([
        ekf_node,
        slam_node,
        rviz_node
    ])