#include <rclcpp/rclcpp.hpp>
#include <geometry_msgs/msg/pose_stamped.hpp>
#include <geometry_msgs/msg/twist_stamped.hpp>
#include <mutex>
#include <Eigen/Dense>

class PoseFusionNode : public rclcpp::Node
{
public:
    PoseFusionNode() : Node("pose_fusion_node")
    {
        // QoS profile for high-frequency sensor data
        rclcpp::QoS qos_profile(10);
        qos_profile.best_effort();

        // Subscriptions
        vio_sub_ = this->create_subscription<geometry_msgs::msg::PoseStamped>(
            "/vio/pose", qos_profile, std::bind(&PoseFusionNode::vio_callback, this, std::placeholders::_1));

        flow_sub_ = this->create_subscription<geometry_msgs::msg::TwistStamped>(
            "/optical_flow/velocity", qos_profile, std::bind(&PoseFusionNode::flow_callback, this, std::placeholders::_1));

        // Publisher
        fused_pose_pub_ = this->create_publisher<geometry_msgs::msg::PoseStamped>(
            "/mavros/vision_pose/pose", 10);

        // Timer for EKF update loop (20Hz)
        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(50), std::bind(&PoseFusionNode::ekf_update, this));

        // Initialize EKF State
        x_.setZero(7);   // [x, y, z, qx, qy, qz, qw]
        x_(6) = 1.0;     // Initialize quaternion (w=1, others 0)
        P_.setIdentity(7, 7);
        P_ *= 0.1;

        // Process noise
        Q_.setIdentity(7, 7);
        Q_ *= 0.01;

        // Measurement noise
        R_vio_.setIdentity(7, 7);
        R_vio_ *= 0.05;

        R_flow_.setIdentity(3, 3);
        R_flow_ *= 0.1;

        last_time_ = this->now();

        RCLCPP_INFO(this->get_logger(), "Pose Fusion Node (EKF) Initialized");
    }

private:
    void vio_callback(const geometry_msgs::msg::PoseStamped::SharedPtr msg)
    {
        std::lock_guard<std::mutex> lock(ekf_mutex_);
        latest_vio_ = *msg;
        vio_updated_ = true;
    }

    void flow_callback(const geometry_msgs::msg::TwistStamped::SharedPtr msg)
    {
        std::lock_guard<std::mutex> lock(ekf_mutex_);
        latest_flow_ = *msg;
        flow_updated_ = true;
    }

    void ekf_update()
    {
        std::lock_guard<std::mutex> lock(ekf_mutex_);

        auto current_time = this->now();
        double dt = (current_time - last_time_).seconds();
        last_time_ = current_time;

        if (dt <= 0.0) return;

        // --- 1. Prediction Step ---
        Eigen::VectorXd x_pred = x_;
        Eigen::MatrixXd P_pred = P_ + Q_ * dt; // Simplified linear process model

        // If we have velocity from optical flow, we can use it for prediction
        if (flow_updated_) {
             x_pred(0) += latest_flow_.twist.linear.x * dt;
             x_pred(1) += latest_flow_.twist.linear.y * dt;
             x_pred(2) += latest_flow_.twist.linear.z * dt;
             // Simplified: not integrating angular velocity here for brevity
             flow_updated_ = false;
        }

        // --- 2. Update Step (VIO) ---
        if (vio_updated_) {
            Eigen::VectorXd z(7);
            z << latest_vio_.pose.position.x,
                 latest_vio_.pose.position.y,
                 latest_vio_.pose.position.z,
                 latest_vio_.pose.orientation.x,
                 latest_vio_.pose.orientation.y,
                 latest_vio_.pose.orientation.z,
                 latest_vio_.pose.orientation.w;

            Eigen::MatrixXd H = Eigen::MatrixXd::Identity(7, 7);
            Eigen::MatrixXd S = H * P_pred * H.transpose() + R_vio_;
            Eigen::MatrixXd K = P_pred * H.transpose() * S.inverse();

            Eigen::VectorXd y = z - H * x_pred; // Measurement residual
            x_ = x_pred + K * y;
            P_ = (Eigen::MatrixXd::Identity(7, 7) - K * H) * P_pred;

            vio_updated_ = false;
        } else {
            x_ = x_pred;
            P_ = P_pred;
        }

        // Normalize Quaternion
        double q_norm = sqrt(x_(3)*x_(3) + x_(4)*x_(4) + x_(5)*x_(5) + x_(6)*x_(6));
        x_(3) /= q_norm;
        x_(4) /= q_norm;
        x_(5) /= q_norm;
        x_(6) /= q_norm;

        // --- 3. Publish ---
        geometry_msgs::msg::PoseStamped fused_msg;
        fused_msg.header.stamp = current_time;
        fused_msg.header.frame_id = "map";

        fused_msg.pose.position.x = x_(0);
        fused_msg.pose.position.y = x_(1);
        fused_msg.pose.position.z = x_(2);
        fused_msg.pose.orientation.x = x_(3);
        fused_msg.pose.orientation.y = x_(4);
        fused_msg.pose.orientation.z = x_(5);
        fused_msg.pose.orientation.w = x_(6);

        fused_pose_pub_->publish(fused_msg);
    }

    rclcpp::Subscription<geometry_msgs::msg::PoseStamped>::SharedPtr vio_sub_;
    rclcpp::Subscription<geometry_msgs::msg::TwistStamped>::SharedPtr flow_sub_;
    rclcpp::Publisher<geometry_msgs::msg::PoseStamped>::SharedPtr fused_pose_pub_;
    rclcpp::TimerBase::SharedPtr timer_;

    geometry_msgs::msg::PoseStamped latest_vio_;
    geometry_msgs::msg::TwistStamped latest_flow_;
    bool vio_updated_ = false;
    bool flow_updated_ = false;
    rclcpp::Time last_time_;
    std::mutex ekf_mutex_;

    // EKF Matrices
    Eigen::VectorXd x_; // State vector
    Eigen::MatrixXd P_; // Covariance matrix
    Eigen::MatrixXd Q_; // Process noise covariance
    Eigen::MatrixXd R_vio_; // VIO measurement noise covariance
    Eigen::MatrixXd R_flow_; // Flow measurement noise covariance
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PoseFusionNode>());
    rclcpp::shutdown();
    return 0;
}
