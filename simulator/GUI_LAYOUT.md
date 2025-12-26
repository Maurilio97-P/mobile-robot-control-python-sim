# GUI Control Panel Layout

## Visual Structure

```
┌─────────────────────────────────────┐
│       CONTROL PANEL                 │
├─────────────────────────────────────┤
│                                     │
│   BEHAVIOR MODES                    │
│   ┌───────────────────────────┐     │
│   │   Go-to-Goal              │ ✓   │  ← Active (highlighted)
│   └───────────────────────────┘     │
│   ┌───────────────────────────┐     │
│   │   Avoid Obstacles         │     │
│   └───────────────────────────┘     │
│   ┌───────────────────────────┐     │
│   │   Wall Follow             │     │
│   └───────────────────────────┘     │
│   ┌───────────────────────────┐     │
│   │   Manual                  │     │
│   └───────────────────────────┘     │
│   ┌───────────────────────────┐     │
│   │   Hybrid (Auto)           │     │
│   └───────────────────────────┘     │
│                                     │
├─────────────────────────────────────┤
│   PID CONTROL                       │
│   Kp: 2.00                          │
│   ├─────────●────────┤              │  ← Slider
│   Ki: 0.00                          │
│   ├●────────────────┤               │
│   Kd: 0.50                          │
│   ├──────●──────────┤               │
│                                     │
│   ODOMETRY                          │
│   Encoder Noise: 1.00               │
│   ├──────────●──────┤               │
│                                     │
│   ROBOT PARAMETERS                  │
│   Max Speed: 1.00 m/s               │
│   ├──────────●──────┤               │
│   Max ω: 2.00 rad/s                 │
│   ├──────────●──────┤               │
│                                     │
├─────────────────────────────────────┤
│   SIMULATION                        │
│   ┌───────────────────────────┐     │
│   │     ⏸ Pause               │     │  ← Pause button (red)
│   └───────────────────────────┘     │
│                                     │
│   Speed:                            │
│   ┌─────────┐ ┌─────────┐          │
│   │  0.1x   │ │  0.5x   │          │  ← Speed buttons
│   └─────────┘ └─────────┘          │
│   ┌─────────┐ ┌─────────┐          │
│   │  1.0x   │ │  2.0x   │          │
│   └─────────┘ └─────────┘          │
│      ✓                              │  ← Active speed (green)
│                                     │
└─────────────────────────────────────┘
```

## Color Coding

### Behavior Mode Buttons
- **Blue** (Go-to-Goal): Primary navigation mode
- **Orange** (Avoid Obstacles): Safety mode
- **Green** (Wall Follow): Tracking mode
- **Yellow** (Manual): User control
- **Purple** (Hybrid): Intelligent switching

**Active button**: Lighter shade + highlight border

### Simulation Controls

#### Pause/Play Button
- **Red "⏸ Pause"**: When simulation is running (click to pause)
- **Green "▶ Play"**: When simulation is paused (click to resume)

#### Speed Buttons
- **Blue**: Slow motion speeds (0.1x, 0.5x)
- **Green**: Normal speed (1.0x) - default
- **Blue**: Fast forward (2.0x)

**Active button**: Lighter color + border

### Sliders
- **Track**: Light gray background
- **Handle**: Blue circle you drag
- **Value text**: Shows current value above slider

---

## Button States

### Mode Buttons
```
┌───────────────────────────┐
│   Go-to-Goal              │  ← Inactive (darker, no border)
└───────────────────────────┘

┌───────────────────────────┐
│   Go-to-Goal              │  ← Active (lighter + border)
└───────────────────────────┘
```

### Pause Button
```
┌───────────────────────────┐
│     ⏸ Pause               │  ← Running (red)
└───────────────────────────┘

Click ↓

┌───────────────────────────┐
│     ▶ Play                │  ← Paused (green)
└───────────────────────────┘
```

### Speed Buttons
```
┌─────────┐ ┌─────────┐
│  0.1x   │ │  0.5x   │  ← Inactive
└─────────┘ └─────────┘
┌─────────┐ ┌─────────┐
│  1.0x   │ │  2.0x   │
└─────────┘ └─────────┘
     ✓                     ← Active (1.0x)

Click 0.5x ↓

┌─────────┐ ┌─────────┐
│  0.1x   │ │  0.5x   │
└─────────┘ └─────────┘
               ✓           ← Active (0.5x)
┌─────────┐ ┌─────────┐
│  1.0x   │ │  2.0x   │
└─────────┘ └─────────┘
```

---

## How to Use

### Change Behavior Mode
1. **Click** on any behavior button (top section)
2. Button becomes highlighted
3. Robot immediately switches to that behavior
4. Watch status overlay show new mode

### Adjust Parameters
1. **Click and drag** slider handle
2. Value updates in real-time
3. Watch robot behavior change immediately
4. Release when you find good value

### Control Simulation Speed
1. **Click** a speed button (bottom section)
2. Button becomes highlighted
3. Simulation slows down or speeds up
4. Diagnostics easier to read at slow speeds

### Pause/Resume
1. **Click** pause button (bottom section)
2. Button changes to "▶ Play" (green)
3. Simulation freezes - read exact values
4. **Click** play button to resume

---

## Quick Actions

### "I want to read the diagnostics!"
→ Click **0.1x** button (super slow motion)

### "I want to freeze everything!"
→ Click **⏸ Pause** button

### "I want to switch to obstacle avoidance!"
→ Click **Avoid Obstacles** button

### "I want to go back to normal speed!"
→ Click **1.0x** button (green)

### "I want to increase Kp gain!"
→ Drag **Kp slider** to the right

---

## Tips

1. **Visual Feedback**: Active buttons are always highlighted
2. **Instant Changes**: All controls take effect immediately
3. **No Typing**: Everything is point-and-click
4. **Synchronized**: Keyboard shortcuts also update GUI buttons
5. **Color Coding**: Green = normal/active, Red = pause, Blue = speed options

---

## Compared to Keyboard

| Task | GUI | Keyboard |
|------|-----|----------|
| Change mode | Click button | Multiple keys to remember |
| Pause | Click button | SPACE |
| Slow motion | Click 0.1x | Press 1 |
| Tune PID | Drag slider | Edit config file |
| See current speed | Button highlighted | Check overlay text |

**Advantage of GUI**: Everything is visual, discoverable, and clickable!

---

## Layout Sections (Top to Bottom)

1. **Header**: "CONTROL PANEL"
2. **Behavior Modes**: 5 large buttons
3. **PID Control**: 3 sliders (Kp, Ki, Kd)
4. **Odometry**: 1 slider (Noise)
5. **Robot Parameters**: 2 sliders (Max Speed, Max Omega)
6. **Simulation**: 1 pause button + 4 speed buttons

**Total**: 5 mode buttons + 6 sliders + 5 simulation control buttons = 16 interactive elements

All organized vertically for easy scrolling and access!
