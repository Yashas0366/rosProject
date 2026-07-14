import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__("Py__test")
        self.get_logger().info("Hello world")

def main(args=None):
    rclpy.init(args=args)
    node=Node("Py__test")
    node.get_logger().info("Hello world")
    rclpy.spin(node)
    rclpy.shutdown()

if  __name__=="__main__":
    main()