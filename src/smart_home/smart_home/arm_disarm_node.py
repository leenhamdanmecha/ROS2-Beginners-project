import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool

class ArmDisarmNode(Node):
    def __init__(self):
        super().__init__('arm_disarm_node')
        self.publisher_ = self.create_publisher(Bool, 'arm_status', 10)
        
        print("Control Panel Ready.")
        self.user_input_loop()

    def user_input_loop(self):
        while rclpy.ok():
            command = input("Enter 'arm' to activate or 'disarm' to deactivate: ").lower().strip()
            msg = Bool()
            
            if command == 'arm':
                msg.data = True
                self.publisher_.publish(msg)
                print("Command sent: ARM")
            elif command == 'disarm':
                msg.data = False
                self.publisher_.publish(msg)
                print("Command sent: DISARM")
            else:
                print("Invalid input. Use 'arm' or 'disarm'.")

def main(args=None):
    rclpy.init(args=args)
    node = ArmDisarmNode()
    # No spin() needed here as we use a custom input loop
    rclpy.shutdown()

if __name__ == '__main__':
    main()
