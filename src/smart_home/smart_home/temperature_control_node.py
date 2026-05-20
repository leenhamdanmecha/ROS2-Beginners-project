import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class TemperaturePublisher(Node):
   
    def __init__(self):
        
        super().__init__('temperature_control_node')
        
       
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        
        
        timer_period = 1.0  
        self.timer = self.create_timer(timer_period, self.publish_temperature_callback)
        
        self.get_logger().info('Temperature Control Node (Publisher) has started. Publishing to /temperature.')

    def publish_temperature_callback(self):
        
        simulated_temp = round(random.uniform(18.0, 30.0), 1)
        
        msg = Float32()
        msg.data = simulated_temp
        
        
        self.publisher_.publish(msg)
        
        
        self.get_logger().info(f'Publishing simulated temperature: {msg.data:.1f} °C')


def main(args=None):
    rclpy.init(args=args)
    
    temp_publisher = TemperaturePublisher()
    
    rclpy.spin(temp_publisher)
    
    temp_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
