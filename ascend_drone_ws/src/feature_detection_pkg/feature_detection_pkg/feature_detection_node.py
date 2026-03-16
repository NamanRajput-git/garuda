#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2
import json

class FeatureDetectionNode(Node):
    def __init__(self):
        super().__init__('feature_detection_node')
        self.bridge = CvBridge()
        
        # In a real scenario, reference images would be loaded here.
        self.orb = cv2.ORB_create()
        # Setup FLANN matcher
        FLANN_INDEX_LSH = 6
        index_params = dict(algorithm=FLANN_INDEX_LSH,
                            table_number=6, 
                            key_size=12,     
                            multi_probe_level=1) 
        search_params = dict(checks=50)   
        self.flann = cv2.FlannBasedMatcher(index_params, search_params)

        self.get_logger().info("Feature Detection Node Initialized")
        
        # Subscriptions
        self.image_sub = self.create_subscription(
            Image, '/camera/color/image_raw', self.image_callback, 10)
        self.pose_sub = self.create_subscription(
            PoseStamped, '/vio/pose', self.pose_callback, 10)

        # Publishers
        self.feature_pub = self.create_publisher(String, '/feature_logs', 10)

        self.latest_pose = None
        self.feature_confidence_threshold = 0.75
        
        # Simulated Reference Descriptors (Usually loaded from base station images)
        self.reference_descriptors = []

    def pose_callback(self, msg):
        self.latest_pose = msg.pose

    def image_callback(self, msg):
        if self.latest_pose is None:
            return # Need pose to log features

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except Exception as e:
            self.get_logger().error(f"CV Bridge error: {e}")
            return

        # Find keypoints and descriptors
        kp, des = self.orb.detectAndCompute(cv_image, None)

        if des is None or len(self.reference_descriptors) == 0:
            # Simulated detection for structure
            # We will simulate a detection occasionally based on a random factor or mock logic
            pass
            
        # Mocking detection logic for the architecture
        simulated_detection = False
        confidence = 0.0
        feature_id = "none"
        
        # Simulated mock detection flag
        # if np.random.rand() > 0.99:
        #    simulated_detection = True
        #    confidence = 0.85
        #    feature_id = "mineral_deposit_A"
        
        if simulated_detection:
            log_data = {
                "feature_id": feature_id,
                "x": self.latest_pose.position.x,
                "y": self.latest_pose.position.y,
                "z": self.latest_pose.position.z,
                "confidence": confidence,
                "timestamp": msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9,
                "image_path": "/tmp/feature_capture.jpg"
            }
            
            # Publish log
            log_msg = String()
            log_msg.data = json.dumps(log_data)
            self.feature_pub.publish(log_msg)
            
            self.get_logger().info(f"Feature Detected! Logged at X: {log_data['x']:.2f}, Y: {log_data['y']:.2f}")
            
            # Save image (mock)
            cv2.imwrite(log_data["image_path"], cv_image)

def main(args=None):
    rclpy.init(args=args)
    node = FeatureDetectionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
