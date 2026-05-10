# Autonomous Indoor Navigation using ROS 2 and SLAM

This is a small final-demo project for ROS 2 Humble. It uses TurtleBot3 Burger in Gazebo, SLAM Toolbox for mapping, Nav2 for autonomous navigation and obstacle avoidance, and small helper commands for saving maps and sending goals/waypoints.

## Demo Flow

1. Start Gazebo, SLAM, Nav2, and RViz:

   ```bash
   source /opt/ros/humble/setup.bash
   colcon build
   source install/setup.bash
   ros2 launch indoor_nav_demo sim_slam_nav.launch.py
   ```

2. In a second terminal, make the robot move through waypoints while SLAM builds the map:

   ```bash
   source /opt/ros/humble/setup.bash
   source install/setup.bash
   ros2 run indoor_nav_demo follow_waypoints
   ```

   Custom route example:

   ```bash
   ros2 run indoor_nav_demo follow_waypoints \
     --waypoint 0.5,0.0,0.0 \
     --waypoint 1.5,0.0,0.0 \
     --waypoint 1.5,1.0,1.57 \
     --waypoint 0.0,1.0,3.14
   ```

3. Save the SLAM map:

   ```bash
   ros2 run indoor_nav_demo save_map
   ```

   This creates:

   ```text
   maps/indoor_map.yaml
   maps/indoor_map.pgm
   ```

4. Stop the SLAM launch. Then restart with the saved map and AMCL localization:

   ```bash
   ros2 launch indoor_nav_demo sim_localization_nav.launch.py
   ```

5. Send an autonomous goal:

   ```bash
   ros2 run indoor_nav_demo nav_goal 1.5 0.5 0.0 --localizer amcl
   ```

6. Or follow waypoints automatically using the saved map:

   ```bash
   ros2 run indoor_nav_demo follow_waypoints --localizer amcl
   ```

## What to Show in the Final Demo

- Robot starts in Gazebo with the TurtleBot3 world.
- RViz displays `/map`, `/scan`, robot model, TF, and Nav2 path.
- During `sim_slam_nav.launch.py`, SLAM Toolbox builds the occupancy grid map.
- `save_map` writes the generated map to disk.
- During `sim_localization_nav.launch.py`, Nav2 loads the saved map and localizes using AMCL.
- `nav_goal` demonstrates autonomous point-to-point navigation.
- `follow_waypoints` demonstrates automatic waypoint following.
- Obstacle avoidance is handled by Nav2 local/global costmaps using the TurtleBot3 laser scan.

## Useful Commands

Check active topics:

```bash
ros2 topic list
```

View the map topic:

```bash
ros2 topic echo /map --once
```

Teleoperate manually if you want to expand the SLAM map before saving:

```bash
ros2 run turtlebot3_teleop teleop_keyboard
```

## Notes

- The default waypoints are chosen for the TurtleBot3 Gazebo world. If the robot gets stuck, use the custom waypoint command and choose reachable points visible in RViz.
- For the saved-map launch, the robot starts at approximately `(0, 0, 0)` in the map frame. If you spawn it elsewhere, pass `--initial-x`, `--initial-y`, and `--initial-yaw` to `nav_goal` or `follow_waypoints`.
