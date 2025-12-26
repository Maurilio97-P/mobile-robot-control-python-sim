"""
Differential Drive Robot Model

A mobile robot with two independently controlled wheels.
"""

import numpy as np


class DifferentialDriveRobot:
    """
    Differential drive mobile robot with forward kinematics.

    The robot has two wheels (left and right) that can be controlled
    independently. Motion is determined by the velocities of these wheels.

    State: [x, y, phi]
        x   : X position (m)
        y   : Y position (m)
        phi : Heading angle (rad)

    Parameters
    ----------
    x : float, optional
        Initial x position in meters (default: 0.0)
    y : float, optional
        Initial y position in meters (default: 0.0)
    phi : float, optional
        Initial heading angle in radians (default: 0.0)
    R : float, optional
        Wheel radius in meters (default: 0.05)
    L : float, optional
        Distance between wheels (wheelbase) in meters (default: 0.3)

    Attributes
    ----------
    state : ndarray
        Current robot state [x, y, phi]
    R : float
        Wheel radius
    L : float
        Wheelbase (distance between wheels)
    history : list
        History of states for trajectory plotting

    Examples
    --------
    >>> robot = DifferentialDriveRobot(x=0, y=0, phi=0)
    >>> robot.update(v_r=0.5, v_l=0.5, dt=0.01)  # Move straight
    >>> position = robot.get_position()
    >>> print(f"Position: {position}")
    """

    def __init__(self, x=0.0, y=0.0, phi=0.0, R=0.05, L=0.3):
        # State vector: [x, y, phi]
        self.state = np.array([x, y, phi], dtype=float)

        # Physical parameters
        self.R = R  # Wheel radius (m)
        self.L = L  # Wheelbase (m)

        # Trajectory history
        self.history = [self.state.copy()]

    def forward_kinematics(self, v_r, v_l):
        """
        Compute state derivatives from wheel velocities.

        Implements the forward kinematics equations:
            ẋ = (v_r + v_l)/2 * cos(φ)
            ẏ = (v_r + v_l)/2 * sin(φ)
            φ̇ = (v_r - v_l)/L

        Parameters
        ----------
        v_r : float
            Right wheel linear velocity (m/s)
        v_l : float
            Left wheel linear velocity (m/s)

        Returns
        -------
        state_dot : ndarray
            State derivatives [ẋ, ẏ, φ̇]
        """
        x, y, phi = self.state

        # Average velocity (forward/backward)
        v_avg = 0.5 * (v_r + v_l)

        # Velocity difference (rotation)
        v_diff = v_r - v_l

        # Forward kinematics
        x_dot = v_avg * np.cos(phi)
        y_dot = v_avg * np.sin(phi)
        phi_dot = v_diff / self.L

        return np.array([x_dot, y_dot, phi_dot])

    def update(self, v_r, v_l, dt):
        """
        Update robot state using Euler integration.

        Parameters
        ----------
        v_r : float
            Right wheel velocity (m/s)
        v_l : float
            Left wheel velocity (m/s)
        dt : float
            Time step (seconds)
        """
        # Compute derivatives
        state_dot = self.forward_kinematics(v_r, v_l)

        # Euler integration: x(t+dt) = x(t) + ẋ*dt
        self.state += state_dot * dt

        # Normalize angle to [-π, π]
        self.state[2] = np.arctan2(np.sin(self.state[2]), np.cos(self.state[2]))

        # Store in history
        self.history.append(self.state.copy())

    def get_position(self):
        """
        Get current position.

        Returns
        -------
        position : ndarray
            Current [x, y] coordinates (m)
        """
        return self.state[:2]

    def get_heading(self):
        """
        Get current heading angle.

        Returns
        -------
        phi : float
            Current heading angle in radians
        """
        return self.state[2]

    def get_trajectory(self):
        """
        Get full trajectory history.

        Returns
        -------
        trajectory : ndarray
            Array of shape (n_steps, 3) containing [x, y, phi] at each timestep
        """
        return np.array(self.history)

    def reset(self, x=0.0, y=0.0, phi=0.0):
        """
        Reset robot to a new state.

        Parameters
        ----------
        x : float, optional
            New x position (m)
        y : float, optional
            New y position (m)
        phi : float, optional
            New heading angle (rad)
        """
        self.state = np.array([x, y, phi], dtype=float)
        self.history = [self.state.copy()]

    def inverse_kinematics(self, v, omega):
        """
        Compute wheel velocities from desired linear and angular velocities.

        This is the inverse of forward kinematics - useful for controllers
        that specify desired motion in terms of (v, ω).

        Equations:
            v_r = v + (L/2)*ω
            v_l = v - (L/2)*ω

        Parameters
        ----------
        v : float
            Desired linear velocity (m/s)
        omega : float
            Desired angular velocity (rad/s)

        Returns
        -------
        v_r, v_l : tuple of float
            Required right and left wheel velocities (m/s)
        """
        v_r = v + (self.L / 2.0) * omega
        v_l = v - (self.L / 2.0) * omega

        return v_r, v_l

    def __repr__(self):
        """String representation of the robot."""
        x, y, phi = self.state
        return (f"DifferentialDriveRobot(x={x:.3f}, y={y:.3f}, "
                f"phi={phi:.3f}, R={self.R}, L={self.L})")
