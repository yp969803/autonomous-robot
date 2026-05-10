cmake_minimum_required(VERSION 3.8)
project(indoor_nav_demo)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config launch maps rviz
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS indoor_nav_demo/follow_waypoints.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME follow_waypoints
)

install(PROGRAMS indoor_nav_demo/nav_goal.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME nav_goal
)

install(PROGRAMS indoor_nav_demo/save_map.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME save_map
)

ament_package()
