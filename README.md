# ASCEND UAV Exploration System

![ASCEND System](https://img.shields.io/badge/Status-Development-blue)
![ROS2](https://img.shields.io/badge/ROS2-Humble-22314E?logo=ros)
![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04-E95420?logo=ubuntu)
![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python)
![C++](https://img.shields.io/badge/C++-17-00599C?logo=c%2B%2B)

This repository contains the software architecture and implementation for **ASCEND**, a fully autonomous UAV exploration system designed for GPS-denied indoor environments. The system implements a complete aerial mission loop including navigation, perception, mission management, and base station communication.

## System Architecture

The software stack follows a highly decoupled design pattern separating Navigation, Perception, and Mission logic to ensure predictable behaviour in GPS-denied environments:

- **Core Navigation (C++)**: Utilizes Visual-Inertial Odometry (ORB-SLAM3) and Optical Flow combined via an Extended Kalman Filter (EKF) to provide stable 20Hz pose estimates without GPS.
- **Perception Layer (Python)**: Identifies geological features using an ORB + FLANN descriptor matching pipeline. 
- **Mission Manager (Python)**: An asynchronous state machine handling the full flight sequence: `TAKEOFF` $\rightarrow$ `EXPLORATION` $\rightarrow$ `DETECTION/LOGGING` $\rightarrow$ `RETURN` $\rightarrow$ `DOCKING`.
- **Base Station Interface (Python)**: A separate node representing a remote ground station handling telemetry logging, feature validation, and emergency mission resets over WiFi.

## Repository Structure

The `ascend_drone_ws` is a standard ROS2 `colcon` workspace containing the following packages:

- `base_station_pkg`: Ground station telemetry and mission control node.
- `feature_detection_pkg`: Image processing pipeline for detecting and logging targets.
- `mission_manager_pkg`: State machine defining the autonomous flight behaviour.
- `optical_flow_pkg`: C++ wrapper for downward camera optical flow velocity estimation.
- `pose_fusion_pkg`: C++ Extended Kalman Filter fusing VIO and Optical Flow.
- `vio_navigation_pkg`: C++ wrapper for ORB-SLAM3 pose estimation.
- `docs/`: Contains core architectural documentation, setup guides, and walkthroughs.

## Installation & Usage

Please refer to the documentation residing in the `/ascend_drone_ws/docs/` directory or the provided Markdown files:
- **`jetson_installation_guide.md`**: Guide for installing dependencies and building on the Jetson Orin Nano hardware.
- **`gazebo_simulation_setup.md`**: Instructions for running the ASCEND stack in a simulated Gazebo + PX4-SITL environment.
- **`architecture.md` / `ros2_topic_graph.md`**: Detailed architectural diagrams and data-flow representations.

## License

This project is licensed under the Apache 2.0 License.
