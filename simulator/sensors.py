"""
Robot sensors for obstacle detection.
"""

import numpy as np


class RangeSensor:
    """
    Simulated range sensor (like LiDAR or ultrasonic).

    Casts a ray from robot position in a given direction
    and returns distance to nearest obstacle.
    """

    def __init__(self, max_range=3.0, angle_offset=0.0):
        """
        Args:
            max_range: Maximum detection range (meters)
            angle_offset: Sensor angle relative to robot heading (radians)
        """
        self.max_range = max_range
        self.angle_offset = angle_offset
        self.last_reading = max_range
        self.last_hit_point = None

    def measure(self, robot_x, robot_y, robot_heading, world):
        """
        Measure distance to nearest obstacle.

        Args:
            robot_x, robot_y: Robot position (meters)
            robot_heading: Robot heading angle (radians)
            world: World object with obstacles

        Returns:
            distance: Distance to nearest obstacle (meters), or max_range if none
        """
        # Sensor direction in world frame
        sensor_angle = robot_heading + self.angle_offset

        # Cast ray
        min_distance = self.max_range
        hit_point = None

        # Sample points along the ray
        num_samples = 50
        for i in range(num_samples):
            dist = (i + 1) * (self.max_range / num_samples)
            test_x = robot_x + dist * np.cos(sensor_angle)
            test_y = robot_y + dist * np.sin(sensor_angle)

            # Check if point hits obstacle
            for obstacle in world.obstacles:
                if hasattr(obstacle, 'contains_point'):
                    if obstacle.contains_point(test_x, test_y):
                        if dist < min_distance:
                            min_distance = dist
                            hit_point = (test_x, test_y)
                        break

        self.last_reading = min_distance
        self.last_hit_point = hit_point
        return min_distance


class RangeSensorArray:
    """
    Array of range sensors around the robot.
    """

    def __init__(self, num_sensors=8, max_range=3.0):
        """
        Args:
            num_sensors: Number of sensors evenly distributed around robot
            max_range: Maximum range for each sensor (meters)
        """
        self.sensors = []

        # Create sensors evenly distributed in a circle
        for i in range(num_sensors):
            angle = (2 * np.pi * i) / num_sensors
            sensor = RangeSensor(max_range, angle)
            self.sensors.append(sensor)

    def measure_all(self, robot_x, robot_y, robot_heading, world):
        """
        Measure all sensors.

        Returns:
            readings: List of distances (meters)
        """
        readings = []
        for sensor in self.sensors:
            distance = sensor.measure(robot_x, robot_y, robot_heading, world)
            readings.append(distance)
        return np.array(readings)

    def get_closest_obstacle(self, robot_x, robot_y, robot_heading, world):
        """
        Get distance and angle to closest obstacle.

        Returns:
            (distance, angle): Distance and relative angle to closest obstacle
                             or (None, None) if no obstacles in range
        """
        readings = self.measure_all(robot_x, robot_y, robot_heading, world)

        min_idx = np.argmin(readings)
        min_dist = readings[min_idx]

        if min_dist >= self.sensors[0].max_range:
            return None, None

        # Angle of sensor that detected closest obstacle
        num_sensors = len(self.sensors)
        sensor_angle = (2 * np.pi * min_idx) / num_sensors

        return min_dist, sensor_angle
