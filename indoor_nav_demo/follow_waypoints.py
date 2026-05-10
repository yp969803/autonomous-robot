#!/usr/bin/env python3
import argparse
import math

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


DEFAULT_WAYPOINTS = [
    (0.5, 0.0, 0.0),
    (1.5, 0.0, 0.0),
    (1.5, 1.0, 1.57),
    (0.0, 1.0, 3.14),
    (-1.0, 0.0, -1.57),
]


def make_pose(navigator, x, y, yaw):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = float(x)
    pose.pose.position.y = float(y)
    pose.pose.orientation.z = math.sin(float(yaw) / 2.0)
    pose.pose.orientation.w = math.cos(float(yaw) / 2.0)
    return pose


def parse_waypoint(value):
    parts = value.split(',')
    if len(parts) != 3:
        raise argparse.ArgumentTypeError('waypoints must be formatted as x,y,yaw')
    return tuple(float(part) for part in parts)


def main():
    parser = argparse.ArgumentParser(description='Follow a waypoint route with Nav2.')
    parser.add_argument(
        '--waypoint',
        action='append',
        type=parse_waypoint,
        help='Waypoint as x,y,yaw in map frame. Repeat this flag for multiple waypoints.',
    )
    parser.add_argument(
        '--localizer',
        default='slam_toolbox',
        choices=['slam_toolbox', 'amcl'],
        help='Use slam_toolbox during mapping, or amcl when navigating from a saved map.',
    )
    parser.add_argument('--initial-x', type=float, default=0.0)
    parser.add_argument('--initial-y', type=float, default=0.0)
    parser.add_argument('--initial-yaw', type=float, default=0.0)
    args = parser.parse_args()

    rclpy.init()
    navigator = BasicNavigator()

    if args.localizer == 'amcl':
        navigator.setInitialPose(
            make_pose(navigator, args.initial_x, args.initial_y, args.initial_yaw)
        )

    if args.localizer == 'slam_toolbox':
        navigator.waitUntilNav2Active(localizer='bt_navigator')
    else:
        navigator.waitUntilNav2Active(localizer='amcl')

    waypoint_values = args.waypoint if args.waypoint else DEFAULT_WAYPOINTS
    poses = [make_pose(navigator, *waypoint) for waypoint in waypoint_values]
    navigator.followWaypoints(poses)

    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback and hasattr(feedback, 'current_waypoint'):
            navigator.info(f'Current waypoint index: {feedback.current_waypoint}')

    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        navigator.info('Waypoint route complete.')
    elif result == TaskResult.CANCELED:
        navigator.error('Waypoint route was canceled.')
    else:
        navigator.error('Waypoint route failed.')

    navigator.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
