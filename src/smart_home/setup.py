from setuptools import setup

package_name = 'smart_home'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='leen-rhu',
    maintainer_email='leen-rhu@todo.todo',
    description='Smart Home nodes',
    license='Apache License 2.0',
    tests_require=['pytest'],
    data_files=[
    ('share/' + package_name + '/launch', ['launch/security_system.launch.py'])
    ],
    entry_points={
        'console_scripts': [
            'manual_light_node = smart_home.manual_light_node:main',
            'light_control_node = smart_home.light_control_node:main',
            'temperature_control_node= smart_home.temperature_control_node:main',
            'climate_change_node = smart_home.climate_change_node:main',
            'security_node = smart_home.security_node:main',
            'arm_disarm_node = smart_home.arm_disarm_node:main'

        ],
    },
)
