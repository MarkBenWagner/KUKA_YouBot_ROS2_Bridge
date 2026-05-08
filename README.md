# KUKA YouBot
<img width="40" height="40" alt="image" src="https://github.com/user-attachments/assets/c3600417-d44c-4217-9a5b-9e6c3b8e515e" />

*Distributed ROS2 & Windows Integration System*

## Key Features
* **Cross-Platform Architecture:** A WSL ROS2 network communicates with a native Windows environment.
* **Real-Time UDP Communication:** Custom-built, low-latency UDP bridge enabling communication between ROS 2 nodes and the hardware.
* **Linear Interpolation (LERP):** Integrated 100Hz motion-planning algorithm providing smooth transitions between waypoints.
* **3D Visualization (RViz2):** Synchronized, real-time movement of both the physical robot and the simulated 3D model.

## Tech Stack
* **Framework:** ROS2 (Jazzy)
* **Languages:** Python, C++
* **Networking:** UDP sockets, IPv4 port forwarding (WSL2 → Windows)
* **Mathematics:** Kinematic state machines, LERP (Linear Interpolation)

## System Architecture
1. **RobotController Node (Linux/ROS2):** Calculates trajectories and generates intermediate positions at 100Hz. The generated joint states are published to the `/joint_states` topic (for RViz) and transmitted via UDP to the hardware.

2. **UDP Bridge (Windows):** Receives the byte stream, decodes the data, and invokes the KUKA C++ API to control the real motors.

## How to Run

### Windows Side
1. Navigate to the `windows_driver` directory.
2. Start the bridge:
   ```
   python bridge.py
   ```

### ROS2 (WSL) Side
1. Build the package:
   ```
   colcon build --packages-select youbot_bridge
   ```

2. Source the environment:
   ```
   source install/setup.bash
   ```

3. Launch RViz with the robot model (optional):
   ```
   ros2 launch youbot_description rviz.launch.py
   ```

4. Start the motion planner:
   ```
   ros2 run youbot_bridge smart_controller
   ```
