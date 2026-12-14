import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
import math

class TurtleOdometer(Node):
    def __init__(self):
        # Initialize the node
        super().__init__('turtle_odometer')
       
        # Subscriber for pose
        self.pose_sub = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10)
       
        # Variables to track position and distance
        self.prev_x = None
        self.prev_y = None
        self.total_distance = 0.0
        self.interval_distance = 0.0
       
        # Timer for 1-second updates (bonus task)
        self.timer = self.create_timer(1.0, self.print_interval_distance)
       
        self.get_logger().info('Turtle Odometer started')

    def pose_callback(self, msg):
        """Callback to update distance based on pose"""
        current_x = msg.x
        current_y = msg.y
       
        # If we have a previous position, calculate distance
        if self.prev_x is not None and self.prev_y is not None:
            dx = current_x - self.prev_x
            dy = current_y - self.prev_y
            distance_increment = math.sqrt(dx * dx + dy * dy)
           
            # Update total and interval distances
            self.total_distance += distance_increment
            self.interval_distance += distance_increment
       
        # Update previous position
        self.prev_x = current_x
        self.prev_y = current_y
       
        # Print total distance (required task)
        self.get_logger().info(f'Total distance traveled: {self.total_distance:.2f} units')

    def print_interval_distance(self):
        """Print distance covered in the last 1 second (bonus task)"""
        if self.interval_distance > 0:
            self.get_logger().info(f'Distance in last 1 sec: {self.interval_distance:.2f} units')
            self.interval_distance = 0.0  # Reset interval distance

def main(args=None):
    rclpy.init(args=args)
    odometer = TurtleOdometer()
    rclpy.spin(odometer)
    odometer.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
