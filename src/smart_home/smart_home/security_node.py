import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Bool
import random

class SecurityNode(Node):
    def __init__(self):
        super().__init__('security_node')
        
        # State: False = Disarmed, True = Armed
        self.is_armed = False
        
        # Subscriber to listen for arm/disarm commands
        self.subscription = self.create_subscription(
            Bool,
            'arm_status',
            self.status_callback,
            10)
            
        # Timer to simulate PIR sensor every 2 seconds
        self.timer = self.create_timer(2.0, self.sensor_simulation)
        
        self.get_logger().info("Security Node has started. System is currently DISARMED.")

    def status_callback(self, msg):
        self.is_armed = msg.data
        state_str = "ARMED" if self.is_armed else "DISARMED"
        self.get_logger().info(f"Security State Updated: {state_str}")

    def sensor_simulation(self):
        # Randomly simulate motion (30% chance)
        motion_detected = random.choice([True, False, False])
        
        if motion_detected:
            print("[SENSOR] Motion detected!")
            if self.is_armed:
                print(">>> ALARM TRIGGERED! <<<")
            else:
                print("System disarmed. No alarm triggered.")
        else:
            print("[SENSOR] No motion detected.")

def main(args=None):
    rclpy.init(args=args)
    node = SecurityNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
