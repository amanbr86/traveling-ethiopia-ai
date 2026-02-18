# Traveling Ethiopia AI Search Project

Course Project for Artificial Intelligence: Principles and Techniques  
Addis Ababa University – AI Graduate Program

## Project Structure

- `main.py`                    → Runs Questions 1–4 (BFS, DFS, UCS, Custom UCS, A*, MiniMax)
- `algorithms/`                → Search algorithm implementations
- `graphs/`                    → Graph definitions for Figures 1–5
- `Gazebo/ros_gazebo/`         → ROS + Gazebo files for Question 5 (robot navigation)

## How to Run Questions 1–4 (Python part)

```bash
git clone https://github.com/amanbr86/traveling-ethiopia-ai.git
cd traveling-ethiopia-ai
python3 main.py



# Build workspace (assuming catkin_ws is set up and ros_gazebo symlinked)
cd ~/catkin_ws
catkin_make
source devel/setup.bash

# Terminal 1
roscore

# Terminal 2
roslaunch ros_gazebo robot.launch

# Terminal 3
rosrun ros_gazebo robot_search.py
