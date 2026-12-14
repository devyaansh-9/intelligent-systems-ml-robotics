## turtle controller package

## requirement
- ROS 2 (I have used humble)
- turtlesim package

## running
1. Run `source ~/ros2_ws/install/setup.bash`
2. Start turtlesim in one terminal: `ros2 run turtlesim turtlesim_node`
3. Run the navigator in second terminal: `ros2 run turtle_controller turtle_navigator`
4. Run the odometer in third terminal: `ros2 run turtle_controller turtle_odometer`

