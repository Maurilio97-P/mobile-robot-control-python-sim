# Mobile Robot Simulator - Interactive Lab

Interactive 2D simulator demonstrating mobile robot control concepts from the course notebooks. This is a hands-on learning tool that lets you experiment with robot behaviors and parameters in real-time!

## Features

### Robot & Physics
- **Differential Drive Robot** with realistic kinematics
- **Odometry Estimation** with encoder noise (see drift over time!)
- **Range Sensors** (8 LiDAR-like sensors around robot)
- **Real-time Visualization** of true path vs odometry estimate

### Interactive GUI Panel
- **5 Behavior Modes** (click to switch instantly):
  - Go-to-Goal: Navigate to clicked position
  - Avoid Obstacles: Reactive obstacle avoidance
  - Wall Follow: Follow walls at fixed distance
  - Manual: Keyboard control (WASD)
  - Hybrid (Auto): State machine that auto-switches behaviors

- **Real-time Parameter Sliders**:
  - PID Tuning: Kp, Ki, Kd
  - Odometry: Encoder Noise
  - Robot: Max Speed, Max Angular Velocity

### Visual Feedback
- **Sensor Rays**: Red (obstacle detected), Yellow (clear)
- **Dual State Display**: Blue robot (true), Red robot (odometry)
- **Behavior Status**: See which mode/sub-behavior is active
- **Trajectory History**: Visual path tracking

## Quick Start

```bash
# Navigate to simulator directory
cd simulator

# Run the simulator
python main.py
```

## Controls

### Mouse
| Input | Action |
|-------|--------|
| **Left Click** | Set goal position (in simulation area) |
| **Right Click** | Add circular obstacle |
| **GUI Mode Buttons** | Switch behavior modes |
| **GUI Sliders** | Tune parameters in real-time |
| **GUI ⏸ Pause Button** | Pause/Resume simulation |
| **GUI Speed Buttons** | Change simulation speed (0.1x, 0.5x, 1.0x, 2.0x) |

### Keyboard
| Key | Action |
|-----|--------|
| **R** | Reset robot to start |
| **C** | Clear all obstacles |
| **SPACE** | Pause/Resume simulation |
| **ESC** | Quit |

### Simulation Speed (Keyboard shortcuts - also available as GUI buttons!)
| Key | Action |
|-----|--------|
| **1** | 0.1x speed (slow motion) |
| **2** | 0.25x speed |
| **3** | 0.5x speed (half speed) |
| **4** | 0.75x speed |
| **5** | 1.0x speed (normal) |
| **6** | 2.0x speed (fast forward) |
| **[ or -** | Decrease speed by 0.1x |
| **] or =** | Increase speed by 0.1x |

**Tip**: Use the **GUI buttons** in the control panel for easier access!

### Manual Mode (when Manual mode is active)
| Key | Action |
|-----|--------|
| **W** | Move forward |
| **S** | Move backward |
| **A** | Turn left |
| **D** | Turn right |
| **Q** | Stop |

## What You'll See

### Main Simulation Area (Left Side)

**Blue Robot (True Position)**
- The actual robot position (ground truth)
- Blue trajectory shows true path
- Black arrow shows heading direction

**Red Robot (Odometry Estimate)**
- Position estimated from noisy wheel encoders
- Red trajectory shows estimated path
- Notice how it drifts from true position over time!

**Sensor Rays**
- 8 rays emanating from robot
- **Red rays**: Obstacle detected (shows distance)
- **Yellow rays**: No obstacle (max range)
- Small red dots mark hit points

**Green Circle with Crosshair**
- Goal position (click to set)
- Robot will navigate to this location

**Gray Circles/Rectangles**
- Static obstacles
- Right-click to add more

### GUI Control Panel (Right Side)

**Behavior Mode Buttons** (Top section)
- Click to instantly switch modes
- Active mode is highlighted
- Watch robot behavior change in real-time

**Parameter Sliders** (Middle section)
- Drag handles to adjust values
- Changes apply immediately
- Experiment to see effects on behavior

**Simulation Controls** (Bottom section)
- **⏸ Pause / ▶ Play Button**: Freeze/resume simulation to read diagnostics
- **Speed Buttons**: Click to change simulation speed
  - **0.1x**: Super slow motion (read values easily!)
  - **0.5x**: Half speed
  - **1.0x**: Normal speed (green when active)
  - **2.0x**: Fast forward
- Active speed button is highlighted

### Status Overlay (Top-Left)
- FPS counter
- Current active mode
- For Hybrid mode: shows which sub-behavior is running
- Distance to goal

## Educational Concepts Demonstrated

### From Module 2: Robot Models
- **Differential drive kinematics**: Forward kinematics from wheel velocities
- **Odometry**: Position estimation from encoder measurements
- **Sensor noise**: Gaussian noise in encoder readings
- **Error accumulation**: Watch odometry drift over time

### From Module 4: PID Control
- **PID controller**: Proportional-Integral-Derivative control for heading
- **Proportional control**: Distance-based velocity
- **Real-time tuning**: Adjust Kp, Ki, Kd and see immediate effects
- **Stability**: Experiment with gains to find stable/unstable regions

### From Module 3 & 5: Control Design
- **Unicycle model**: (v, ω) abstraction for easier control
- **State feedback**: Using robot state to compute control
- **Coordinate transformations**: Differential drive ↔ Unicycle conversion

