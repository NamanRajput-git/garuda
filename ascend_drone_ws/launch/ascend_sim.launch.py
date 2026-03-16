import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess

def generate_launch_description():
    return LaunchDescription([
        # Run PX4 SITL
        ExecuteProcess(
            cmd=['make', 'px4_sitl', 'gazebo'],
            cwd='/home/user/PX4-Autopilot', # Update path to PX4
            output='screen'
        ),
        
        # MAVROS
        Node(
            package='mavros',
            executable='mavros_node',
            name='mavros',
            output='screen',
            parameters=[{'fcu_url': 'udp://:14540@127.0.0.1:14557'}]
        ),
        
        # EKF Pose Fusion
        Node(
            package='pose_fusion_pkg',
            executable='pose_fusion_node',
            name='pose_fusion_node',
            output='screen'
        ),
        
        # Mission Manager
        Node(
            package='mission_manager_pkg',
            executable='mission_manager_node',
            name='mission_manager',
            output='screen'
        ),
        
        # Base Station
        Node(
            package='base_station_pkg',
            executable='server_node',
            name='base_station',
            output='screen'
        )
    ])
