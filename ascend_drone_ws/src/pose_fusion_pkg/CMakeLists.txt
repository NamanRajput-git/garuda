cmake_minimum_required(VERSION 3.8)
project(pose_fusion_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(Eigen3 REQUIRED)

add_executable(pose_fusion_node src/pose_fusion_node.cpp)
target_include_directories(pose_fusion_node PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
  ${EIGEN3_INCLUDE_DIRS}
)
ament_target_dependencies(pose_fusion_node rclcpp geometry_msgs)

install(TARGETS
  pose_fusion_node
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
