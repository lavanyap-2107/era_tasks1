import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from geometry_msgs.msg import Point

import math


class FKNode(Node):

    def __init__(self):

        super().__init__('fk_node')

        # Subscriber
        self.subscription = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_state_callback,
            10
        )

        # Publisher
        self.publisher_ = self.create_publisher(
            Point,
            '/end_effector_position',
            10
        )

        # Link lengths
        self.d1 = 1.0
        self.a2 = 1.0
        self.a3 = 1.0

    def joint_state_callback(self, msg):

        # Extract joint angles
        theta1 = msg.position[0]
        theta2 = msg.position[1]
        theta3 = msg.position[2]

        # Forward Kinematics equations

        x = (
            self.a2 * math.cos(theta1 + theta2)
            +
            self.a3 * math.cos(theta1 + theta2 + theta3)
        )

        y = (
            self.a2 * math.sin(theta1 + theta2)
            +
            self.a3 * math.sin(theta1 + theta2 + theta3)
        )

        z = self.d1

        # Create Point message
        point_msg = Point()

        point_msg.x = x
        point_msg.y = y
        point_msg.z = z

        # Publish
        self.publisher_.publish(point_msg)

        self.get_logger().info(
            f'EE Position -> x:{x:.2f}, y:{y:.2f}, z:{z:.2f}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = FKNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()