### From Module 6: Behavior-Based Robotics
- **Reactive behaviors**: Obstacle avoidance without planning
- **Potential fields**: Repulsive forces from obstacles
- **Wall following**: PID control for distance tracking
- **Behavior arbitration**: Priority-based behavior selection

### From Module 6: Hybrid Automata & State Machines
- **Finite state machines**: Discrete modes with transitions
- **Behavior switching**: Automatic mode changes based on sensors
- **Priority arbitration**: Safety (avoid) > Task (goal) > Idle
- **Subsumption architecture**: Higher priority behaviors override lower

### Sensors & Perception
- **Range sensors**: LiDAR-like ray casting
- **Obstacle detection**: Distance measurement to nearest obstacle
- **Sensor fusion**: Multiple sensors for 360° coverage

## Code Structure

```
simulator/
├── main.py            # Main game loop, orchestration
├── robot.py           # DifferentialDriveRobot, Odometry, Encoders
├── controllers.py     # 5 behavior controllers + PID
├── sensors.py         # RangeSensor, RangeSensorArray
├── environment.py     # World, Obstacles, Collisions
├── visualization.py   # Pygame rendering, coordinate transforms
├── gui.py             # Interactive widgets (Sliders, Buttons, Panel)
├── config.py          # All configuration constants
├── README.md          # This file (user documentation)
└── DEVELOPER.md       # Developer documentation
```

**For developers:** See `DEVELOPER.md` for architecture details, design patterns, and how to extend the system.

## Customization

### Option A: Use GUI Sliders (Recommended)
Just drag the sliders while the simulation runs! Changes apply instantly.

### Option B: Edit `config.py`
Change defaults for:
- Robot parameters (wheel radius, wheelbase, max velocities)
- PID gains (Kp, Ki, Kd)
- Odometry noise level
- Sensor configuration (count, max range)
- Visualization settings (colors, trajectory length)
- Window size and GUI layout

## Experiments to Try

### 1. Slow Motion Analysis
- **Click the 0.1x speed button** in GUI (or press **1** key)
- Set a goal and watch robot approach
- **Read diagnostics in detail** - values change slowly enough to see!
- Watch PID components (P, I, D terms) evolve
- See heading error decrease gradually
- **Click ⏸ Pause button** (or press **SPACE**) to freeze and examine exact values
- **Click 1.0x button** (or press **5**) to return to normal speed

### 2. PID Tuning Challenge
- Set a goal and adjust Kp, Ki, Kd sliders
- Find the fastest stable settings
- What happens when Kp is too high? Too low?
- What does Ki do? (Try adding a constant disturbance)
- **Tip**: Use slow-mo (press 3 for 0.5x) to see oscillations clearly

### 3. Odometry Drift Study
- Set encoder noise to 0 (perfect odometry)
- Drive robot in a large square path
- Now increase noise to 5.0
- Observe how odometry diverges from truth

### 4. Behavior Comparison
- Set up obstacle course
- Try each behavior mode
- Which works best for what scenarios?
- When does Hybrid mode switch behaviors?

### 5. Manual Control Challenge
- Switch to Manual mode
- Try to navigate to a goal using WASD
- Compare your performance to Go-to-Goal mode!

### 6. State Machine Observation
- Switch to Hybrid (Auto) mode
- Set a goal behind obstacles
- Watch status overlay show behavior switches
- Observe: Avoid → Go-to-Goal → Avoid → ...

## Next Steps

**Features to add:**
- [ ] Path planning (A*, RRT, PRM)
- [ ] Kalman filter for odometry correction
- [ ] Multiple robots with coordination
- [ ] Dynamic (moving) obstacles
- [ ] More sensor types (camera, GPS)
- [ ] SLAM (mapping)
- [ ] Learned behaviors (RL)

See `SIMULATOR_PLAN.md` for the complete roadmap and `DEVELOPER.md` for implementation guidance!

## Troubleshooting

**Robot doesn't move?**
- Click somewhere to set a goal (left click in simulation area)
- Make sure you're in Go-to-Goal or Hybrid mode
- Check that you're not paused (press SPACE)
- Check Max Speed slider isn't at minimum

**Robot oscillates/vibrates?**
- PID gains too high (reduce Kp and Kd sliders)
- Try default values: Kp=2.0, Ki=0.0, Kd=0.5

**Sensors don't show?**
- Check `SHOW_SENSORS = True` in `config.py`
- Sensors are yellow when no obstacles nearby

**Can't see odometry drift?**
- Let robot drive longer distances
- Increase "Encoder Noise" slider
- The drift accumulates over time!

**GUI not responding?**
- Make sure you're clicking on the right panel (not simulation area)
- Try clicking directly on sliders/buttons

**Hybrid mode doesn't switch?**
- Add obstacles near robot (right-click)
- Set a goal (left-click)
- Watch sensor rays turn red when close to obstacles

**Manual mode keyboard not working?**
- Click on the Manual button first
- Make sure window has focus (click anywhere)
- Use WASD keys (not arrow keys)

**Performance issues (low FPS)?**
- Reduce number of sensors in `config.py`: `NUM_SENSORS = 4`
- Reduce trajectory length: `TRAJECTORY_LENGTH = 200`
- Disable odometry visualization: `SHOW_ODOMETRY = False`

---

**Based on concepts from GeorgiaTech's "Control of Mobile Robots" course**

**Have fun experimenting!** 🤖
