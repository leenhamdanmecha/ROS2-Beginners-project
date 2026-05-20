from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='smart_home',
            executable='security_node',
            name='security_node',
            output='screen',
        ),
        Node(
            package='smart_home',
            executable='arm_disarm_node',
            name='arm_disarm_node',
            output='screen',
        ),
    ])
