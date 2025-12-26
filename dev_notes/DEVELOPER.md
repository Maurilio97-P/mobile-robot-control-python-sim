# Developer Documentation

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Project Structure](#project-structure)
3. [Core Components](#core-components)
4. [Design Patterns](#design-patterns)
5. [Adding New Features](#adding-new-features)
6. [Common Tasks](#common-tasks)
7. [Code Conventions](#code-conventions)
8. [Troubleshooting](#troubleshooting)

---

## Architecture Overview

### System Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         main.py (Simulator)                     │
│  - Game loop (60 FPS)                                          │
│  - Event handling                                              │
│  - Orchestrates all components                                 │
└──────┬──────────────────────────────────────────────┬───────────┘
       │                                              │
       ├──────────────────┬───────────────────────────┤
       │                  │                           │
┌──────▼────────┐  ┌──────▼────────┐         ┌───────▼──────┐
│  Robot Model  │  │  Controllers  │         │     GUI      │
│  (robot.py)   │  │(controllers.py)│        │   (gui.py)   │
├───────────────┤  ├───────────────┤         ├──────────────┤
│ - Physics     │  │ - Behaviors   │         │ - Sliders    │
│ - Kinematics  │  │ - PID control │         │ - Buttons    │
│ - Odometry    │  │ - State machine│        │ - Panel      │
└───────┬───────┘  └───────────────┘         └──────────────┘
        │
┌───────▼──────────┐  ┌────────────────┐   ┌──────────────┐
│    Sensors       │  │  Environment   │   │ Visualization│
│  (sensors.py)    │  │(environment.py)│   │(visualization│
├──────────────────┤  ├────────────────┤   │    .py)      │
│ - Range sensors  │  │ - World bounds │   ├──────────────┤
│ - Ray casting    │  │ - Obstacles    │   │ - Rendering  │
│ - Hit detection  │  │ - Collisions   │   │ - Coordinate │
└──────────────────┘  └────────────────┘   │   transform  │
                                            └──────────────┘
```

### Data Flow

```
User Input → Event Handler → Mode Switch / Goal Set
                            ↓
GUI Sliders → Parameter Update → Controllers / Robot
                            ↓
Sensors → Measure Environment → Sensor Readings
                            ↓
Controller → Compute (v, ω) → Differential Drive
                            ↓
Robot Model → Update State → Odometry
                            ↓
Renderer → Draw Everything → Display
```

---

## Project Structure

```
simulator/
├── main.py              # Entry point, game loop, orchestration
├── config.py            # All configuration constants
├── robot.py             # Robot physics and odometry
├── controllers.py       # Behavior controllers (5 modes)
├── sensors.py           # Range sensor simulation
├── environment.py       # World, obstacles, collisions
├── visualization.py     # Pygame rendering
├── gui.py              # Interactive GUI widgets
├── README.md           # User documentation
└── DEVELOPER.md        # This file
```

---

## Core Components

### 1. **main.py** - Simulator Class

**Responsibilities:**
- Initialize Pygame and all subsystems
- Main game loop (handle events → update → render)
- Coordinate between components
- Mode switching logic

**Key Methods:**
```python
__init__()              # Initialize all components
handle_events()         # Process user input (mouse, keyboard, GUI)
switch_mode()           # Change active behavior controller
update()                # Physics update (sensor → controller → robot)
_apply_gui_parameters() # Apply slider values to controllers
render()                # Draw everything
_draw_status_overlay()  # Top-left info panel
reset()                 # Reset simulation
run()                   # Main game loop
```

**Important Variables:**
- `self.controllers`: Dict of all 5 behavior controllers
- `self.current_mode`: Currently active mode name
- `self.controller`: Reference to active controller
- `self.sensors`: RangeSensorArray instance
- `self.control_panel`: GUI ControlPanel instance

### 2. **robot.py** - Robot Models

**Classes:**

#### `DifferentialDriveRobot`
- Pure physics simulation (ground truth)
- Forward kinematics: `(v_r, v_l) → (x_dot, y_dot, phi_dot)`
- Euler integration
- Trajectory tracking

![](https://lh3.googleusercontent.com/d/1s1FuzjgZcjyFLnEonoQOlvwSpfKefcvL)
![](https://lh3.googleusercontent.com/d/1ESIG5fvOqfMvS9ZMeP7Cyf5oqxz9o25R)

**Key Equations:**
```python
v_avg = 0.5 * (v_r + v_l)
omega = (v_r - v_l) / L
x_dot = v_avg * cos(phi)
y_dot = v_avg * sin(phi)
phi_dot = omega
```

#### `WheelEncoder`
- Simulates encoder hardware
- Adds Gaussian noise to measurements
- Converts: velocity → distance → ticks (with noise)

#### `RobotWithOdometry`
- Wrapper combining true robot + odometry estimate
- Maintains two parallel states:
  - `self.robot.state`: Ground truth (perfect)
  - `self.odom_state`: Estimated from noisy encoders
- Odometry drift accumulates over time

**Usage:**
```python
robot = RobotWithOdometry(x=1.0, y=1.0, phi=0.0, encoder_noise=1.0)
robot.update(v_r, v_l, dt)
true_state = robot.get_true_state()    # [x, y, phi] (perfect)
odom_state = robot.get_odom_state()    # [x, y, phi] (drifts)
```

### 3. **controllers.py** - Behavior Controllers

All controllers follow this interface:
```python
def compute_control(self, robot_state, [sensor_readings], dt):
    """Returns: (v, omega) - linear and angular velocities"""
```

#### Controller Hierarchy

| Controller | Inputs | Use Case |
|------------|--------|----------|
| `GoToGoalController` | `robot_state, dt` | Navigate to (x, y) goal |
| `ObstacleAvoidController` | `robot_state, sensor_readings, dt` | Reactive avoidance |
| `WallFollowController` | `robot_state, sensor_readings, dt` | Follow wall at distance |
| `ManualController` | `robot_state, dt` | Keyboard control |
| `HybridController` | `robot_state, sensor_readings, dt` | **State machine** |

#### State Machine (HybridController)

```
┌─────────────────────────────────────────────┐
│         Hybrid Controller (Arbiter)         │
└───────┬─────────────────────────────────────┘
        │
        ├─ Priority 1: min_dist < 0.8m?
        │              ↓ YES
        │     ┌────────────────────────┐
        │     │  Avoid Obstacles Mode  │
        │     └────────────────────────┘
        │
        ├─ Priority 2: Goal exists && path clear?
        │              ↓ YES
        │     ┌────────────────────────┐
        │     │   Go-to-Goal Mode      │
        │     └────────────────────────┘
        │
        └─ Default:
                  ┌────────────────────────┐
                  │      Idle (Stop)       │
                  └────────────────────────┘
```

**Behavior Priority:** Safety (avoid) > Task (goal) > Idle

#### PID Controller

![](https://i.imgur.com/f7t38ue.png)

Used by `GoToGoalController` and `WallFollowController`:

```python
# PID for heading control
error = desired_heading - current_heading
P = Kp * error
I = Ki * integral
D = Kd * derivative
omega = P + I + D  # Angular velocity output
```

### 4. **sensors.py** - Range Sensors

#### `RangeSensor`
- Simulates LiDAR/ultrasonic sensor
- Ray casting: samples points along ray direction
- Returns distance to nearest obstacle (or max_range)
- Stores `last_hit_point` for visualization

**Ray Casting Algorithm:**
```python
for i in range(num_samples):
    dist = (i + 1) * (max_range / num_samples)
    test_x = robot_x + dist * cos(sensor_angle)
    test_y = robot_y + dist * sin(sensor_angle)

    if obstacle.contains_point(test_x, test_y):
        return dist  # Hit!

return max_range  # No hit
```

#### `RangeSensorArray`
- 8 sensors distributed evenly (360° coverage)
- Sensor angles: `[0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°]`
- Returns array of distances

**Usage:**
```python
sensors = RangeSensorArray(num_sensors=8, max_range=2.5)
readings = sensors.measure_all(x, y, phi, world)
# readings = [2.5, 1.2, 0.8, 2.5, ...]  # meters
```

### 5. **environment.py** - World and Obstacles

#### `World`
- Manages obstacles list
- Goal position
- Bounds checking
- Collision detection

#### Obstacle Types

**CircleObstacle:**
```python
def contains_point(self, x, y):
    dist = sqrt((x - self.x)^2 + (y - self.y)^2)
    return dist <= self.radius
```

**RectangleObstacle:**
```python
def contains_point(self, x, y):
    # Rectangle is centered at (self.x, self.y)
    dx = abs(x - self.x)
    dy = abs(y - self.y)
    return dx <= width/2 and dy <= height/2
```

### 6. **visualization.py** - Rendering

**Coordinate Systems:**

```
World Coordinates (meters)          Screen Coordinates (pixels)
     y ▲                                  0,0 ┌──────────► x
       │                                      │
       │                                      │
       │                                      │
       └──────► x                             ▼ y
```

**Conversion:**
```python
def world_to_screen(x, y):
    screen_x = int(x * PIXELS_PER_METER)
    screen_y = int(WINDOW_HEIGHT - y * PIXELS_PER_METER)
    return screen_x, screen_y

def screen_to_world(screen_x, screen_y):
    x = screen_x / PIXELS_PER_METER
    y = (WINDOW_HEIGHT - screen_y) / PIXELS_PER_METER
    return x, y
```

**Renderer Methods:**
- `draw_grid()`: Background grid lines
- `draw_robot(x, y, phi, color, label)`: Robot as circle + heading arrow
- `draw_trajectory()`: Path history
- `draw_sensors()`: Range sensor rays (red=hit, yellow=clear)
- `draw_obstacle()`: Polymorphic (circle or rectangle)
- `draw_goal()`: Target marker with crosshair

### 7. **gui.py** - Interactive Widgets

#### Widget Hierarchy

```
ControlPanel
├── Sliders (dict)
│   ├── "Kp"
│   ├── "Ki"
│   ├── "Kd"
│   ├── "Noise"
│   ├── "Max Speed"
│   └── "Max Omega"
└── Buttons (dict)
    ├── "Go-to-Goal"
    ├── "Avoid Obstacles"
    ├── "Wall Follow"
    ├── "Manual"
    └── "Hybrid (Auto)"
```

#### `Slider`
- Draggable handle
- Min/max range
- Real-time value update
- Returns `float` value

**Event Handling:**
```python
if event.type == MOUSEBUTTONDOWN:
    if rect.collidepoint(event.pos):
        self.dragging = True

elif event.type == MOUSEMOTION:
    if self.dragging:
        self._update_value(mouse_x)
```

#### `Button`
- Click detection
- Active state (toggle)
- Hover effect
- Returns `True` when clicked

#### `ControlPanel`
- Assembles all widgets
- Layout management
- Handles all widget events
- Returns clicked mode name (if any)

---

## Design Patterns

### 1. **Strategy Pattern** (Controllers)

Different behaviors (strategies) share common interface:

```python
class ControllerInterface:
    def compute_control(self, robot_state, dt):
        """Returns (v, omega)"""
        pass
```

Switch strategy at runtime:
```python
self.controller = self.controllers[mode_name]
v, omega = self.controller.compute_control(...)
```

### 2. **Observer Pattern** (GUI → Parameters)

GUI sliders are "observed" each frame:

```python
def _apply_gui_parameters(self):
    kp = self.control_panel.get_value("Kp")
    self.controller.angle_pid.Kp = kp  # Update immediately
```

### 3. **Facade Pattern** (Simulator)

`Simulator` class provides simple interface to complex subsystem:

```python
simulator = Simulator()  # Hides complexity
simulator.run()          # Simple API
```

### 4. **State Machine** (HybridController)

Behavior arbitration with priority-based transitions:

```python
if obstacle_close:
    state = "Avoid"
elif goal_exists:
    state = "GoToGoal"
else:
    state = "Idle"
```

---

## Adding New Features

### How to Add a New Behavior Controller

1. **Create Controller Class** in `controllers.py`:

```python
class MyNewController:
    """Description of behavior."""

    def __init__(self, param1=default):
        self.param1 = param1
        # Initialize any state

    def compute_control(self, robot_state, sensor_readings, dt):
        """
        Compute control for this behavior.

        Args:
            robot_state: [x, y, phi]
            sensor_readings: array of distances (if needed)
            dt: timestep

        Returns:
            (v, omega): linear and angular velocities
        """
        x, y, phi = robot_state

        # Your control logic here
        v = 0.5
        omega = 0.0

        # Clip to robot limits
        v = np.clip(v, 0, MAX_VELOCITY)
        omega = np.clip(omega, -MAX_ANGULAR_VEL, MAX_ANGULAR_VEL)

        return v, omega
```

2. **Add to Controller Dictionary** in `main.py`:

```python
self.controllers = {
    "Go-to-Goal": GoToGoalController(),
    # ... existing controllers ...
    "My New Behavior": MyNewController(param1=0.5)
}
```

3. **Add GUI Button** in `gui.py`:

```python
modes = [
    # ... existing modes ...
    ("My New Behavior", (100, 200, 150))  # (name, color)
]
```

4. **Handle in Update Loop** in `main.py`:

```python
def update(self):
    # ...
    if self.current_mode == "My New Behavior":
        v, omega = self.controller.compute_control(robot_state, sensor_readings, dt)
    # ...
```

### How to Add a New Obstacle Type

1. **Create Obstacle Class** in `environment.py`:

```python
class TriangleObstacle:
    """Triangular obstacle."""

    def __init__(self, x, y, size):
        self.x = x
        self.y = y
        self.size = size
        self.vertices = self._compute_vertices()

    def contains_point(self, px, py):
        """Check if point is inside triangle."""
        # Use barycentric coordinates or cross products
        # Return True if inside, False otherwise
        pass
```

2. **Add Rendering** in `visualization.py`:

```python
def draw_obstacle(self, obstacle):
    # ... existing code ...

    elif isinstance(obstacle, TriangleObstacle):
        points = []
        for vertex in obstacle.vertices:
            sx, sy = world_to_screen(vertex[0], vertex[1])
            points.append((sx, sy))
        pygame.draw.polygon(self.screen, COLOR_OBSTACLE, points)
        pygame.draw.polygon(self.screen, (0, 0, 0), points, 2)
```

3. **Use in main.py**:

```python
from environment import TriangleObstacle

self.world.add_obstacle(TriangleObstacle(5.0, 3.0, 0.8))
```

### How to Add a New Sensor Type

1. **Create Sensor Class** in `sensors.py`:

```python
class CameraSensor:
    """Simulates a camera with FOV."""

    def __init__(self, fov=90, range=5.0):
        self.fov = np.radians(fov)
        self.range = range

    def detect_obstacles(self, robot_x, robot_y, robot_heading, world):
        """Returns list of detected obstacles in FOV."""
        detected = []

        for obstacle in world.obstacles:
            # Check if obstacle is in FOV cone
            # ...

        return detected
```

2. **Integrate in main.py**:

```python
self.camera = CameraSensor(fov=90, range=3.0)

# In update():
detected_obstacles = self.camera.detect_obstacles(x, y, phi, self.world)
```

### How to Add a New GUI Slider

In `gui.py`, modify `_build_panel()`:

```python
def _build_panel(self):
    # ... existing sliders ...

    current_y += 60
    self.labels.append(("My Parameter:", panel_x, current_y, self.font, True))
    current_y += 35

    self.sliders["My Param"] = Slider(
        panel_x, current_y, slider_width, 15,
        min_val=0.0,
        max_val=10.0,
        initial_val=5.0,
        label="My Param"
    )
    current_y += 50
```

In `main.py`, apply the parameter:

```python
def _apply_gui_parameters(self):
    # ... existing parameters ...

    my_value = self.control_panel.get_value("My Param")
    # Use my_value somewhere
```

---

## Common Tasks

### Task 1: Change Robot Size

In `config.py`:
```python
ROBOT_RADIUS = 0.20  # Was 0.15 (meters)
WHEELBASE = 0.4      # Was 0.3 (meters)
```

### Task 2: Adjust PID Gains

**Option A:** Use GUI sliders while running

**Option B:** Change defaults in `config.py`:
```python
KP_ANGLE = 3.0  # Was 2.0
KI_ANGLE = 0.1  # Was 0.0
KD_ANGLE = 0.8  # Was 0.5
```

### Task 3: Add More Sensors

In `config.py`:
```python
NUM_SENSORS = 16        # Was 8 (more coverage)
SENSOR_MAX_RANGE = 3.0  # Was 2.5 (longer range)
```

### Task 4: Change World Size

In `config.py`:
```python
WORLD_WIDTH = 15.0   # Was 12.0 (meters)
WORLD_HEIGHT = 10.0  # Was 8.0 (meters)

# Also adjust window size proportionally
WINDOW_WIDTH = 1700  # Was 1400
WINDOW_HEIGHT = 1000 # Was 800
```

### Task 5: Change Update Rate

In `config.py`:
```python
FPS = 30  # Was 60 (slower, less CPU usage)
```

Note: Lower FPS may affect controller stability (dt increases).

### Task 6: Disable Odometry Visualization

In `config.py`:
```python
SHOW_ODOMETRY = False  # Was True
```

Or comment out in `main.py`:
```python
# if SHOW_ODOMETRY:
#     self.renderer.draw_trajectory(...)
#     self.renderer.draw_robot(...)
```

---

## Code Conventions

### Naming Conventions

- **Classes:** `PascalCase` (e.g., `GoToGoalController`)
- **Functions/Methods:** `snake_case` (e.g., `compute_control`)
- **Constants:** `UPPER_SNAKE_CASE` (e.g., `MAX_VELOCITY`)
- **Private methods:** `_leading_underscore` (e.g., `_apply_gui_parameters`)

### File Organization

Each file follows this structure:
```python
"""
Module docstring explaining purpose.
"""

import statements (grouped: stdlib, third-party, local)

Constants (if any)

Classes (with docstrings)

Functions (with docstrings)
```

### Docstring Format

```python
def function_name(param1, param2):
    """
    Brief description.

    Detailed explanation if needed.

    Args:
        param1: Description
        param2: Description

    Returns:
        Description of return value
    """
```

### Coordinate Convention

- **World coordinates:** (x, y) in meters
  - Origin: bottom-left
  - x: right, y: up

- **Screen coordinates:** (x, y) in pixels
  - Origin: top-left
  - x: right, y: down

- **Angles:** radians, counter-clockwise from +x axis
  - 0° = right, 90° = up, 180° = left, 270° = down

### Units

- Distance: meters (m)
- Velocity: meters/second (m/s)
- Angular velocity: radians/second (rad/s)
- Angles: radians (rad)
- Time: seconds (s)

---

## Troubleshooting

### Robot Doesn't Move

**Possible causes:**
1. Max velocities set too low (check sliders)
2. Controller not receiving goal (click to set goal)
3. Robot stuck in pause mode (press SPACE)
4. PID gains too low (increase Kp)

**Debug:**
```python
# In update() method, add:
print(f"v={v:.2f}, omega={omega:.2f}, mode={self.current_mode}")
```

### Robot Vibrates/Oscillates

**Cause:** PID gains too high (especially Kp or Kd)

**Fix:**
- Reduce Kp slider
- Reduce Kd slider
- Increase Ki slightly for steady-state

### Sensors Don't Detect Obstacles

**Possible causes:**
1. `SHOW_SENSORS = False` in config
2. Obstacles outside sensor range
3. Ray casting resolution too coarse

**Fix:**
```python
# In sensors.py, increase samples:
num_samples = 100  # Was 50
```

### Odometry Drifts Too Much

**Cause:** Encoder noise too high

**Fix:**
- Reduce "Encoder Noise" slider
- Or in `config.py`: `ENCODER_NOISE_STD = 0.5` (was 1.0)

### Hybrid Mode Doesn't Switch

**Debug:**
```python
# In HybridController.compute_control(), add:
print(f"min_dist={min_dist:.2f}, threshold={self.obstacle_threshold:.2f}")
print(f"Behavior: {self.current_behavior}")
```

**Check:**
- Are sensors detecting obstacles? (see sensor rays)
- Is `obstacle_threshold` appropriate? (adjust in code)

### GUI Not Responding

**Possible causes:**
1. Clicking on simulation area instead of GUI panel
2. GUI panel off-screen (check `GUI_PANEL_X`)

**Fix:**
```python
# In main.py, verify:
if mouse_x >= GUI_PANEL_X:
    continue  # Ignore simulation clicks
```

### Performance Issues (Low FPS)

**Causes:**
- Too many obstacles
- Too many sensors
- High trajectory length

**Optimizations:**
```python
# In config.py:
NUM_SENSORS = 4           # Reduce sensors
TRAJECTORY_LENGTH = 200   # Reduce history
SHOW_ODOMETRY = False     # Disable odometry viz

# In sensors.py:
num_samples = 25  # Reduce ray samples (was 50)
```

### Import Errors

**Cause:** Running from wrong directory

**Fix:**
```bash
# Always run from simulator/ directory
cd simulator/
python main.py
```

Or use batch file:
```bash
./run_simulator.bat  # Windows
./run_simulator.sh   # Linux/Mac
```

---

## Testing Checklist

Before committing changes, verify:

- [ ] All 5 modes work (click each button)
- [ ] All sliders affect behavior
- [ ] Sensors detect obstacles (visible rays)
- [ ] Hybrid mode switches behaviors
- [ ] Manual mode responds to WASD
- [ ] Goal setting works (left click)
- [ ] Obstacle creation works (right click)
- [ ] Reset works (R key)
- [ ] Clear obstacles works (C key)
- [ ] Pause works (SPACE)
- [ ] No console errors
- [ ] FPS stays around 60

---

## Future Enhancement Ideas

### Easy
- [ ] Add "Save/Load" world configurations
- [ ] Add more pre-defined obstacle courses
- [ ] Add velocity vector visualization
- [ ] Add "ghost" trail behind robot

### Medium
- [ ] Path planning (A*, RRT)
- [ ] Kalman filter for odometry correction
- [ ] Multiple robots
- [ ] Record/playback trajectories

### Hard
- [ ] SLAM (Simultaneous Localization and Mapping)
- [ ] Dynamic obstacles (moving)
- [ ] Learned behaviors (RL/ML)
- [ ] ROS integration

---

## References

### Course Materials
- **GeorgiaTech CS7638**: Control of Mobile Robots

### Key Concepts
- **Differential Drive Kinematics**: Chapter 2
- **PID Control**: Chapter 4
- **Behavior-Based Robotics**: Chapter 5
- **Hybrid Automata**: Chapter 6

### External Resources
- [Pygame Documentation](https://www.pygame.org/docs/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Mobile Robotics (Siegwart)](https://mitpress.mit.edu/books/introduction-autonomous-mobile-robots)

---

## Contact

For questions or contributions, refer to the main README.md or repository issues.

**Happy Coding!** 🤖
