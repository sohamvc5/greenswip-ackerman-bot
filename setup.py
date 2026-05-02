import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'ackerman_bot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Path to your launch files
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        # Path to your URDF/XACRO files[cite: 2]
        (os.path.join('share', package_name, 'urdf'), glob(os.path.join('urdf', '*.xacro'))),
        # Path to your Gazebo World files[cite: 3]
        (os.path.join('share', package_name, 'worlds'), glob(os.path.join('worlds', '*.sdf'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sc05',
    maintainer_email='sohamvchaudhari@gmail.com',
    description='Greenswip Robotics Internship Assignment - Ackerman Perception-to-Action',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'vision_node = ackerman_bot.vision_node:main',
            'control_node = ackerman_bot.control_node:main',
            # We will add your perception and control nodes here later
        ],
    },
)