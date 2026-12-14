#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class TurtleNavigator(Node):
    def __init__(self, target_x, target_y):
        super().__init__('turtle_navigator')
        self.vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.current_pose = Pose()
        self.target_x = target_x  
        self.target_y = target_y 
        self.linear_gain = 1.0
        self.angular_gain = 4.0
        self.distance_threshold = 0.1
        self.timer = self.create_timer(0.1, self.navigate_to_goal)
        self.get_logger().info('Turtle Navigator started, moving to ({}, {})'.format(self.target_x, self.target_y))

    def pose_callback(self, msg):
        self.current_pose = msg

    def get_distance_to_goal(self):
        dx = self.target_x - self.current_pose.x
        dy = self.target_y - self.current_pose.y
        return math.sqrt(dx * dx + dy * dy)

    def get_angle_to_goal(self):
        dx = self.target_x - self.current_pose.x
        dy = self.target_y - self.current_pose.y
        return math.atan2(dy, dx)

    def navigate_to_goal(self):
        vel_msg = Twist()
        distance = self.get_distance_to_goal()
        if distance < self.distance_threshold:
            vel_msg.linear.x = 0.0
            vel_msg.angular.z = 0.0
            self.vel_pub.publish(vel_msg)
            self.get_logger().info('Goal reached!')
            self.timer.cancel()
            return
        angle_to_goal = self.get_angle_to_goal()
        angle_error = angle_to_goal - self.current_pose.theta
        angle_error = ((angle_error + math.pi) % (2 * math.pi)) - math.pi
        linear_vel = self.linear_gain * distance
        angular_vel = self.angular_gain * angle_error
        linear_vel = min(linear_vel, 2.0)
        angular_vel = max(min(angular_vel, 2.0), -2.0)
        vel_msg.linear.x = linear_vel
        vel_msg.angular.z = angular_vel
        self.vel_pub.publish(vel_msg)

def main(args=None):
    try:
        target_x = float(input("Please enter the target x coordinate: "))
        target_y = float(input("Please enter the target y coordinate: "))
    except ValueError:
        print("Invalid input! Please enter numeric values for x and y.")
        return

    if not (0 <= target_x <= 11 and 0 <= target_y <= 11):
        print("Error: Coordinates must be between 0 and 11 (Turtlesim bounds).")
        return

    rclpy.init(args=args)
    navigator = TurtleNavigator(target_x, target_y)
    rclpy.spin(navigator)
    navigator.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
