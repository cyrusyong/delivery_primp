# RoboPrimp

An autonomous indoor delivery robot built on **ROS 2 Lyrical**. The simulated robot drives in Gazebo, builds maps with `slam_toolbox`, and navigates autonomously with Nav2. A physical build is in progress.

[![Nav2 autonomous drive in simulation](docs/nav2_autonomous_drive.gif)](docs/nav2_autonomous_drive.mp4)

[Full-quality video (MP4)](docs/nav2_autonomous_drive.mp4)

## Demos

| URDF model in RViz | Simulated lidar in Gazebo |
| :---: | :---: |
| ![URDF in RViz](docs/rviz_urdf.gif) | ![Gazebo lidar](docs/gazebo_lidar.gif) |
| **Lidar scan in RViz** | **Teleop driving while SLAM maps the room** |
| ![Lidar in RViz](docs/rviz_lidar.gif) | ![Teleop SLAM mapping](docs/teleop_slam_mapping.gif) |

## Status

Simulation is working end to end:

- [x] Robot model (URDF/xacro) with differential drive, lidar and IMU, spawned in a custom Gazebo world
- [x] ROS-Gazebo bridge for `/cmd_vel`, `/odom`, `/imu`, `/scan`, `/tf` and `/joint_states`
- [x] Keyboard teleop
- [x] Mapping with `slam_toolbox` (saved map in `src/roboprimp_description/maps/`)
- [x] Autonomous navigation to goals with Nav2 on the saved map
- [x] Robot status messages and services (`roboprimp` package)
- [ ] Real hardware (in progress): Raspberry Pi 3B+, Nucleo-F446RE running micro-ROS, N20 encoder motors, RPLIDAR C1 planned

## Packages

| Package | Contents |
| --- | --- |
| `roboprimp_description` | URDF, Gazebo world, launch files, RViz configs, SLAM and Nav2 config, saved map |
| `roboprimp` | `status_hub` and `status_monitor` nodes, `RobotStatus` message, `SetBattery`/`SetPosition`/`SetStatus` services |

## Build

Requires ROS 2 Lyrical with `ros_gz_sim`, `ros_gz_bridge`, `slam_toolbox`, `nav2_bringup`, `teleop_twist_keyboard`, `xacro`, `rviz2` and `xterm` (all listed in `package.xml`).

```bash
cd <your_workspace>
git clone https://github.com/cyrusyong/delivery_primp src/delivery_primp   # or clone into <workspace>/src
rosdep install --from-paths src --ignore-src -y
colcon build
source install/setup.bash
```

## Run

Start the simulation first (Gazebo, RViz and the bridge). Then open a second terminal, run `source <your_workspace>/install/setup.bash`, and launch one of the modes below. Run the same `source` command in every new terminal before you run `ros2` commands.

```bash
# 1. Simulation: Gazebo world, robot, bridge, RViz
ros2 launch roboprimp_description gazebo.launch.py

# 2a. Drive and build a map (SLAM + RViz + keyboard teleop in an xterm window)
ros2 launch roboprimp_description slam.launch.py

# 2b. Or navigate autonomously on the saved map (Nav2 + RViz)
ros2 launch roboprimp_description navigation.launch.py
```

In the Nav2 RViz window, set the initial pose with **2D Pose Estimate**, then pick a destination with **Nav2 Goal**.

Status demo nodes (run each in its own sourced terminal):

```bash
# terminal A
ros2 run roboprimp status_hub

# terminal B
ros2 run roboprimp status_monitor
```

## Roadmap

- Bring up the real robot: Pi 3B+ as the main computer, Nucleo-F446RE with micro-ROS for motor and encoder control
- Add the RPLIDAR C1 and reuse the SLAM and Nav2 setup on hardware
- Delivery behavior: tie the status and battery nodes into Nav2 goals

## CI

GitHub Actions checks C++ formatting with `clang-format` and builds both packages on ROS 2 Lyrical.
