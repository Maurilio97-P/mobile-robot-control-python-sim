"""
Robot controllers for various behaviors.
"""

import numpy as np
import config
from config import KP_DISTANCE, KP_ANGLE, KI_ANGLE, KD_ANGLE, GOAL_THRESHOLD, WHEELBASE


class PIDController:
    """Simple PID controller."""

    def __init__(self, Kp, Ki, Kd):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.integral = 0.0
        self.prev_error = 0.0
        # Diagnostic terms
        self.P_term = 0.0
        self.I_term = 0.0
        self.D_term = 0.0

    def update(self, error, dt):
        """Compute PID output."""
        # Proportional
        P = self.Kp * error

        # Integral
        self.integral += error * dt
        I = self.Ki * self.integral

        # Derivative
        if dt > 0:
            derivative = (error - self.prev_error) / dt
        else:
            derivative = 0
        D = self.Kd * derivative

        self.prev_error = error

        # Store components for diagnostics
        self.P_term = P
        self.I_term = I
        self.D_term = D

        return P + I + D

    def reset(self):
        """Reset integral and derivative terms."""
        self.integral = 0.0
        self.prev_error = 0.0


class GoToGoalController:
    """
    Go-to-goal controller using unicycle model.

    Uses TWO controllers:
    1. Distance controller: Controls linear velocity (v) based on distance to goal
    2. Heading controller: PID controls angular velocity (omega) based on heading error
    """

    def __init__(self):
        self.goal = None
        self.angle_pid = PIDController(KP_ANGLE, KI_ANGLE, KD_ANGLE)
        self.at_goal = False

        # Distance controller parameters
        self.kp_distance = KP_DISTANCE
        self.kd_distance = config.KD_DISTANCE
        self.prev_distance = 0.0

        # Diagnostic values for distance controller
        self.distance_P_term = 0.0
        self.distance_D_term = 0.0
        self.distance_error = 0.0

    def set_goal(self, x, y):
        """Set target position."""
        self.goal = np.array([x, y])
        self.angle_pid.reset()
        self.at_goal = False
        self.prev_distance = 0.0

    def compute_control(self, robot_state, dt):
        """
        Compute control inputs (v, omega) to reach goal.

        Uses TWO separate controllers:
        1. Distance Controller: v = Kp_dist × distance + Kd_dist × d(distance)/dt
        2. Heading Controller: omega = PID(heading_error)

        Args:
            robot_state: [x, y, phi]
            dt: time step

        Returns:
            (v, omega): linear and angular velocities
        """
        if self.goal is None:
            return 0.0, 0.0

        x, y, phi = robot_state

        # Vector to goal
        dx = self.goal[0] - x
        dy = self.goal[1] - y

        # Distance to goal (ERROR for distance controller)
        distance = np.sqrt(dx**2 + dy**2)
        self.distance_error = distance

        # Check if at goal (optional threshold)
        if config.USE_GOAL_THRESHOLD and distance < GOAL_THRESHOLD:
            self.at_goal = True
            return 0.0, 0.0

        # ===== DISTANCE CONTROLLER (controls v) =====
        if config.USE_DISTANCE_CONTROLLER:
            # PD Controller mode - smooth approach (slows down as it gets closer)
            # Proportional term
            P_dist = self.kp_distance * distance
            self.distance_P_term = P_dist

            # Derivative term (rate of change of distance)
            if dt > 0:
                distance_rate = (distance - self.prev_distance) / dt
            else:
                distance_rate = 0.0
            D_dist = self.kd_distance * (-distance_rate)  # Negative because distance decreasing
            self.distance_D_term = D_dist

            self.prev_distance = distance

            # Distance controller output
            v = P_dist + D_dist
            v = np.clip(v, 0, config.MAX_VELOCITY)
        else:
            # Constant velocity mode - abrupt stop at goal
            v = config.CONSTANT_VELOCITY
            # Zero out diagnostic terms for display
            self.distance_P_term = 0.0
            self.distance_D_term = 0.0

        # ===== HEADING CONTROLLER (PID controls omega) =====
        # Desired heading (angle to goal)
        desired_heading = np.arctan2(dy, dx)

        # Heading error (normalize to [-π, π])
        heading_error = desired_heading - phi
        heading_error = np.arctan2(np.sin(heading_error), np.cos(heading_error))

        # Heading controller output (PID)
        omega = self.angle_pid.update(heading_error, dt)
        omega = np.clip(omega, -config.MAX_ANGULAR_VEL, config.MAX_ANGULAR_VEL)

        # Slow down when turning sharply
        if abs(heading_error) > np.pi / 4:
            v *= 0.3

        return v, omega

    def is_at_goal(self):
        """Check if robot reached goal."""
        return self.at_goal


def unicycle_to_differential(v, omega, L=WHEELBASE):
    """
    Convert unicycle velocities (v, ω) to differential drive (v_r, v_l).

    Args:
        v: linear velocity (m/s)
        omega: angular velocity (rad/s)
        L: wheelbase (m)

    Returns:
        (v_r, v_l): right and left wheel velocities
    """
    v_r = v + (L / 2.0) * omega
    v_l = v - (L / 2.0) * omega
    return v_r, v_l


