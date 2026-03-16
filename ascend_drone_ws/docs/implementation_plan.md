# ASCEND UAV Exploration System Implementation Plan

This document outlines the software architecture and implementation steps for the ASCEND autonomous UAV exploration system. 

## User Review Required

> [!IMPORTANT]
> The ROS2 workspace will be generated in `c:\Users\Naman Rajput\Desktop\Garuda\ascend_drone_ws`. Keep in mind that ROS2 Humble packages require Ubuntu 22.04 or WSL2 for native compilation, although the source code can be authored on Windows. Please confirm if you want me to write the files directly to this directory!

## Proposed Changes

### System Architecture Documents
We will create Mermaid diagrams for the System Architecture and ROS2 Topic Graph.
#### [NEW] `architecture.md`
#### [NEW] `ros2_topic_graph.md`

### ROS2 Workspace
We will create the directory structure and `CMakeLists.txt` / `package.xml` for all required packages in `c:\Users\Naman Rajput\Desktop\Garuda\ascend_drone_ws\src\`. Since this is Windows, we'll create the source files, but you'll need to transfer them to Ubuntu/WSL for `colcon build`.

### Core Navigation System (C++)
#### [NEW] `ascend_drone_ws\src\pose_fusion_pkg\src\pose_fusion_node.cpp` (EKF Fusion)
#### [NEW] `ascend_drone_ws\src\flight_interface_pkg\src\flight_interface_node.cpp` (MAVROS interface)

### Perception & Mission (Python)
#### [NEW] `ascend_drone_ws\src\feature_detection_pkg\feature_detection_pkg\feature_detection_node.py`
#### [NEW] `ascend_drone_ws\src\mission_manager_pkg\mission_manager_pkg\mission_manager_node.py`

### Base Station 
#### [NEW] `ascend_drone_ws\src\base_station_pkg\base_station_pkg\server_node.py`

### Documentation
#### [NEW] `jetson_installation_guide.md`
#### [NEW] `gazebo_simulation_setup.md`

## Verification Plan

### Manual Verification
- Review the generated ROS2 nodes for architectural compliance.
- Confirm the Python/C++ language split is respected.
- Ensure the state machine correctly handles the specified emergency triggers.
