# PID Control Explained

## Your Questions Answered

### Q1: What does Ki do? Why don't I see it affecting the poles?

**Short Answer:** You DO see it now! I fixed the pole calculation. Ki makes the system **3rd order** instead of 2nd order.

### The Full Explanation

#### PD Controller (When Ki = 0)

```
System: φ_dot = ω
Controller: ω = Kp·e + Kd·de/dt

Closed-loop characteristic equation:
s² + Kd·s + Kp = 0

Poles: 2 poles (2nd order system)
  s = (-Kd ± √(Kd² - 4Kp)) / 2
```

**Effect of gains:**
- **Kp**: Moves poles away from origin → faster response
- **Kd**: Moves poles to left (more negative) → more damping

#### PID Controller (When Ki > 0)

```
System: φ_dot = ω
Controller: ω = Kp·e + Ki·∫e + Kd·de/dt

Closed-loop characteristic equation:
s³ + Kd·s² + Kp·s + Ki = 0

Poles: 3 poles (3rd order system!)
```

**Effect of gains:**
- **Kp**: Still affects speed
- **Kd**: Still affects damping
- **Ki**: Adds a 3rd pole + eliminates steady-state error

#### What Does Ki Actually Do?

**Ki (Integral gain)** eliminates **steady-state error**:

**Without Ki (PD only):**
```
Goal at 10m ahead
→ Robot moves forward
→ Gets close to 10m
→ Error becomes small (e.g., 0.1m)
→ P-term = Kp × 0.1 = small
→ D-term = 0 (error not changing)
→ Total output = small
→ Robot stops SHORT of goal! ❌
```

**With Ki (PID):**
```
Goal at 10m ahead
→ Robot moves forward
→ Gets close but stops short
→ Error = 0.1m (small but persistent)
→ P-term = small
→ D-term = 0
→ I-term = Ki × ∫error = grows over time!
→ Total output = P + growing I
→ Robot continues until error = 0 ✓
```

**Ki integrates (accumulates) error over time:**
```
∫error = ∫error + error × dt

If error persists:
  - ∫error keeps growing
  - I-term = Ki × ∫error gets larger
  - Robot keeps moving until error = 0
```

### Why Ki Affects Poles

Ki adds **integral action**, which mathematically adds a pole to the system:

**PD (2nd order):**
```
        Kd·s + Kp
G(s) = ─────────
           s²

2 poles (both from denominator)
```

**PID (3rd order):**
```
        Kd·s² + Kp·s + Ki
G(s) = ──────────────────
            s³

3 poles! (Ki contributes to numerator, changes closed-loop)
```

The integral term **changes the order** of the system, so you get 3 poles instead of 2.

---

## Q2: What's the difference between "PID Output" and "PID Accum. ∫error"?

### PID Breakdown

The PID controller computes 3 separate terms:

```
P-term = Kp × error                    (proportional to current error)
I-term = Ki × ∫error                   (proportional to accumulated error)
D-term = Kd × (error - prev_error)/dt  (proportional to rate of change)

PID Output = P-term + I-term + D-term  (TOTAL control signal)
```

### What You See in Diagnostics

#### 1. PID Components Section
```
P-term: +1.0460    ← Just Kp × error
I-term: +0.0000    ← Just Ki × ∫error
D-term: +0.0230    ← Just Kd × Δerror/Δt
```

These are the **3 individual pieces**.

#### 2. Controller Section
```
PID Output (ω): +0.154 rad/s    ← SUM of P + I + D
PID Accum. ∫error: +0.042       ← The integral value (∫error)
```

**PID Output:**
- This is the **final command** sent to the robot
- For heading control: this is **ω (angular velocity)**
- It's P-term + I-term + D-term

**PID Accum. ∫error:**
- This is the **accumulated error** (the integral)
- It's ∫error = sum of all past errors
- Gets multiplied by Ki to create the I-term

### Example

