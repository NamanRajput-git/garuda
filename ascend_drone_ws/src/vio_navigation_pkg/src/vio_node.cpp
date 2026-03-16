#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/image.hpp>
#include <geometry_msgs/msg/pose_stamped.hpp>

class VIONode : public rclcpp::Node
{
public:
    VIONode() : Node("vio_node")
    {
        rclcpp::QoS qos_profile(10);
        qos_profile.best_effort();

        image_sub_ = this->create_subscription<sensor_msgs::msg::Image>(
            "/camera/color/image_raw", qos_profile, std::bind(&VIONode::image_callback, this, std::placeholders::_1));

        pose_pub_ = this->create_publisher<geometry_msgs::msg::PoseStamped>(
            "/vio/pose", 10);

        RCLCPP_INFO(this->get_logger(), "VIO Node (ORB-SLAM3 Wrapper) Initialized");
    }

private:
    void image_callback(const sensor_msgs::msg::Image::SharedPtr msg)
    {
        // Placeholder for ORB-SLAM3 execution
        // We simulate outputting a pose.
        
        geometry_msgs::msg::PoseStamped pose_msg;
        pose_msg.header.stamp = msg->header.stamp;
        pose_msg.header.frame_id = "map";
        
        pose_msg.pose.position.x = 0.0;
        pose_msg.pose.position.y = 0.0;
        pose_msg.pose.position.z = 0.0;
        pose_msg.pose.orientation.w = 1.0;
        
        pose_pub_->publish(pose_msg);
    }

    rclcpp::Subscription<sensor_msgs::msg::Image>::SharedPtr image_sub_;
    rclcpp::Publisher<geometry_msgs::msg::PoseStamped>::SharedPtr pose_pub_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<VIONode>());
    rclcpp::shutdown();
    return 0;
}
