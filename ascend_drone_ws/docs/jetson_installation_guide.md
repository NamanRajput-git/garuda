# ASCEND UAV - Jetson Orin Nano Installation Guide

This guide details the steps to set up the NVIDIA Jetson Orin Nano for the ASCEND autonomous UAV system.

## 1. Operating System
The Orin Nano must run Ubuntu 22.04. Flash the SD card using the NVIDIA SDK Manager or the official JetPack 6.0+ SD Card image.

## 2. ROS2 Humble Installation
Install ROS2 Humble:
```bash
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

sudo apt install software-properties-common
sudo add-apt-repository universe

sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

sudo apt update
sudo apt install ros-humble-desktop
sudo apt install python3-colcon-common-extensions
```

## 3. RealSense Setup
Install the librealsense2 SDK and the ROS2 wrapper for the D435i:
```bash
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-key F6E65AC044F831AC80A06380C8B3A55A6F3EFCDE || sudo apt-key adv --keyserver hkp://keyserver.ubuntu.com:80 --recv-key F6E65AC044F831AC80A06380C8B3A55A6F3EFCDE
sudo add-apt-repository "deb https://librealsense.intel.com/Debian/apt-repo $(lsb_release -cs) main" -u
sudo apt install librealsense2-dkms librealsense2-utils librealsense2-dev librealsense2-dbg
sudo apt install ros-humble-realsense2-camera
```

## 4. MAVROS Setup
Install MAVROS for communicating with the Pixhawk:
```bash
sudo apt install ros-humble-mavros ros-humble-mavros-extras
# Install GeographicLib datasets
wget -O - https://raw.githubusercontent.com/mavlink/mavros/master/mavros/scripts/install_geographiclib_datasets.sh | sudo bash
```

## 5. ASCEND Workspace Build
Clone the workspace and build:
```bash
cd ~/ascend_drone_ws
colcon build --symlink-install
```

## 6. Real-Time Configuration
To prevent the OS from pre-empting the EKF Fusion Node and Flight Interface Node, set the CPU governor to performance:
```bash
sudo nvpmodel -m 0  # MAXN mode
sudo jetson_clocks  # Maximize clock speeds
```
