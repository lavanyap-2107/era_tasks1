import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from std_msgs.msg import Bool
from std_srvs.srv import SetBool

import random


class MockPublisher(Node):

    def __init__(self):

        super().__init__('mock_publisher')

        # Joint state publisher
        self.joint_pub = self.create_publisher(
            JointState,
            '/joint_states',
            10
        )

        # Recording status publisher
        self.recording_pub = self.create_publisher(
            Bool,
            '/leader/recording',
            10
        )

        # Service
        self.service = self.create_service(
            SetBool,
            '/set_recording',
            self.recording_callback
        )

        # Timer
        self.timer = self.create_timer(
            0.5,
            self.publish_joint_states
        )

        self.recording = False

    def recording_callback(self, request, response):

        self.recording = request.data

        status_msg = Bool()
        status_msg.data = self.recording

        self.recording_pub.publish(status_msg)

        response.success = True
        response.message = f'Recording set to {self.recording}'

        self.get_logger().info(response.message)

        return response

    def publish_joint_states(self):

        msg = JointState()

        theta1 = random.uniform(-3.14, 3.14)
        theta2 = random.uniform(-1.57, 1.57)
        theta3 = random.uniform(-1.57, 1.57)

        msg.position = [theta1, theta2, theta3]

        self.joint_pub.publish(msg)
        status_msg = Bool()
        status_msg.data = self.recording

        self.recording_pub.publish(status_msg)

        self.get_logger().info(
            f'Publishing: {msg.position}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = MockPublisher()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()