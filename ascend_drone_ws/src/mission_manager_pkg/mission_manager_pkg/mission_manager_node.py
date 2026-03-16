#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from enum import Enum
import time

class MissionState(Enum):
    SYSTEM_INIT = 0
    TAKEOFF = 1
    ALTITUDE_HOLD = 2
    EXPLORATION = 3
    FEATURE_DETECTION = 4
    FEATURE_LOGGING = 5
    RETURN_TO_BASE = 6
    DOCKING = 7
    DATA_TRANSFER = 8
    CHARGING = 9
    MISSION_RESET = 10

class MissionManagerNode(Node):
    def __init__(self):
        super().__init__('mission_manager_node')

        self.state = MissionState.SYSTEM_INIT
        self.get_logger().info(f"Mission Manager Initialized. State: {self.state.name}")

        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel_mission', 10)
        self.state_pub = self.create_publisher(String, '/mission_state', 10)

        # Subscriptions
        # Subscribing to base station resets
        self.reset_sub = self.create_subscription(
            String, '/base_station/mission_reset', self.reset_callback, 10)
        
        # Subscribe to feature detection events 
        self.feature_sub = self.create_subscription(
            String, '/feature_logs', self.feature_callback, 10
        )

        # Timer for state machine loop at 10Hz
        self.timer = self.create_timer(0.1, self.state_machine_loop)
        
        # State variables
        self.start_time = time.time()
        self.exploration_started = False
        
    def reset_callback(self, msg):
        if msg.data == "RESET":
            self.transition_to(MissionState.MISSION_RESET)

    def feature_callback(self, msg):
        # We only log features if we are exploring
        if self.state in [MissionState.EXPLORATION, MissionState.ALTITUDE_HOLD]:
            self.transition_to(MissionState.FEATURE_DETECTION)
            
    def transition_to(self, new_state: MissionState):
        if self.state != new_state:
            self.get_logger().info(f"Transitioning: {self.state.name} -> {new_state.name}")
            self.state = new_state
            
            state_msg = String()
            state_msg.data = self.state.name
            self.state_pub.publish(state_msg)

    def state_machine_loop(self):
        # Publish current state continuously
        state_msg = String()
        state_msg.data = self.state.name
        self.state_pub.publish(state_msg)
        
        if self.state == MissionState.SYSTEM_INIT:
            # Simulate system check delay
            if time.time() - self.start_time > 3.0:
                self.transition_to(MissionState.TAKEOFF)

        elif self.state == MissionState.TAKEOFF:
            # Command positive Z velocity to takeoff
            cmd = Twist()
            cmd.linear.z = 0.5
            self.cmd_vel_pub.publish(cmd)
            # Simulate reaching altitude (e.g. 4m target in proposal)
            if time.time() - self.start_time > 10.0:
                self.transition_to(MissionState.ALTITUDE_HOLD)

        elif self.state == MissionState.ALTITUDE_HOLD:
            cmd = Twist()
            # Holds Z automatically by not sending velocities? Or P-controller.
            self.cmd_vel_pub.publish(cmd)
            
            if not self.exploration_started:
                self.exploration_started = True
                self.transition_to(MissionState.EXPLORATION)

        elif self.state == MissionState.EXPLORATION:
            # Implement 2m spaced lawnmower path planner outputs here
            cmd = Twist()
            cmd.linear.x = 0.5 # Move forward
            self.cmd_vel_pub.publish(cmd)
            
            # Simulated exploration completion after 60 seconds (proposal max <10m)
            if time.time() - self.start_time > 60.0:
                 self.transition_to(MissionState.RETURN_TO_BASE)

        elif self.state == MissionState.FEATURE_DETECTION:
            # Hover to stabilize
            cmd = Twist()
            self.cmd_vel_pub.publish(cmd)
            # Switch to logging
            self.transition_to(MissionState.FEATURE_LOGGING)

        elif self.state == MissionState.FEATURE_LOGGING:
            # Trigger 3 image captures logic
            self.get_logger().info("Logging feature to storage...")
            time.sleep(1.0) # simulated logging delay
            # Go back to exploring
            self.transition_to(MissionState.EXPLORATION)

        elif self.state == MissionState.RETURN_TO_BASE:
            # Command waypoint navigation back to (0,0)
            # Handled by separate node or simple logic
            self.transition_to(MissionState.DOCKING)

        elif self.state == MissionState.DOCKING:
            # Handled externally by docking_controller, we wait.
            # Simulated docking success.
            self.transition_to(MissionState.DATA_TRANSFER)

        elif self.state == MissionState.DATA_TRANSFER:
            self.get_logger().info("Transferring logs via WiFi.")
            self.transition_to(MissionState.CHARGING)

        elif self.state == MissionState.CHARGING:
            # Idle until reset
            pass

        elif self.state == MissionState.MISSION_RESET:
            self.get_logger().warn("Mission Reset Triggered")
            self.start_time = time.time()
            self.exploration_started = False
            self.transition_to(MissionState.SYSTEM_INIT)


def main(args=None):
    rclpy.init(args=args)
    node = MissionManagerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
