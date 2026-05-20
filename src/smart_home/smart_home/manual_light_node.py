import rclpy
from rclpy.node import Node
from smart_home_interfaces.srv import LightControl

class ManualLightNode(Node):
    def __init__(self):
        super().__init__('manual_light_node')
        self.srv = self.create_service(LightControl, 'light_control', self.handle_request)

    def handle_request(self, request, response):
        level = request.level
        if level == 0:
            response.success = True
            response.message = "Light turned OFF"
        elif level == 100:
            response.success = True
            response.message = "Light turned ON at full brightness"
        elif 0 < level < 100:
            response.success = True
            response.message = f"Light dimmed to {level}%"
        else:
            response.success = False
            response.message = "Invalid level. Must be between 0 and 100."
        self.get_logger().info(f"Handled level: {level}")
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ManualLightNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
