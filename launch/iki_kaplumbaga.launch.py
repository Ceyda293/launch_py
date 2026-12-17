import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    yaml_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'iki_kaplumbaga.yaml'
    )

    return LaunchDescription([
        DeclareLaunchArgument('hiz1', default_value='2.0'),
        DeclareLaunchArgument('hiz2', default_value='1.0'),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim',
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim',
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[
                yaml_dosyasi,
                {'linear_x': ParameterValue(LaunchConfiguration('hiz1'), value_type=float)},
            ],
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[
                yaml_dosyasi,
                {'linear_x': ParameterValue(LaunchConfiguration('hiz2'), value_type=float)},
            ],
        ),
    ])
