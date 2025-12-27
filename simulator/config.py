"""
Configuration constants for the mobile robot simulator.
"""

# Display settings
WINDOW_WIDTH = 1600  # Increased for GUI panel
WINDOW_HEIGHT = 900  # Control panel now scrollable
FPS = 60

# GUI Panel
GUI_PANEL_WIDTH = 280
GUI_PANEL_X = WINDOW_WIDTH - GUI_PANEL_WIDTH  # Right side

# World settings
WORLD_WIDTH = 12.0   # meters
WORLD_HEIGHT = 8.0   # meters
PIXELS_PER_METER = 100

# Robot physical parameters
ROBOT_RADIUS = 0.15       # meters (for visualization)
WHEEL_RADIUS = 0.05       # meters
WHEELBASE = 0.3           # meters (distance between wheels)
MAX_VELOCITY = 1.0        # m/s
MAX_ANGULAR_VEL = 2.0     # rad/s

# Odometry noise
ENCODER_NOISE_STD = 1.0   # encoder ticks std deviation
TICKS_PER_REV = 360       # encoder resolution

# Controller parameters
# Distance controller mode
USE_DISTANCE_CONTROLLER = False  # False = constant velocity, True = PD controller
CONSTANT_VELOCITY = 0.5   # m/s (used when USE_DISTANCE_CONTROLLER = False)

# Distance controller (controls linear velocity v)
KP_DISTANCE = 0.5         # Proportional gain for distance
KD_DISTANCE = 0.0         # Derivative gain for distance (damping)

# Heading controller (PID controls angular velocity omega)
KP_ANGLE = 2.0            # Proportional gain for heading
KI_ANGLE = 0.0            # Integral gain for heading
KD_ANGLE = 0.5            # Derivative gain for heading

# Goal threshold settings
USE_GOAL_THRESHOLD = True  # Enable/disable goal threshold (deadband) - Default ON
GOAL_THRESHOLD = 0.1      # meters (how close to goal = success)
ANGLE_THRESHOLD = 0.1     # radians

# Visualization
TRAJECTORY_LENGTH = 500   # number of points to keep
SHOW_ODOMETRY = True
SHOW_SENSORS = True  # Show range sensor rays

# Sensors
NUM_SENSORS = 8           # Number of range sensors around robot
SENSOR_MAX_RANGE = 2.5    # meters

# Colors (R, G, B)
COLOR_BACKGROUND = (240, 240, 245)
COLOR_GRID = (200, 200, 210)
COLOR_ROBOT_TRUE = (50, 100, 200)
COLOR_ROBOT_ODOM = (200, 50, 50)
COLOR_TRAJECTORY_TRUE = (100, 150, 255)
COLOR_TRAJECTORY_ODOM = (255, 100, 100)
COLOR_GOAL = (50, 200, 50)
COLOR_OBSTACLE = (100, 100, 100)
COLOR_TEXT = (30, 30, 30)
COLOR_SENSOR_RAY = (255, 200, 0)
