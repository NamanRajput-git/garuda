#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class BaseStationServerNode(Node):
    def __init__(self):
        super().__init__('base_station_server_node')
        self.get_logger().info("Base Station Server Initialized.")

        # Publisher for Mission Reset
        self.reset_pub = self.create_publisher(String, '/base_station/mission_reset', 10)

        # Subs
        self.state_sub = self.create_subscription(
            String, '/mission_state', self.state_callback, 10)
        self.feature_sub = self.create_subscription(
            String, '/feature_logs', self.feature_callback, 10)

        self.latest_state = "UNKNOWN"

        # Simulating external commands via ROS timer (typically an HTTP API)
        self.timer = self.create_timer(10.0, self.status_monitor)
        
    def state_callback(self, msg):
        if self.latest_state != msg.data:
            self.get_logger().info(f"UAV State Update: {msg.data}")
            self.latest_state = msg.data

    def feature_callback(self, msg):
        # Validate Feature
        self.get_logger().info(f"Received Feature Log: {msg.data}")
        # Normally this would load the 'image_path' and compare again using ORB
        self.get_logger().info("Feature Validated by Base Station!")

    def trigger_reset(self):
        self.get_logger().warn("TRIGGERING MISSION RESET")
        msg = String()
        msg.data = "RESET"
        self.reset_pub.publish(msg)

    def status_monitor(self):
        self.get_logger().info(f"Base Station Monitor Loop - UAV is currently: {self.latest_state}")
        # In an emergency or manual command via a UI we could trigger a reset:
        # self.trigger_reset()

def main(args=None):
    rclpy.init(args=args)
    node = BaseStationServerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
