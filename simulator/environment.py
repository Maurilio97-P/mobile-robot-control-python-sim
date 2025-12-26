"""
Environment and obstacles for the simulator.
"""

import numpy as np


class CircleObstacle:
    """Circular obstacle."""

    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius

    def contains_point(self, x, y):
        """Check if point is inside obstacle."""
        dx = x - self.x
        dy = y - self.y
        return (dx**2 + dy**2) < self.radius**2

    def distance_to_point(self, x, y):
        """Distance from point to obstacle edge."""
        dx = x - self.x
        dy = y - self.y
        dist_to_center = np.sqrt(dx**2 + dy**2)
        return dist_to_center - self.radius


class RectangleObstacle:
    """Rectangular obstacle."""

    def __init__(self, x, y, width, height):
        self.x = x  # Center x
        self.y = y  # Center y
        self.width = width
        self.height = height

    def contains_point(self, x, y):
        """Check if point is inside obstacle."""
        half_w = self.width / 2
        half_h = self.height / 2
        return (abs(x - self.x) < half_w and
                abs(y - self.y) < half_h)

    def distance_to_point(self, x, y):
        """Approximate distance to obstacle edge."""
        # Simplified: distance to center minus half diagonal
        dx = x - self.x
        dy = y - self.y
        dist_to_center = np.sqrt(dx**2 + dy**2)
        half_diagonal = np.sqrt(self.width**2 + self.height**2) / 2
        return dist_to_center - half_diagonal


class World:
    """
    Simulation world containing obstacles and goal.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.obstacles = []
        self.goal = None

    def add_obstacle(self, obstacle):
        """Add an obstacle to the world."""
        self.obstacles.append(obstacle)

    def remove_obstacle(self, index):
        """Remove obstacle by index."""
        if 0 <= index < len(self.obstacles):
            del self.obstacles[index]

    def clear_obstacles(self):
        """Remove all obstacles."""
        self.obstacles = []

    def set_goal(self, x, y):
        """Set goal position."""
        self.goal = np.array([x, y])

    def is_in_bounds(self, x, y):
        """Check if point is within world bounds."""
        return 0 <= x <= self.width and 0 <= y <= self.height

    def is_collision(self, x, y, robot_radius=0.15):
        """Check if point collides with any obstacle."""
        for obs in self.obstacles:
            if isinstance(obs, CircleObstacle):
                if obs.distance_to_point(x, y) < robot_radius:
                    return True
            elif isinstance(obs, RectangleObstacle):
                if obs.contains_point(x, y):
                    return True
        return False

    def get_obstacle_at(self, x, y):
        """Get obstacle at point, or None."""
        for i, obs in enumerate(self.obstacles):
            if isinstance(obs, CircleObstacle):
                dx = x - obs.x
                dy = y - obs.y
                if (dx**2 + dy**2) < obs.radius**2:
                    return i
            elif isinstance(obs, RectangleObstacle):
                if obs.contains_point(x, y):
                    return i
        return None
