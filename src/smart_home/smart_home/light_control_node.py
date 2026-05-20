import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String
import random

class LightControlNode(Node):
    def __init__(self):
        super().__init__('light_control_node')
        self.light_state = "OFF"

        self.ambient_pub = self.create_publisher(Float32, '/ambient_light', 10)

        self.light_state_pub = self.create_publisher(String, '/light_state', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

        self.get_logger().info("LightControlNode started. Initial state: OFF")

    def timer_callback(self):
        ambient_light = random.uniform(0, 100)
        self.ambient_pub.publish(Float32(data=ambient_light))
        self.get_logger().info(f"[Sensor] Ambient light level: {ambient_light:.2f}")

     
        if ambient_light < 30:
            self.light_state = "ON"
        elif ambient_light < 70:
            self.light_state = "DIMMED"
        else:
            self.light_state = "OFF"

        self.light_state_pub.publish(String(data=self.light_state))
        self.get_logger().info(f"[Auto] Adjusted light state: {self.light_state}")

def main(args=None):
    rclpy.init(args=args)
    node = LightControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

