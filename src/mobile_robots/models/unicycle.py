"""
Unicycle Robot Model

A simplified model where control inputs are linear and angular velocities.
This is mathematically equivalent to a differential drive but easier for control design.
"""

import numpy as np


class UnicycleRobot:
    """
    Unicycle mobile robot model.

    The unicycle model is a simplified representation where the robot
    is controlled directly by linear velocity (v) and angular velocity (ω).

    State: [x, y, phi]
        x   : X position (m)
        y   : Y position (m)
        phi : Heading angle (rad)

    Dynamics:
        ẋ = v * cos(φ)
        ẏ = v * sin(φ)
        φ̇ = ω

    Parameters
    ----------
    x : float, optional
        Initial x position (m)
    y : float, optional
        Initial y position (m)
    phi : float, optional
        Initial heading angle (rad)

    Examples
    --------
    >>> robot = UnicycleRobot(x=0, y=0, phi=0)
    >>> robot.update(v=1.0, omega=0.5, dt=0.01)
    >>> position = robot.get_position()
    """

    def __init__(self, x=0.0, y=0.0, phi=0.0):
        # State: [x, y, phi]
        self.state = np.array([x, y, phi], dtype=float)

        # Trajectory history
        self.history = [self.state.copy()]

    def dynamics(self, v, omega):
        """
        Compute state derivatives from control inputs.

        Parameters
        ----------
        v : float
            Linear velocity (m/s)
        omega : float
            Angular velocity (rad/s)

        Returns
        -------
        state_dot : ndarray
            State derivatives [ẋ, ẏ, φ̇]
        """
        x, y, phi = self.state

        x_dot = v * np.cos(phi)
        y_dot = v * np.sin(phi)
        phi_dot = omega

        return np.array([x_dot, y_dot, phi_dot])

    def update(self, v, omega, dt):
        """
        Update robot state using Euler integration.

        Parameters
        ----------
        v : float
            Linear velocity (m/s)
        omega : float
            Angular velocity (rad/s)
        dt : float
            Time step (s)
        """
        state_dot = self.dynamics(v, omega)
        self.state += state_dot * dt

        # Normalize angle
        self.state[2] = np.arctan2(np.sin(self.state[2]), np.cos(self.state[2]))

        self.history.append(self.state.copy())

    def get_position(self):
        """Return current [x, y] position."""
        return self.state[:2]

    def get_heading(self):
        """Return current heading angle (rad)."""
        return self.state[2]

    def get_trajectory(self):
        """Return full trajectory as ndarray."""
        return np.array(self.history)

    def reset(self, x=0.0, y=0.0, phi=0.0):
        """Reset robot state."""
        self.state = np.array([x, y, phi], dtype=float)
        self.history = [self.state.copy()]

    def __repr__(self):
        x, y, phi = self.state
        return f"UnicycleRobot(x={x:.3f}, y={y:.3f}, phi={phi:.3f})"