def differential_to_unicycle(v_r, v_l, L=WHEELBASE):
    """
    Convert differential drive (v_r, v_l) to unicycle (v, ω).

    Args:
        v_r: right wheel velocity (m/s)
        v_l: left wheel velocity (m/s)
        L: wheelbase (m)

    Returns:
        (v, omega): linear and angular velocities
    """
    v = 0.5 * (v_r + v_l)
    omega = (v_r - v_l) / L
    return v, omega


class ObstacleAvoidController:
    """
    Reactive obstacle avoidance using potential fields.

    Turns away from nearby obstacles.
    """

    def __init__(self, safe_distance=0.5):
        self.safe_distance = safe_distance

    def compute_control(self, robot_state, sensor_readings, dt):
        """
        Compute control to avoid obstacles.

        Args:
            robot_state: [x, y, phi]
            sensor_readings: array of distances from range sensors
            dt: time step

        Returns:
            (v, omega): linear and angular velocities
        """
        if sensor_readings is None or len(sensor_readings) == 0:
            return 0.5, 0.0

        # Find closest obstacle
        min_dist = np.min(sensor_readings)
        min_idx = np.argmin(sensor_readings)

        # If no close obstacles, move forward
        if min_dist > self.safe_distance:
            return 0.5, 0.0

        # Obstacle detected! Turn away
        num_sensors = len(sensor_readings)
        obstacle_angle = (2 * np.pi * min_idx) / num_sensors

        # Turn away from obstacle
        # If obstacle is on right (angle > π), turn left (positive omega)
        # If obstacle is on left (angle < π), turn right (negative omega)
        if obstacle_angle > np.pi:
            omega = 1.5  # Turn left
        else:
            omega = -1.5  # Turn right

        # Slow down when avoiding
        v = 0.2
        omega = np.clip(omega, -config.MAX_ANGULAR_VEL, config.MAX_ANGULAR_VEL)

        return v, omega


class WallFollowController:
    """
    Wall following behavior.

    Maintains a fixed distance from a wall on the robot's side.
    """

    def __init__(self, desired_distance=0.5, side='left'):
        self.desired_distance = desired_distance
        self.side = side  # 'left' or 'right'
        self.distance_pid = PIDController(1.0, 0.0, 0.2)

    def compute_control(self, robot_state, sensor_readings, dt):
        """
        Compute control to follow a wall.

        Args:
            robot_state: [x, y, phi]
            sensor_readings: array of distances from range sensors
            dt: time step

        Returns:
            (v, omega): linear and angular velocities
        """
        if sensor_readings is None or len(sensor_readings) == 0:
            return 0.3, 0.0

        num_sensors = len(sensor_readings)

        # Get sensor on the side we want to follow
        if self.side == 'left':
            # Left side is around index num_sensors//4
            side_idx = num_sensors // 4
        else:
            # Right side is around index 3*num_sensors//4
            side_idx = 3 * num_sensors // 4

        wall_distance = sensor_readings[side_idx]

        # PID control to maintain distance
        error = self.desired_distance - wall_distance
        omega = self.distance_pid.update(error, dt)
        omega = np.clip(omega, -config.MAX_ANGULAR_VEL, config.MAX_ANGULAR_VEL)

        # Move forward at constant speed
        v = 0.4

        return v, omega


class ManualController:
    """
    Manual control using keyboard.
    """

    def __init__(self):
        self.v = 0.0
        self.omega = 0.0

    def set_velocities(self, v, omega):
        """Set velocities from keyboard input."""
        self.v = v
        self.omega = omega

    def compute_control(self, robot_state, dt):
        """Return current manual velocities."""
        return self.v, self.omega


class HybridController:
    """
    Hybrid behavior arbiter.

    Switches between behaviors based on sensor readings:
    - If obstacle close: Avoid
    - If goal exists and path clear: Go-to-goal
    - Otherwise: Stop
    """

    def __init__(self):
        self.go_to_goal = GoToGoalController()
        self.avoid_obstacles = ObstacleAvoidController(safe_distance=0.6)
        self.current_behavior = "Go-to-Goal"
        self.obstacle_threshold = 0.8  # meters

    def set_goal(self, x, y):
        """Set goal for go-to-goal behavior."""
        self.go_to_goal.set_goal(x, y)

    def compute_control(self, robot_state, sensor_readings, dt):
        """
        Compute control using behavior arbitration.

        Priority:
        1. Obstacle avoidance (safety first!)
        2. Go-to-goal (if path clear)
        3. Stop

        Returns:
            (v, omega): linear and angular velocities
        """
        # Check for nearby obstacles
        if sensor_readings is not None and len(sensor_readings) > 0:
            min_dist = np.min(sensor_readings)

            # Priority 1: Avoid obstacles if too close
            if min_dist < self.obstacle_threshold:
                self.current_behavior = "Avoid Obstacles"
                return self.avoid_obstacles.compute_control(robot_state, sensor_readings, dt)

        # Priority 2: Go to goal if no obstacles
        if self.go_to_goal.goal is not None:
            self.current_behavior = "Go-to-Goal"
            return self.go_to_goal.compute_control(robot_state, dt)

        # Default: Stop
        self.current_behavior = "Idle"
        return 0.0, 0.0

    def get_current_behavior(self):
        """Return name of currently active behavior."""
        return self.current_behavior
