# Greenswip Robotics Assignment - Ackerman Perception-to-Action

This repository contains a ROS 2 Jazzy package demonstrating a full perception-to-action pipeline for an Ackermann-steered robot in Ignition Gazebo. 

## Features
* **Perception:** OpenCV-based color segmentation via ROS 2 image bridge to identify and isolate the target red box while ignoring decoys.
* **Action:** Proportional controller translating pixel error into Ackerman-constrained Twist commands (strictly forward velocity + steering angle).
* **Robustness:** Dynamically tracks the target even when the environment objects are shuffled during runtime.

## Build Instructions
cd ~/greenswip_ws
colcon build --packages-select ackerman_bot
source install/setup.bash

## Run Instructions
Launch the simulation, vision node, and control node in three separate terminals:

**Terminal 1 (Simulation):**
source install/setup.bash
ros2 launch ackerman_bot sim_launch.py

**Terminal 2 (Perception):**
source install/setup.bash
ros2 run ackerman_bot vision_node

**Terminal 3 (Control):**
source install/setup.bash
ros2 run ackerman_bot control_node
