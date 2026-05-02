#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64

class ControlNode(Node):
    def __init__(self):
        super().__init__('control_node')
        
        # Listen to the error published by the vision node
        self.subscription = self.create_subscription(
            Float64, '/target_error', self.error_callback, 10)
            
        # Publisher to send driving commands to the Gazebo Ackermann plugin
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        
        self.get_logger().info("Ackerman Control Node Started. Ready to drive!")

    def error_callback(self, msg):
        error = msg.data
        cmd = Twist()

        # 1. ACKERMANN CONSTRAINT: Always maintain forward velocity
        # We cannot set linear.x to 0 and just turn.
        cmd.linear.x = 0.6 

        # 2. Proportional Steering Control
        # Kp (Proportional Gain) = 0.002
        # If the box is to the right (positive error), steer right (negative angular.z)
        cmd.angular.z = 0.002 * error

        # 3. Mechanical Limits
        # Clamp the steering to the physical limits defined in your URDF (0.524 rad)[cite: 2]
        cmd.angular.z = max(-0.5, min(0.5, cmd.angular.z))

        self.publisher.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = ControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()