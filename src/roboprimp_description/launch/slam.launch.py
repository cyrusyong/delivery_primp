import os
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    package = get_package_share_directory('roboprimp_description')
    slam_rviz_config = os.path.join(package, 'rviz', 'slam.rviz')

    slam = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('slam_toolbox'), 'launch', 'online_async_launch.py')),
        launch_arguments={'slam_params_file': os.path.join(package, 'config', 'slam_config.yaml'),
                          'use_sim_time': 'true'}.items()
        )

    slam_rviz2 = Node(
        package='rviz2',
        executable='rviz2',
        output='screen',
        arguments=['-d', slam_rviz_config],
        parameters=[{'use_sim_time': True}]
    )

    teleop_keyboard = Node(package='teleop_twist_keyboard', executable='teleop_twist_keyboard',
                           parameters=[{'stamped': True}], prefix='xterm -e', output='screen')

    return LaunchDescription([slam, slam_rviz2, teleop_keyboard])