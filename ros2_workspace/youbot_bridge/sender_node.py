import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import socket

class Sender(Node):

    def __init__(self):
        super().__init__('sender_node')
        
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server_address = ('192.168.0.18', 5005) 

        self.joint_states_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.cb_joint_states,
            10)
        
        self.get_logger().info('Sender Node running.')

    def cb_joint_states(self, msg):
        try:
            msg_to_send = ",".join(map(str, msg.position))
            
            self.sock.sendto(msg_to_send.encode(), self.server_address)
            
            self.get_logger().info(f'Sent: {msg_to_send}')
        except Exception as e:
            self.get_logger().error(f'Error with sending: {e}')

def main(args=None):
    rclpy.init(args=args)
    sender = Sender()

    try:
        rclpy.spin(sender)
    except KeyboardInterrupt:
        pass

    sender.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
