# Mobile Robot Simulator - Implementation Plan

## 🎯 Project Goal
Build an interactive 2D Pygame simulator that demonstrates mobile robot control concepts learned in the course notebooks.

---

## 📋 Phase 1: Core Robot Simulation (Foundation)

### 1.1 Robot Models
- [x] Differential drive robot class (from Module 2)
- [x] Unicycle model abstraction
- [x] Odometry with encoder noise
- [ ] Integrate into simulator

### 1.2 Basic Simulator Framework
- [ ] Pygame window setup (800x600)
- [ ] Main game loop (60 FPS)
- [ ] Robot rendering (triangle shape with heading arrow)
- [ ] Coordinate system (pixels ↔ meters conversion)
- [ ] Camera/viewport management

### 1.3 User Interface
- [ ] Display robot state (x, y, φ, v, ω)
- [ ] Display odometry estimate vs true position
- [ ] FPS counter
- [ ] Control panel (pause, reset, speed control)

---

## 📋 Phase 2: Controllers (Building Blocks)

### 2.1 Go-to-Goal Controller
- [ ] Calculate distance to goal
- [ ] Calculate heading error
- [ ] PID controller for angular velocity
- [ ] Proportional controller for linear velocity
- [ ] Stop condition (reached goal threshold)

### 2.2 Obstacle Avoidance
- [ ] Simple range sensors (8 rays around robot)
- [ ] Detect obstacles in environment
- [ ] Reactive avoidance (turn away from obstacles)
- [ ] Blend with go-to-goal using weighted sum

### 2.3 Wall Following
- [ ] Left/right wall detection
- [ ] PID controller for wall distance
- [ ] Maintain fixed distance from wall

---

## 📋 Phase 3: Environment & Interaction

### 3.1 Environment Objects
- [ ] Obstacle class (circles and rectangles)
- [ ] Wall segments
- [ ] Goal marker (green circle)
- [ ] Grid background for reference

### 3.2 Mouse Interaction
- [ ] Click to set goal position
- [ ] Right-click to place obstacles
- [ ] Drag to move robot
- [ ] Delete obstacles (keyboard)

### 3.3 Keyboard Controls
- [ ] Arrow keys for manual control
- [ ] Space to toggle auto/manual mode
- [ ] 'R' to reset simulation
- [ ] 'C' to clear obstacles
- [ ] '1-5' to switch behaviors

---

## 📋 Phase 4: Visualization & Analysis

### 4.1 Trajectory Visualization
- [ ] Draw robot path (true trajectory)
- [ ] Draw odometry path (estimated trajectory)
- [ ] Show error between true and estimated
- [ ] Color-code by time/speed

### 4.2 Sensor Visualization
- [ ] Draw sensor rays
- [ ] Highlight detected obstacles
- [ ] Show sensor readings as bars

### 4.3 Real-time Plots
- [ ] Position error over time
- [ ] Control inputs (v, ω) over time
- [ ] Distance to goal

---

## 📋 Phase 5: Advanced Features

### 5.1 Multiple Behaviors
- [ ] Behavior switching system
- [ ] Priority-based arbitration
- [ ] Smooth transitions between behaviors

### 5.2 Path Planning
- [ ] Waypoint following
- [ ] Simple path planning (A*)
- [ ] Dynamic replanning

### 5.3 Multi-Robot Simulation
- [ ] Multiple robots
- [ ] Formation control
- [ ] Collision avoidance between robots

---

## 🗂️ File Structure

```
simulator/
├── __init__.py
├── robot.py              # DifferentialDriveRobot, Odometry
├── controllers.py        # GoToGoal, ObstacleAvoid, WallFollow
├── environment.py        # Obstacles, Walls, World
├── sensors.py            # RangeSensor, Encoder
├── visualization.py      # Rendering, UI, Plots
├── main.py              # Main game loop
└── config.py            # Constants, parameters
```

---

## 🎮 Minimum Viable Product (MVP)

**Goal:** Working simulator in ~500 lines of code

**Features:**
1. Robot with differential drive dynamics
2. Go-to-goal controller
3. Click to set goal
4. Visual feedback (robot, trajectory, goal)
5. Basic UI (state display)

**Timeline:**
- Phase 1: Core Robot → 30 min
- Phase 2.1: Go-to-Goal → 20 min
- Phase 3.1: Environment → 15 min
- Phase 3.2: Mouse interaction → 10 min
- Phase 4.1: Trajectory viz → 10 min

**Total MVP:** ~1.5 hours

---

## 🚀 Success Criteria

**MVP Success:**
- [x] Robot moves smoothly
- [ ] Reaches clicked goal position
- [ ] Visual trajectory shows path
- [ ] Odometry drift is visible
- [ ] 60 FPS performance

**Full Success:**
- [ ] All 3 behaviors working (go-to-goal, avoid, wall-follow)
- [ ] Obstacle interaction
- [ ] Behavior switching
- [ ] Clean, documented code
- [ ] Example scenarios/demos

---

## 📝 Notes

- Use existing code from notebooks (DifferentialDriveRobot, PID, etc.)
- Keep it simple - prioritize working features over complexity
- Focus on educational value - make control theory visible
- Add comments explaining the math/theory

---

**Status:** Ready to implement MVP
**Next Step:** Create simulator directory and robot.py
