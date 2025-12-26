"""
Mobile Robots Control Library

Open-source Python implementation for learning mobile robot control theory.
Based on Georgia Tech's "Control of Mobile Robots" course.
"""

__version__ = "0.1.0"

# Import main classes for easy access
from .models.differential_drive import DifferentialDriveRobot
from .models.unicycle import UnicycleRobot

__all__ = [
    'DifferentialDriveRobot',
    'UnicycleRobot',
]
