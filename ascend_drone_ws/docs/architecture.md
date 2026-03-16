# ASCEND System Architecture

```mermaid
graph TD
    subgraph Sensing Layer
        realsense[Forward RealSense RGB-D]
        down_cam[Downward Camera]
        imu[IMU]
        lidar[LiDAR Altimeter]
        baro[Barometer]
    end

    subgraph Perception Layer
        feature_det[Feature Detection Node Python]
        opt_flow[Optical Flow Node C++]
        mapping[Mapping Node RTAB-Map C++]
        obs_avoid[Obstacle Avoidance C++]
    end

    subgraph Navigation and State Estimation
        vio[VIO Node ORB-SLAM3 C++]
        ekf[Pose Fusion EKF C++]
    end

    subgraph Mission Manager Layer
        mission[Mission Manager Python]
        docking[Docking Controller Python]
    end

    subgraph Flight Control Interface
        mavros[MAVROS / Flight Interface C++]
        px4[Pixhawk PX4]
    end

    subgraph Base Station Layer
        base_recv[Data Receiver]
        base_val[Feature Validation]
        base_reset[Mission Reset]
    end

    subgraph Failsafe Layer
        failsafe[Failsafe Monitor]
    end

    %% Connections
    realsense --> |RGB| vio
    realsense --> |RGB-D| mapping
    realsense --> |RGB| feature_det
    realsense --> |Depth| obs_avoid
    down_cam --> |Images| opt_flow
    imu --> |Data| vio
    imu --> |Data| ekf
    lidar --> |Altitude| ekf
    baro --> |Altitude| ekf

    vio --> |Pose| ekf
    opt_flow --> |Velocity| ekf
    ekf --> |Fused Pose| mavros
    mavros --> |vision_pose/pose| px4

    feature_det --> |Feature Log| base_recv
    mission --> |Commands| mavros
    failsafe --> |Emergency Commands| mavros
    obs_avoid --> |Local Traj. Mods| mavros
```
