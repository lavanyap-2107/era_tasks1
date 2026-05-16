from launch import LaunchDescription

from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='data_pipeline',
            executable='mock_publisher',
            output='screen'
        ),

        Node(
            package='data_pipeline',
            executable='fk_node',
            output='screen'
        ),

        Node(
            package='data_pipeline',
            executable='data_collector',
            output='screen'
        ),

    ])