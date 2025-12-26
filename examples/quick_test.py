"""
Quick test to verify installation is working.

Run this to make sure everything is set up correctly:
    python examples/quick_test.py
"""

import sys
import numpy as np
import matplotlib.pyplot as plt

# Windows-friendly output (no emojis in terminal)
print("=" * 50)
print("Testing installation...")
print("=" * 50 + "\n")

# Test 1: NumPy
try:
    import numpy as np
    print("[OK] NumPy installed:", np.__version__)
except ImportError:
    print("[FAIL] NumPy not found. Run: pip install numpy")
    sys.exit(1)

# Test 2: Matplotlib
try:
    import matplotlib
    print("[OK] Matplotlib installed:", matplotlib.__version__)
except ImportError:
    print("[FAIL] Matplotlib not found. Run: pip install matplotlib")
    sys.exit(1)

# Test 3: SciPy
try:
    import scipy
    print("[OK] SciPy installed:", scipy.__version__)
except ImportError:
    print("[FAIL] SciPy not found. Run: pip install scipy")
    sys.exit(1)

# Test 4: Control library
try:
    import control
    print("[OK] Python Control installed:", control.__version__)
except ImportError:
    print("[FAIL] Python Control not found. Run: pip install control")
    sys.exit(1)

# Test 5: Try importing our robot model
try:
    sys.path.insert(0, 'src')
    from mobile_robots.models.differential_drive import DifferentialDriveRobot
    print("[OK] DifferentialDriveRobot imported successfully")
except ImportError as e:
    print(f"[FAIL] Could not import DifferentialDriveRobot: {e}")
    print("   Make sure you're running from the project root directory")
    sys.exit(1)

# Test 6: Run a simple simulation
print("\nRunning test simulation...")
robot = DifferentialDriveRobot(x=0, y=0, phi=0)

dt = 0.01
T = 2.0
steps = int(T / dt)

# Drive in a circle
v_r = 0.5
v_l = 0.3

for _ in range(steps):
    robot.update(v_r, v_l, dt)

trajectory = robot.get_trajectory()

print(f"   Simulated {steps} timesteps")
print(f"   Final position: ({robot.state[0]:.2f}, {robot.state[1]:.2f})")
print(f"   Points in trajectory: {len(trajectory)}")

# Test 7: Create a simple plot
print("\nCreating test plot...")
plt.figure(figsize=(8, 6))
plt.plot(trajectory[:, 0], trajectory[:, 1], 'b-', linewidth=2)
plt.plot(trajectory[0, 0], trajectory[0, 1], 'go', markersize=10, label='Start')
plt.plot(trajectory[-1, 0], trajectory[-1, 1], 'ro', markersize=10, label='End')
plt.xlabel('X (m)')
plt.ylabel('Y (m)')
plt.title('Test Simulation - Circular Path')
plt.grid(True, alpha=0.3)
plt.legend()
plt.axis('equal')
plt.tight_layout()

# Save instead of show (so it works in any environment)
plt.savefig('test_output.png', dpi=100)
print("   [OK] Plot saved as 'test_output.png'")

print("\n" + "="*50)
print("SUCCESS! All tests passed!")
print("="*50)
print("\nNext steps:")
print("1. Open notebooks/module_2_robot_models/01_differential_drive.ipynb")
print("2. Select your Python kernel")
print("3. Run the cells (Shift+Enter)")
print("\nHappy learning!")