```
Time t=0:
  error = 0.5 rad
  ∫error = 0 (nothing accumulated yet)

  P-term = 2.0 × 0.5 = 1.0
  I-term = 0.0 × 0 = 0.0
  D-term = 0.5 × (0.5 - 0)/0.016 = 15.6

  PID Output = 1.0 + 0.0 + 15.6 = 16.6 rad/s
  ∫error = 0

Time t=0.016s:
  error = 0.48 rad (decreased a bit)
  ∫error = 0 + 0.5×0.016 = 0.008 (accumulated!)

  P-term = 2.0 × 0.48 = 0.96
  I-term = 0.0 × 0.008 = 0.0 (Ki=0 in this case)
  D-term = 0.5 × (0.48 - 0.5)/0.016 = -0.625

  PID Output = 0.96 + 0.0 - 0.625 = 0.335 rad/s
  ∫error = 0.008

Time t=1.0s (much later):
  error = 0.02 rad (almost there!)
  ∫error = 0.5 (accumulated from all past errors)

  P-term = 2.0 × 0.02 = 0.04 (small!)
  I-term = 0.5 × 0.5 = 0.25 (significant!)
  D-term = 0.5 × (0.02 - 0.021)/0.016 = -0.03

  PID Output = 0.04 + 0.25 - 0.03 = 0.26 rad/s
  ∫error = 0.5
```

**See the difference?**
- **∫error**: Just a number (accumulated error)
- **I-term**: Ki × ∫error (the integral contribution)
- **PID Output**: The final command (sum of all three terms)

---

## Q3: How does PID Output become wheel velocities?

### The Control Flow

```
1. PID Controller (Heading Control)
   ↓
   Computes: ω (angular velocity in rad/s)

2. Go-to-Goal also computes: v (linear velocity in m/s)

3. Unicycle-to-Differential Conversion
   ↓
   Input: (v, ω)
   Output: (v_right, v_left)

   Equations:
   v_right = v + (ω × L) / 2
   v_left  = v - (ω × L) / 2

   Where L = wheelbase (distance between wheels)

4. Robot Motors
   ↓
   Left motor: v_left
   Right motor: v_right
```

### Example

```
PID Output: ω = +0.5 rad/s (turn left)
Linear velocity: v = 0.3 m/s (go forward)
Wheelbase: L = 0.3 m

Conversion:
v_right = 0.3 + (0.5 × 0.3) / 2 = 0.3 + 0.075 = 0.375 m/s
v_left  = 0.3 - (0.5 × 0.3) / 2 = 0.3 - 0.075 = 0.225 m/s

Result:
- Right wheel spins FASTER → robot turns LEFT
- Average velocity = (0.375 + 0.225)/2 = 0.3 m/s ✓
- Turning rate = (0.375 - 0.225)/0.3 = 0.5 rad/s ✓
```

**You can verify this in the diagnostics!**
```
UNICYCLE MODEL
  v (linear):  +0.300 m/s
  ω (angular): +0.500 rad/s

WHEEL VELOCITIES
  v_right: +0.375 m/s
  v_left:  +0.225 m/s
```

---

## Quick Reference

### What Each Diagnostic Means

| Display | Meaning | Units |
|---------|---------|-------|
| **PID Setpoint** | Desired heading angle | radians |
| **PID Error** | Desired - Actual heading | radians |
| **PID Output (ω)** | Angular velocity command | rad/s |
| **PID Accum. ∫error** | Accumulated error (integral) | rad·s |
| **P-term** | Kp × error | rad/s |
| **I-term** | Ki × ∫error | rad/s |
| **D-term** | Kd × Δerror/Δt | rad/s |

### Relationships

```
I-term = Ki × (PID Accum. ∫error)
PID Output = P-term + I-term + D-term
PID Output = ω (for heading control)
(v, ω) → (v_right, v_left) via unicycle transform
```

---

## Try This Experiment

### See Ki Eliminate Steady-State Error

1. Set **Ki = 0** (PD controller)
2. Set a goal 5 meters away
3. Watch robot stop **short** of goal
4. Observe **PID Error** stays around 0.05 rad (doesn't go to zero!)

5. Now set **Ki = 0.5** (PID controller)
6. Reset (R key)
7. Set same goal
8. Watch robot reach goal precisely!
9. Observe **PID Accum. ∫error** grow as error persists
10. Observe **I-term** push robot to eliminate error

### See Poles Change with Ki

1. Set **Ki = 0**, **Kp = 2**, **Kd = 0.5**
   - See: 2 poles (2nd order system)
   - Example: Poles: -0.25±1.39j

2. Set **Ki = 0.5** (keep Kp=2, Kd=0.5)
   - See: 3 poles (3rd order system!)
   - Example: Poles: -0.23±1.40j, -0.04
   - Notice: New real pole appears!

3. Increase **Ki to 2.0**
   - Watch all 3 poles move
   - System behavior changes

---

**Hope this clarifies everything!** The diagnostics now show the complete picture of what PID is doing at every moment. 🎓
