import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import socket

class Sender(Node):

    def __init__(self):
        super().__init__('sender_node')
        
        # 1. UDP Kapu (Socket) létrehozása
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.server_address = ('192.168.0.18', 5005) # Windows IP és port

        # 2. Feliratkozás a robot állapotára
        self.joint_states_sub = self.create_subscription(
            JointState,
            '/joint_states', # Ezen jönnek az adatok (pl. MoveIt-ből)
            self.cb_joint_states,
            10)
        
        self.get_logger().info('Sender Node elindult, kapcsolat keresése a Windowssal...')

    def cb_joint_states(self, msg):
        """Ez a függvény fut le minden alkalommal, amikor új szög jön a ROS-tól"""
        try:
            # Csak a pozíciókat vesszük ki (msg.position)
            # Átalakítjuk szöveggé: "0.1,0.2,0.5,..."
            msg_to_send = ",".join(map(str, msg.position))
            
            # Küldés UDP-n keresztül a Windowsnak
            self.sock.sendto(msg_to_send.encode(), self.server_address)
            
            self.get_logger().info(f'Küldve: {msg_to_send}')
        except Exception as e:
            self.get_logger().error(f'Hiba a küldés során: {e}')

def main(args=None):
    rclpy.init(args=args)
    sender = Sender()

    # Ez tartja életben a programot, amíg meg nem állítod (Ctrl+C)
    try:
        rclpy.spin(sender)
    except KeyboardInterrupt:
        pass

    sender.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()