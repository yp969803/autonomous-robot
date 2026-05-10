#!/usr/bin/env python3
import argparse
import math

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def make_pose(navigator, x, y, yaw):
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()
    pose.pose.position.x = float(x)
    pose.pose.position.y = float(y)
    pose.pose.orientation.z = math.sin(float(yaw) / 2.0)
    pose.pose.orientation.w = math.cos(float(yaw) / 2.0)
    return pose


def main():
    parser = argparse.ArgumentParser(description='Send one autonomous Nav2 goal.')
    parser.add_argument('x', type=float, help='Goal x position in the map frame.')
    parser.add_argument('y', type=float, help='Goal y position in the map frame.')
    parser.add_argument('yaw', type=float, nargs='?', default=0.0, help='Goal heading in radians.')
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
    navigator.goToPose(make_pose(navigator, args.x, args.y, args.yaw))

    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            navigator.info(f'Distance remaining: {feedback.distance_remaining:.2f} m')

    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        navigator.info('Goal reached.')
    elif result == TaskResult.CANCELED:
        navigator.error('Goal was canceled.')
    else:
        navigator.error('Goal failed.')

    navigator.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
