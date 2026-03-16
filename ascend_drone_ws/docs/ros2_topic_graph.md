# ROS2 Topic Graph

```mermaid
graph LR
    %% Sensing Nodes
    sens_cam[realsense_driver]
    sens_down[downward_cam_driver]
    
    %% Perception / Nav Nodes
    vio[vio_node]
    oflow[optical_flow_node]
    fusion[pose_fusion_node]
    map[mapping_node]
    obs[obstacle_avoidance_node]
    feat[feature_detection_node]
    
    %% Control / Mission Nodes
    mngr[mission_manager_node]
    failsafe[failsafe_monitor_node]
    dock_ctrl[docking_controller_node]
    flight_idx[flight_interface_node]
    
    %% Base Station Nodes
    base_mngr[base_station_mngr]

    %% Topics
    sens_cam -- /camera/color/image_raw --> vio
    sens_cam -- /camera/color/image_raw --> feat
    sens_cam -- /camera/aligned_depth_to_color/image_raw --> obs
    sens_cam -- /camera/aligned_depth_to_color/image_raw --> map
    
    sens_down -- /downward_cam/image_raw --> oflow
    
    vio -- /vio/pose --> fusion
    oflow -- /optical_flow/velocity --> fusion
    
    fusion -- /mavros/vision_pose/pose --> flight_idx
    obs -- /cmd_vel_avoidance --> flight_idx
    mngr -- /cmd_vel_mission --> flight_idx
    
    feat -- /feature_logs --> base_mngr
    failsafe -- /emergency_override --> flight_idx
    dock_ctrl -- /cmd_vel_docking --> flight_idx
    
    mngr -- /mission_state --> base_mngr
```
