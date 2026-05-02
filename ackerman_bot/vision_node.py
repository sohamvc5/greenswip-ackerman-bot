#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float64
from cv_bridge import CvBridge
import cv2
import numpy as np

class VisionNode(Node):
    def __init__(self):
        super().__init__('vision_node')
        
        # Subscribe to the camera topic we bridged from Gazebo
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10)
            
        # Publisher to send the calculated error to the control node
        self.error_pub = self.create_publisher(Float64, '/target_error', 10)
        
        self.br = CvBridge()
        self.get_logger().info("Perception Node Started. Looking for Red Box...")

    def image_callback(self, data):
        # 1. Convert ROS Image message to OpenCV format
        current_frame = self.br.imgmsg_to_cv2(data, desired_encoding='bgr8')
        height, width, _ = current_frame.shape
        
        # 2. Convert to HSV color space for better color filtering
        hsv = cv2.cvtColor(current_frame, cv2.COLOR_BGR2HSV)
        
        # 3. Create a mask for RED. 
        # (Red wraps around the HSV spectrum, so we need two masks)
        lower_red1 = np.array([0, 50, 50])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([160, 50, 50])
        upper_red2 = np.array([180, 255, 255])
        
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        red_mask = mask1 + mask2
        
        # 4. Find Contours (Shapes) in the mask
        contours, _ = cv2.findContours(red_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        target_error = Float64()
        
        if contours:
            # Find the largest red contour (ignoring small noise)
            largest_contour = max(contours, key=cv2.contourArea)
            
            if cv2.contourArea(largest_contour) > 500:
                # Calculate the centroid (center point) of the box
                M = cv2.moments(largest_contour)
                if M['m00'] > 0:
                    cx = int(M['m10']/M['m00'])
                    cy = int(M['m01']/M['m00'])
                    
                    # Draw a circle at the center of the box for visualization
                    cv2.circle(current_frame, (cx, cy), 5, (0, 255, 0), -1)
                    
                    # Calculate horizontal error: Distance from center of image
                    # Negative = target is left, Positive = target is right
                    image_center_x = width / 2
                    error_x = float(image_center_x - cx)
                    
                    target_error.data = error_x
                    self.error_pub.publish(target_error)
        
        # 5. Show the live camera feed (optional, helps with debugging)
        cv2.imshow("Robot View", current_frame)
        cv2.imshow("Red Mask", red_mask)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    node = VisionNode()
    rclpy.spin(node)
    node.destroy_node()
    cv2.destroyAllWindows()
    rclpy.shutdown()

if __name__ == '__main__':
    main()