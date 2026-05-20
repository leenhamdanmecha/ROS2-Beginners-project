cmake_minimum_required(VERSION 3.5)
project(smart_home_interfaces)

find_package(ament_cmake REQUIRED)
find_package(std_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)


rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/LightControl.srv"
  "srv/SetTargetTemp.srv"
  "srv/ArmSecurity.srv"
  "srv/DisarmSecurity.srv"


  DEPENDENCIES std_msgs
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
