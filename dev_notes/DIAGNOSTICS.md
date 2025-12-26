# Simulator Diagnostics Overlay

## Overview

The simulator now displays comprehensive real-time diagnostics in the top-left overlay panel. This information is designed to reinforce control theory concepts from your course.

## What's Displayed

### 1. ROBOT MODEL
Shows the type of robot and its physical parameters:

```
ROBOT MODEL
  Type: Differential Drive
  Wheel Radius (R): 0.033 m
  Wheelbase (L): 0.300 m
```

**Educational Value:**
- **Differential Drive**: Two independently controlled wheels
- **R (Wheel Radius)**: Converts wheel angular velocity → linear velocity
- **L (Wheelbase)**: Distance between wheels, affects turning radius
- **From Course**: Module 2 - Robot Models, Differential Drive Kinematics

### 2. WHEEL VELOCITIES
Shows the commanded velocities for each wheel and their average:

```
WHEEL VELOCITIES
  v_right: +0.523 m/s
  v_left:  +0.477 m/s
  v_avg:   +0.500 m/s
```

**Educational Value:**
- **v_right, v_left**: Individual wheel speeds (can be different for turning)
- **v_avg**: Average velocity = robot's forward speed
- **Differential steering**: If v_right > v_left → robot turns left
- **From Course**: Module 2 - Forward Kinematics

**Key Relationship:**
```
v_avg = (v_right + v_left) / 2
ω = (v_right - v_left) / L
```

### 3. UNICYCLE MODEL
Shows the abstracted unicycle velocities:

```
UNICYCLE MODEL
  v (linear):  +0.500 m/s
  ω (angular): +0.154 rad/s (+8.8°/s)
```

**Educational Value:**
- **v**: Linear velocity (forward/backward speed)
- **ω (omega)**: Angular velocity (turning rate)
- **Unicycle abstraction**: Simpler model for control design
- **From Course**: Module 3 - Unicycle Model, Module 5 - Control Design

**Key Insight:**
The controller designs control law in unicycle model (v, ω), then converts to differential drive (v_r, v_l).

### 4. CONTROLLER
Shows active controller mode and relevant control variables:

```
CONTROLLER
  Mode: Go-to-Goal
  Goal: (7.50, 4.20)
  Distance: 3.142 m
  Heading Error: +0.523 rad (+30.0°)
  PID Setpoint: 1.047 rad
  PID Error: +0.523 rad
  PID Output (ω): +0.154 rad/s
  PID Integral: +0.042
```

**Educational Value:**

**Goal-Oriented Control:**
- **Goal**: Target position (x, y) in world coordinates
- **Distance**: Euclidean distance to goal
- **Heading Error**: How much robot needs to turn to face goal

**PID Control Loop:**
- **Setpoint**: Desired heading angle (toward goal)
- **Error**: Difference between desired and actual heading
- **Output**: Angular velocity command (ω)
- **Integral**: Accumulated error over time (eliminates steady-state error)

**From Course**: Module 4 - PID Control, Module 5 - Go-to-Goal Controller

### 5. PID CONTROL
Shows PID gains and component breakdown:

```
PID CONTROL
  Gains: Kp=2.00, Ki=0.00, Kd=0.50
  P-term: +1.046
  I-term: +0.000
  D-term: +0.023
  Poles: -0.25±1.39j
  ζ=0.177, ωn=1.414
```

**Educational Value:**

**PID Gains:**
- **Kp (Proportional)**: How aggressively to correct error
  - Higher Kp → faster response, but can overshoot
- **Ki (Integral)**: Eliminates steady-state error
  - Higher Ki → removes bias, but can cause oscillations
- **Kd (Derivative)**: Damping, reduces overshoot
  - Higher Kd → smoother response, less oscillation

**PID Components:**
- **P-term**: Proportional response (Kp × error)
- **I-term**: Integral response (Ki × ∫error dt)
- **D-term**: Derivative response (Kd × derror/dt)
- **Total Output**: P + I + D

**Control Law:**
```
ω(t) = Kp·e(t) + Ki·∫e(τ)dτ + Kd·de(t)/dt

where e(t) = desired_heading - current_heading
```

**Closed-Loop Poles:**
Shows the poles of the closed-loop heading control system.

**For PD Controller (Ki=0):**
```
Characteristic equation: s² + Kd·s + Kp = 0
Poles: s = (-Kd ± √(Kd² - 4Kp)) / 2
```

**Interpretation:**
- **Real poles** (Kd² > 4Kp): Overdamped, slow, no oscillation
- **Complex poles** (Kd² < 4Kp): Underdamped, faster, some oscillation
- **Negative real parts**: System is stable
- **Positive real parts**: System is unstable (bad!)

