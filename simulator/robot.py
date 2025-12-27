"""
Mobile robot models with odometry.
"""

import numpy as np
from config import WHEEL_RADIUS, WHEELBASE, ENCODER_NOISE_STD, TICKS_PER_REV


class DifferentialDriveRobot:
    """
    Differential drive mobile robot.

    State: [x, y, phi] (position and heading)
    Controls: [v_r, v_l] (right and left wheel velocities)
    """

    def __init__(self, x=0.0, y=0.0, phi=0.0):
        self.state = np.array([x, y, phi], dtype=float)
        self.R = WHEEL_RADIUS
        self.L = WHEELBASE

        # Trajectory history
        self.trajectory = [self.state.copy()]

    def forward_kinematics(self, v_r, v_l):
        """
        Compute state derivatives from wheel velocities.

        Returns: [x_dot, y_dot, phi_dot]
        """
        x, y, phi = self.state

        v_avg = 0.5 * (v_r + v_l)
        omega = (v_r - v_l) / self.L

        x_dot = v_avg * np.cos(phi)
        y_dot = v_avg * np.sin(phi)
        phi_dot = omega

        return np.array([x_dot, y_dot, phi_dot])

    def update(self, v_r, v_l, dt):
        """Update robot state using Euler integration."""
        state_dot = self.forward_kinematics(v_r, v_l)
        self.state += state_dot * dt

        # Normalize angle to [-π, π]
        self.state[2] = np.arctan2(np.sin(self.state[2]), np.cos(self.state[2]))

        # Store trajectory (limit to prevent unbounded growth)
        from config import TRAJECTORY_LENGTH
        self.trajectory.append(self.state.copy())
        if len(self.trajectory) > TRAJECTORY_LENGTH:
            self.trajectory.pop(0)

    def get_position(self):
        """Return (x, y) position."""
        return self.state[0], self.state[1]

    def get_heading(self):
        """Return heading angle (radians)."""
        return self.state[2]

    def get_state(self):
        """Return full state [x, y, phi]."""
        return self.state.copy()

    def reset(self, x=0.0, y=0.0, phi=0.0):
        """Reset robot to new position."""
        self.state = np.array([x, y, phi], dtype=float)
        self.trajectory = [self.state.copy()]


class WheelEncoder:
    """Simulates a wheel encoder with noise."""

    def __init__(self, radius=WHEEL_RADIUS, ticks_per_rev=TICKS_PER_REV, noise_std=ENCODER_NOISE_STD):
        self.R = radius
        self.ticks_per_rev = ticks_per_rev
        self.noise_std = noise_std
        self.total_ticks = 0

    def measure(self, velocity, dt):
        """
        Measure wheel rotation over timestep.

        Returns: encoder ticks (with noise)
        """
        # Distance traveled
        distance = velocity * dt

        # Convert to ticks
        revolutions = distance / (2 * np.pi * self.R)
        true_ticks = revolutions * self.ticks_per_rev

        # Add noise
        noise = np.random.normal(0, self.noise_std)
        measured_ticks = int(round(true_ticks + noise))

        self.total_ticks += measured_ticks
        return measured_ticks

    def ticks_to_distance(self, ticks):
        """Convert ticks to distance traveled."""
        revolutions = ticks / self.ticks_per_rev
        distance = revolutions * 2 * np.pi * self.R
        return distance


class RobotWithOdometry:
    """
    Robot with noisy odometry estimation.

    Maintains both true state and odometry estimate.
    """

    def __init__(self, x=0.0, y=0.0, phi=0.0, encoder_noise=ENCODER_NOISE_STD):
        # True robot
        self.robot = DifferentialDriveRobot(x, y, phi)

        # Odometry estimate
        self.odom_state = np.array([x, y, phi], dtype=float)
        self.odom_trajectory = [self.odom_state.copy()]

        # Encoders
        self.encoder_R = WheelEncoder(noise_std=encoder_noise)
        self.encoder_L = WheelEncoder(noise_std=encoder_noise)

    def update(self, v_r, v_l, dt):
        """Update both true state and odometry estimate."""
        # Update true robot
        self.robot.update(v_r, v_l, dt)

        # Measure with encoders
        ticks_r = self.encoder_R.measure(v_r, dt)
        ticks_l = self.encoder_L.measure(v_l, dt)

        # Estimate velocities from encoders
        dist_r = self.encoder_R.ticks_to_distance(ticks_r)
        dist_l = self.encoder_L.ticks_to_distance(ticks_l)

        v_r_est = dist_r / dt if dt > 0 else 0
        v_l_est = dist_l / dt if dt > 0 else 0

        # Update odometry
        v_avg = 0.5 * (v_r_est + v_l_est)
        omega = (v_r_est - v_l_est) / self.robot.L

        x_odom, y_odom, phi_odom = self.odom_state

        self.odom_state[0] += v_avg * np.cos(phi_odom) * dt
        self.odom_state[1] += v_avg * np.sin(phi_odom) * dt
        self.odom_state[2] += omega * dt

        # Normalize odometry angle
        self.odom_state[2] = np.arctan2(np.sin(self.odom_state[2]),
                                       np.cos(self.odom_state[2]))

        # Store odometry trajectory (limit to prevent unbounded growth)
        from config import TRAJECTORY_LENGTH
        self.odom_trajectory.append(self.odom_state.copy())
        if len(self.odom_trajectory) > TRAJECTORY_LENGTH:
            self.odom_trajectory.pop(0)

    def get_true_state(self):
        """Return true robot state."""
        return self.robot.get_state()

    def get_odom_state(self):
        """Return odometry estimate."""
        return self.odom_state.copy()

    def get_error(self):
        """Return odometry error magnitude."""
        true_pos = self.robot.get_position()
        odom_pos = self.odom_state[:2]
        return np.linalg.norm(np.array(true_pos) - odom_pos)

    def reset(self, x=0.0, y=0.0, phi=0.0):
        """Reset both robot and odometry."""
        self.robot.reset(x, y, phi)
        self.odom_state = np.array([x, y, phi], dtype=float)
        self.odom_trajectory = [self.odom_state.copy()]
        self.encoder_R.total_ticks = 0
        self.encoder_L.total_ticks = 0
