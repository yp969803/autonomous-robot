#!/usr/bin/env python3
import argparse
import os
import subprocess

def main():
    parser = argparse.ArgumentParser(description='Save the current SLAM occupancy grid map.')
    parser.add_argument(
        '-f',
        '--file',
        default='',
        help='Output map basename without extension. Defaults to ./maps/indoor_map.',
    )
    parser.add_argument('--topic', default='/map', help='Map topic to save.')
    parser.add_argument('--format', default='pgm', choices=['pgm', 'png', 'bmp'])
    parser.add_argument('--timeout', type=float, default=10.0, help='Seconds to wait for /map.')
    args = parser.parse_args()

    output_base = args.file
    if not output_base:
        output_base = os.path.join(os.getcwd(), 'maps', 'indoor_map')

    os.makedirs(os.path.dirname(os.path.abspath(output_base)), exist_ok=True)
    env = os.environ.copy()
    env.setdefault('ROS_LOG_DIR', '/tmp')

    command = [
        'ros2',
        'run',
        'nav2_map_server',
        'map_saver_cli',
        '-t',
        args.topic,
        '-f',
        output_base,
        '--fmt',
        args.format,
        '--ros-args',
        '-p',
        f'save_map_timeout:={args.timeout}',
    ]
    subprocess.run(command, check=True, env=env)


if __name__ == '__main__':
    main()