**Damping Ratio (ζ) and Natural Frequency (ωn):**
```
ωn = √Kp          (natural frequency)
ζ = Kd / (2√Kp)   (damping ratio)
```

- **ζ < 1**: Underdamped (oscillates before settling)
- **ζ = 1**: Critically damped (fastest without overshoot)
- **ζ > 1**: Overdamped (slow, no overshoot)

**From Course**: Module 4 - Pole Placement, Module 5 - PID Tuning

---

## How to Use This Information

### Experiment 1: PID Tuning by Poles

1. Set a goal and watch the robot navigate
2. Adjust Kp slider:
   - Increase Kp → poles move away from origin → faster response
   - Watch ωn increase
3. Adjust Kd slider:
   - Increase Kd → increases damping ratio (ζ)
   - Watch oscillations decrease
4. Try to achieve ζ ≈ 0.7 (good damping)

### Experiment 2: PID Component Analysis

1. Watch which term dominates:
   - **Early in motion**: P-term is large (big error)
   - **Near goal**: P-term decreases, D-term important (damping)
   - **If there's bias**: I-term grows to compensate
2. Set Ki = 0 (no integral)
   - Observe if robot stops slightly before goal
3. Set Kd = 0 (no derivative)
   - Watch increased oscillation

### Experiment 3: Unicycle vs Differential Drive

1. Drive robot in a circle:
   - Watch v stay constant
   - Watch ω stay constant
   - Notice v_right ≠ v_left (differential steering)

2. Verify the conversion:
   - v = v_avg
   - ω = (v_right - v_left) / L
   - Check the math matches what's displayed!

### Experiment 4: Heading Control Dynamics

1. Set a goal behind the robot (large heading error)
2. Watch:
   - PID Error starts large
   - P-term dominates initially
   - As robot turns, D-term provides damping
   - Heading Error decreases to zero
   - PID Output (ω) ramps down

### Experiment 5: Pole Location vs Performance

1. Start with Kp=2.0, Kd=0.5:
   - Note the pole locations
   - Observe oscillation
2. Increase Kd to 2.0:
   - Poles move left (more negative real part)
   - Less oscillation
3. Increase Kp to 5.0:
   - Poles move away from origin
   - Faster response, but watch stability

---

## Understanding Different Modes

### Go-to-Goal Mode
- Shows: Goal position, distance, heading error, PID state
- Control law: PID on heading + proportional on distance

### Avoid Obstacles Mode
- Shows: Sensor-based reactive control
- No PID (direct potential field control)

### Wall Follow Mode
- Shows: PID control on distance to wall
- Different setpoint (desired wall distance, not heading)

### Manual Mode
- Shows: Direct velocity commands from keyboard
- No control law active

### Hybrid (Auto) Mode
- Shows: Currently active sub-behavior
- Switches between Go-to-Goal and Avoid Obstacles

---

## Control Theory Concepts Reinforced

### From Module 2: Robot Models
✅ Differential drive kinematics
✅ Wheel velocities → robot motion
✅ Forward kinematics equations

### From Module 3 & 5: Control Design
✅ Unicycle model abstraction
✅ Coordinate transformations
✅ State feedback

### From Module 4: PID Control
✅ Proportional, Integral, Derivative terms
✅ PID tuning (Kp, Ki, Kd effects)
✅ Setpoint tracking
✅ Error signal

### From Module 4: Pole Placement
✅ Closed-loop poles
✅ Pole location → system behavior
✅ Damping ratio and natural frequency
✅ Stability analysis

---

## Quick Reference: Symbols

| Symbol | Meaning | Units |
|--------|---------|-------|
| R | Wheel radius | meters (m) |
| L | Wheelbase | meters (m) |
| v_r, v_l | Right/left wheel velocities | m/s |
| v | Linear velocity (unicycle) | m/s |
| ω | Angular velocity (omega) | rad/s |
| φ | Heading angle (phi) | radians (rad) |
| e | Error signal | rad or m |
| Kp | Proportional gain | — |
| Ki | Integral gain | 1/s |
| Kd | Derivative gain | s |
| ζ | Damping ratio (zeta) | — |
| ωn | Natural frequency (omega_n) | rad/s |
| s | Laplace variable | 1/s |

---

## Tips for Learning

1. **Watch real-time**: See how control variables change as robot moves
2. **Correlate theory with practice**: Match equations from lectures to displayed values
3. **Experiment**: Change one parameter at a time, observe the effect
4. **Predict then verify**: Before adjusting, predict what will happen
5. **Compare modes**: Switch between behaviors, see different control strategies

---

**The diagnostics overlay turns the simulator into a live control theory laboratory!**

Experiment, observe, learn! 🤖
