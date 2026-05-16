import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from geometry_msgs.msg import Point
from std_msgs.msg import Bool

import json
from datetime import datetime


class DataCollector(Node):

    def __init__(self):

        super().__init__('data_collector')

        # Subscribers

        self.joint_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_callback,
            10
        )

        self.ee_sub = self.create_subscription(
            Point,
            '/end_effector_position',
            self.ee_callback,
            10
        )

        self.recording_sub = self.create_subscription(
            Bool,
            '/leader/recording',
            self.recording_callback,
            10
        )

        # Variables

        self.recording = False

        self.current_joint_states = None

        self.current_ee_position = None

        self.episode_data = []

    def joint_callback(self, msg):

        self.current_joint_states = list(msg.position)

        self.store_data()

    def ee_callback(self, msg):

        self.current_ee_position = [
            msg.x,
            msg.y,
            msg.z
        ]

        self.store_data()

    def recording_callback(self, msg):

        previous_state = self.recording

        self.recording = msg.data

        self.get_logger().info(
            f'Recording: {self.recording}'
        )

        # Save when recording turns OFF
        if previous_state and not self.recording:

            self.save_episode()

            self.episode_data = []

    def store_data(self):

        if not self.recording:
            return

        if self.current_joint_states is None:
            return

        if self.current_ee_position is None:
            return

        data_point = {

            "joint_states": self.current_joint_states,

            "ee_position": self.current_ee_position
        }

        self.episode_data.append(data_point)

    def save_episode(self):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = f'episode_{timestamp}.json'

        with open(filename, 'w') as f:

            json.dump(
                self.episode_data,
                f,
                indent=4
            )

        print(f'\n========== SAVED {filename} ==========\n') 


def main(args=None):

    rclpy.init(args=args)

    node = DataCollector()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()