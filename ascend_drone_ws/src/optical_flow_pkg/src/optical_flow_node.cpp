#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/image.hpp>
#include <geometry_msgs/msg/twist_stamped.hpp>

class OpticalFlowNode : public rclcpp::Node
{
public:
    OpticalFlowNode() : Node("optical_flow_node")
    {
        rclcpp::QoS qos_profile(10);
        qos_profile.best_effort();

        image_sub_ = this->create_subscription<sensor_msgs::msg::Image>(
            "/downward_cam/image_raw", qos_profile, std::bind(&OpticalFlowNode::image_callback, this, std::placeholders::_1));

        vel_pub_ = this->create_publisher<geometry_msgs::msg::TwistStamped>(
            "/optical_flow/velocity", 10);

        RCLCPP_INFO(this->get_logger(), "Optical Flow Node Initialized");
    }

private:
    void image_callback(const sensor_msgs::msg::Image::SharedPtr msg)
    {
        // Placeholder for OpenCV Dense/Sparse Optical flow (e.g. Lucas-Kanade)
        // Here we just publish a dummy 0 velocity for structure.
        
        geometry_msgs::msg::TwistStamped flow_msg;
        flow_msg.header.stamp = msg->header.stamp;
        flow_msg.header.frame_id = "downward_cam_link";
        
        flow_msg.twist.linear.x = 0.0;
        flow_msg.twist.linear.y = 0.0;
        flow_msg.twist.linear.z = 0.0;
        
        vel_pub_->publish(flow_msg);
    }

    rclcpp::Subscription<sensor_msgs::msg::Image>::SharedPtr image_sub_;
    rclcpp::Publisher<geometry_msgs::msg::TwistStamped>::SharedPtr vel_pub_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<OpticalFlowNode>());
    rclcpp::shutdown();
    return 0;
}
