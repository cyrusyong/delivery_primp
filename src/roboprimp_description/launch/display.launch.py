import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    urdf_path = os.path.join(
        get_package_share_directory('roboprimp_description'), 'urdf', 'roboprimp.urdf.xacro')
    rviz_config = os.path.join(get_package_share_directory('roboprimp_description'), 'rviz', 'display.rviz')
    robot_description = xacro.process_file(urdf_path).toxml()

    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': robot_description}]),
        Node(package='rviz2', executable='rviz2', arguments=['-d', rviz_config]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
    ])