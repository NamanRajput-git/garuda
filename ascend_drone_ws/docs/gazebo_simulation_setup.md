# ASCEND UAV - Gazebo Simulation Setup

To test the ASCEND software stack without hardware, we use Gazebo and PX4 SITL (Software In The Loop).

## 1. Prerequisites
Ensure you have ROS2 Humble and Gazebo Harmonic installed on Ubuntu 22.04.

## 2. Install PX4-Autopilot
```bash
git clone https://github.com/PX4/PX4-Autopilot.git --recursive
bash ./PX4-Autopilot/Tools/setup/ubuntu.sh
cd PX4-Autopilot
make px4_sitl gazebo
```
*Note: Make sure to select the IRIS quadcopter model with depth camera.*

## 3. Launching the Simulation
We have provided a preliminary launch file `ascend_sim.launch.py`.
1. Source your ROS2 workspace:
```bash
cd ~/ascend_drone_ws
source install/setup.bash
```
2. Run the launch file:
```bash
ros2 launch src/ascend_drone_ws/launch/ascend_sim.launch.py
```

## 4. Validating the Stack
- Open QGroundControl to verify MAVLink connection.
- Check the terminal outputs to ensure `pose_fusion_node` and `mission_manager` have started successfully.
- You can manually trigger base station events by publishing to `/base_station/mission_reset`:
```bash
ros2 topic pub /base_station/mission_reset std_msgs/msg/String "{data: 'RESET'}" -1
```
