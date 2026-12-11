import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import IncludeLaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    package = get_package_share_directory('roboprimp_description')
    rviz_config = os.path.join(package, 'rviz', 'nav2.rviz')

    nav2 = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('nav2_bringup'), 'launch', 'bringup_launch.py')
    ), launch_arguments={'map': os.path.join(package, 'maps', 'primp_room.yaml'),
                         'params_file': os.path.join(package, 'config', 'nav2_config.yaml'),
                         'use_sim_time': 'true'}.items())

    nav2_rviz2 = Node(
        package='rviz2',
        executable='rviz2',
        output='screen',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': True}]
    )

    return LaunchDescription([nav2, nav2_rviz2])
