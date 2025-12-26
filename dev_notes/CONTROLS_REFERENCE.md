# Simulator Controls - Quick Reference

## 🎮 Simulation Speed Control

### Why Use Speed Control?
- **Read diagnostics easily**: Slow down to read rapidly changing values
- **Study control behavior**: See PID components evolve in slow motion
- **Freeze for analysis**: Pause to examine exact values
- **Debug issues**: Slow down when things go wrong

### Speed Controls

| Key | Speed | Use Case |
|-----|-------|----------|
| **1** | 0.1x | **Super slow motion** - Frame-by-frame analysis |
| **2** | 0.25x | **Slow motion** - Read all diagnostics comfortably |
| **3** | 0.5x | **Half speed** - Watch control loop clearly |
| **4** | 0.75x | Three-quarter speed |
| **5** | 1.0x | **Normal speed** - Default simulation |
| **6** | 2.0x | **Fast forward** - Skip boring parts |
| **[** or **-** | -0.1x | Decrease speed incrementally |
| **]** or **=** | +0.1x | Increase speed incrementally |
| **SPACE** | Pause | **Freeze simulation** - Read exact values |

### On-Screen Indicator
- **Green "Speed: 1.0x"**: Normal speed
- **Orange "Speed: X.Xx"**: Modified speed (shows current multiplier)
- **Red "⏸ PAUSED"**: Simulation frozen

---

## 🖱️ Mouse Controls

| Action | Effect |
|--------|--------|
| **Left Click** | Set goal position (in simulation area) |
| **Right Click** | Add circular obstacle at cursor |
| **Click GUI Buttons** | Switch behavior modes |
| **Drag GUI Sliders** | Adjust parameters in real-time |

---

## ⌨️ Keyboard Shortcuts

### General Controls
| Key | Action |
|-----|--------|
| **SPACE** | Pause/Resume (freeze simulation) |
| **R** | Reset robot to starting position |
| **C** | Clear all obstacles |
| **ESC** | Quit simulator |

### Manual Mode (WASD) - Only when Manual mode active
| Key | Action |
|-----|--------|
| **W** | Move forward |
| **S** | Move backward |
| **A** | Turn left |
| **D** | Turn right |
| **Q** | Stop (zero velocities) |

---

## 📊 Diagnostic Overlay

### What's Displayed
The top-left panel shows comprehensive real-time diagnostics:

#### Robot Model
- Type: Differential Drive
- Physical parameters (R, L)

#### Velocities
- Wheel velocities (v_right, v_left, v_avg)
- Unicycle model (v, ω)

#### Controller State
- Active mode and behavior
- Goal position and distance
- Heading error
- PID setpoint, error, output

#### PID Control
- Gains (Kp, Ki, Kd)
- **P, I, D component breakdown**
- **Closed-loop poles**
- Damping ratio (ζ) and natural frequency (ωn)

### Reading Diagnostics

**Problem**: Values update too fast to read (60 FPS)

**Solutions**:
1. **Press SPACE** → Freeze and read exact values
2. **Press 2** → 0.25x slow motion (values change 4× slower)
3. **Press 1** → 0.1x super slow (values change 10× slower)

---

## 🧪 Typical Workflow

### Study PID Control
```
1. Set a goal (left click)
2. Press 2 (0.25x slow motion)
3. Watch diagnostics panel:
   - See heading error decrease
   - Watch P-term dominate initially
   - See D-term provide damping
   - Watch error converge to zero
4. Press SPACE to freeze at interesting moments
5. Press 5 to return to normal speed
```

### Tune PID Gains
```
1. Set a goal
2. Run at normal speed (press 5)
3. Adjust Kp slider
4. If robot oscillates:
   - Press 3 (0.5x) to see oscillation clearly
   - Increase Kd slider to add damping
   - Watch poles in diagnostics (want ζ ≈ 0.7)
5. Test with new goal
```

### Debug Issues
```
1. Notice weird behavior
2. Press SPACE immediately (freeze)
3. Read exact diagnostic values
4. Press 1 (super slow motion)
5. Press SPACE (resume)
6. Watch behavior frame-by-frame
7. Identify root cause
```

### Study Odometry Drift
```
1. Increase "Encoder Noise" slider to 5.0
2. Set a distant goal
3. Press 6 (2x fast forward) - don't waste time
4. Watch red odometry diverge from blue truth
5. Press SPACE when drift is obvious
6. Examine exact position difference
```

---

## 💡 Pro Tips

### Reading Fast-Changing Values
- **Pause frequently**: Hit SPACE whenever you see something interesting
- **Use slow-mo liberally**: Press 2 or 3 for easy reading
- **Adjust incrementally**: Use [ and ] to fine-tune speed

### Efficient Workflow
- **Skip boring parts**: Press 6 (2x) when robot is just driving straight
- **Slow crucial moments**: Press 2 or 3 when approaching goal
- **Freeze for screenshots**: Press SPACE, take screenshot, resume

### PID Analysis
- **Watch component breakdown**: See which term (P/I/D) dominates
- **Correlate with poles**: Change Kp/Kd, watch poles move in real-time
- **Verify theory**: Predict behavior from poles, then observe at slow speed

### Learning Control Theory
1. **Read lecture notes** about PID control
2. **Set up experiment** in simulator
3. **Run at slow speed** (press 2)
4. **Watch theory in action** in diagnostics
5. **Pause and verify** equations match displayed values

---

## 🎯 Common Use Cases

### "I can't read the error value, it's changing too fast!"
→ **Press 2** (0.25x slow motion)

### "I want to see the exact PID components at this moment"
→ **Press SPACE** (pause)

### "The robot is taking forever to reach the goal"
→ **Press 6** (2x fast forward)

### "I want to see the control loop step-by-step"
→ **Press 1** (0.1x super slow motion)

### "Did the heading error just change sign?"
→ **Press SPACE** (pause), check value, **Press SPACE** (resume)

### "I want to compare behavior at different speeds"
1. Run at normal speed (press 5), observe
2. Pause (SPACE), reset (R)
3. Run at slow speed (press 2), observe differences

---

## ⚠️ Important Notes

### Pause vs Slow Motion
- **Pause (SPACE)**: Freezes simulation completely - read exact values
- **Slow Motion (1-4)**: Simulation still runs, just slower - watch evolution

### Speed Affects Physics
- Slow motion doesn't change robot behavior
- It scales time: 0.5x speed means half the dt timestep
- Controllers get same dt, so behavior is identical (just slower)

### Performance
- Very slow speeds (0.1x) are still 60 FPS rendering
- If FPS drops, you may need to reduce sensor count or trajectory length

---

## 📚 Related Documentation

- **README.md**: Full simulator features and experiments
- **DIAGNOSTICS.md**: Detailed explanation of diagnostic overlay
- **DEVELOPER.md**: Architecture and implementation details

---

**Happy experimenting!** 🤖

*Tip: Press 2 for slow-mo and watch control theory come to life!*
