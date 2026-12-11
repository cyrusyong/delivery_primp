import os
import xacro
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    package = get_package_share_directory('roboprimp_description')
    urdf_path = os.path.join(package, 'urdf', 'roboprimp.urdf.xacro')
    world_path = os.path.join(package, 'worlds', 'primp_world.sdf')
    rviz_config = os.path.join(package, 'rviz', 'display.rviz')
    robot_description = xacro.process_file(urdf_path).toxml()

    robot_state_publisher = Node(
        package='robot_state_publisher', 
        executable='robot_state_publisher', 
        output='screen', 
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}])

    gz_sim = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('ros_gz_sim'),
                     'launch', 'gz_sim.launch.py')
    ), launch_arguments={'gz_args': f'-r {world_path}', 'on_exit_shutdown': 'true'}.items())

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=['-topic', 'robot_description',
                   '-name', 'roboprimp',
                   '-z', '0.2']
    )

    rviz2 = Node(
        package='rviz2',
        executable='rviz2',
        output='screen',
        arguments=['-d', rviz_config],
        parameters=[{'use_sim_time': True}]
    )

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        output='screen',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/cmd_vel@geometry_msgs/msg/TwistStamped]gz.msgs.Twist',
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
            '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model'
        ]
    )

    return LaunchDescription([robot_state_publisher, gz_sim, spawn_robot, bridge, rviz2])