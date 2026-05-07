import rclpy
from rclpy.node import Node
import socket
from sensor_msgs.msg import JointState

class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server_address = ('192.168.0.18', 5005) 
        
        self.publisher = self.create_publisher(JointState, '/joint_states', 10)
        
        self.positions = [
            [1.275, 0.0, -2.466, 0.696, 0.0],
            [2.232, 0.219, -2.466, 0.696, 0.0],
            [2.997, 0.0, -2.83, 0.696, 0.0],
            [3.891, 0.0, -3.278, 0.735, 0.0],
            [1.116, 2.691, -1.541, 2.282, 0.0]
        ]
        
        self.current_position = [0.0, 0.0, 0.0, 0.0, 0.0]
        self.start_position = list(self.current_position) 
        self.target_idx = 0
        
        self.progress = 0.0        
        self.step_speed = 0.005    

        self.timer = self.create_timer(0.01, self.update_position)
        self.get_logger().info("Robot Controller initialized. Starting trajectory...")

    def update_position(self):
        target_position = self.positions[self.target_idx]
        
        for i in range(5):
            self.current_position[i] = self.start_position[i] + self.progress * (target_position[i] - self.start_position[i])
            
        self.progress += self.step_speed
        
        if self.progress >= 1.0:
            self.progress = 0.0
            self.current_position = list(target_position)
            self.start_position = list(self.current_position)
            
            self.get_logger().info(f'Reached waypoint {self.target_idx + 1}/{len(self.positions)}')
            
            self.target_idx = (self.target_idx + 1) % len(self.positions)
            
        self.publish_and_send()
        
    def publish_and_send(self):
        string_pos = ",".join(map(lambda x: f"{x:.4f}", self.current_position))
        self.sock.sendto(string_pos.encode(), self.server_address)
        
        joint_msg = JointState()
        joint_msg.header.stamp = self.get_clock().now().to_msg()
        joint_msg.name = [
            'arm_joint_1', 'arm_joint_2', 'arm_joint_3', 'arm_joint_4', 'arm_joint_5',
            'wheel_joint_fl', 'wheel_joint_fr', 'wheel_joint_bl', 'wheel_joint_br',
            'gripper_finger_joint_l', 'gripper_finger_joint_r'
        ]
        joint_msg.position = self.current_position + [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        self.publisher.publish(joint_msg)

def main(args=None):
    rclpy.init(args=args)
    node = RobotController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
    
if __name__ == '__main__':
    main()