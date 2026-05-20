# smart_home/climate_change_node.py (FINAL VERSION - Publisher and Control Logic MERGED)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from smart_home_interfaces.srv import SetTargetTemp
import random

class ClimateChangeNode(Node):
    """
    Implements Temperature Monitoring (Publisher) and Climate Control (Timer-driven Logic 
    and Service Server). Eliminates self-subscription for stability.
    """
    def __init__(self):
        super().__init__('climate_change_node') 
        
        # --- 1. State Variables ---
        self.current_temp = 22.0
        self.target_temp = 24.0
        
        # --- 2. Publisher: /temperature (std_msgs/Float32) ---
        self.publisher_ = self.create_publisher(Float32, 'temperature', 10)
        
        # --- 3. Timer (Drives BOTH simulation and control logic every 1.0s) ---
        # The control logic is now directly executed by the timer callback.
        self.main_timer = self.create_timer(1.0, self.control_and_publish_temperature)
        
        # --- 4. Service Server: /set_temperature (SetTargetTemp) ---
        self.srv = self.create_service(
            SetTargetTemp, 
            'set_temperature', 
            self.set_target_temp_callback
        )
        
        self.get_logger().info('Climate Control Node (climate_change_node) initialized.')
        self.get_logger().info(f'Default Target Temperature: {self.target_temp:.1f} °C')

    # === Main Timer Function: Runs Simulation, Control Logic, and Publishing ===
    def control_and_publish_temperature(self):
        
        # --- I. Simulation Logic (Updates self.current_temp) ---
        drift = random.uniform(-0.1, 0.1)
        pull_strength = 0.05
        pull = (self.target_temp - self.current_temp) * pull_strength
        
        self.current_temp += drift + pull 
        self.current_temp = max(15.0, min(self.current_temp, 35.0))
        
        current_temp_rounded = round(self.current_temp, 1)

        # --- II. Control Logic (Runs based on the NEWLY simulated temperature) ---
        delta = self.target_temp - current_temp_rounded
        action_message = ""
        
        if delta > 1.0: 
            action_message = "HEATER ACTIVATED"
        elif delta < -1.0: 
            action_message = "COOLER ACTIVATED"
        else:
            action_message = "Climate Control OFF (Target Reached)"

        # --- III. Publish Data (To allow other nodes to monitor /temperature) ---
        msg = Float32()
        msg.data = current_temp_rounded
        self.publisher_.publish(msg)

        # --- IV. Console Output (Required by PDF) ---
        self.get_logger().info(
            f'[CLIMATE CONTROL] Current: {current_temp_rounded:.1f} °C | Target: {self.target_temp:.1f} °C | Status: {action_message}'
        )

    # === Service Server Function: Set Target Temperature (Unchanged) ===
    def set_target_temp_callback(self, request, response):
        new_target = request.target_temp
        
        if 18.0 <= new_target <= 30.0:
            self.target_temp = new_target
            response.success = True
            response.message = f"Target temperature successfully set to {new_target:.1f} °C"
            self.get_logger().warn(f'>>> SERVICE SUCCESS: Target Temperature set to {self.target_temp:.1f} °C <<<')
        else:
            response.success = False
            response.message = f"Invalid target temperature: {new_target:.1f} °C. Must be between 18.0 and 30.0 °C."
            self.get_logger().error(f'>>> SERVICE FAILED: {response.message} <<<')

        return response


def main(args=None):
    rclpy.init(args=args)
    temp_control_node = ClimateChangeNode()
    
    try:
        rclpy.spin(temp_control_node)
    except KeyboardInterrupt:
        pass
    
    temp_control_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
