"""
Mobile Robot Simulator - Main Entry Point

Educational simulator demonstrating mobile robot control concepts.
Based on GeorgiaTech's "Control of Mobile Robots" course.
"""

import pygame
import sys
import numpy as np
import config

from config import *
from robot import RobotWithOdometry
from controllers import (GoToGoalController, ObstacleAvoidController,
                        WallFollowController, ManualController, HybridController,
                        unicycle_to_differential)
from environment import World, CircleObstacle, RectangleObstacle
from visualization import Renderer, world_to_screen, screen_to_world
from sensors import RangeSensorArray
from gui import ControlPanel, SimulationControlPanel


class Simulator:
    """Main simulator class."""

    def __init__(self):
        # Initialize Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Mobile Robot Simulator - Interactive Lab")
        self.clock = pygame.time.Clock()
        self.running = True

        # Create world
        self.world = World(WORLD_WIDTH, WORLD_HEIGHT)

        # Create robot with odometry
        start_x, start_y = 1.0, 1.0
        self.robot = RobotWithOdometry(start_x, start_y, phi=0.0, encoder_noise=ENCODER_NOISE_STD)

        # Create sensors
        self.sensors = RangeSensorArray(NUM_SENSORS, SENSOR_MAX_RANGE)

        # Create all controllers
        self.controllers = {
            "Go-to-Goal": GoToGoalController(),
            "Avoid Obstacles": ObstacleAvoidController(safe_distance=0.6),
            "Wall Follow": WallFollowController(desired_distance=0.5, side='left'),
            "Manual": ManualController(),
            "Hybrid (Auto)": HybridController()
        }
        self.current_mode = "Go-to-Goal"
        self.controller = self.controllers[self.current_mode]

        # GUI Control Panel (scrollable)
        SIM_PANEL_HEIGHT = 180  # Height for simulation controls
        main_panel_height = WINDOW_HEIGHT - SIM_PANEL_HEIGHT
        self.control_panel = ControlPanel(GUI_PANEL_X, 0, GUI_PANEL_WIDTH, main_panel_height)
        self.control_panel.set_active_mode(self.current_mode)

        # Simulation Control Panel (fixed at bottom)
        sim_panel_y = main_panel_height
        self.sim_control_panel = SimulationControlPanel(GUI_PANEL_X, sim_panel_y, GUI_PANEL_WIDTH, SIM_PANEL_HEIGHT)

        # Renderer
        self.renderer = Renderer(self.screen)

        # Simulation state
        self.dt = 1.0 / FPS
        self.paused = False
        self.sim_speed = 1.0  # Simulation speed multiplier

        # Control diagnostics (for display)
        self.v_r = 0.0
        self.v_l = 0.0
        self.v = 0.0
        self.omega = 0.0
        self.v_desired = 0.0  # Before saturation
        self.omega_desired = 0.0  # Before saturation

        # Add some example obstacles
        self.world.add_obstacle(CircleObstacle(6.0, 4.0, 0.5))
        self.world.add_obstacle(RectangleObstacle(3.0, 2.0, 1.0, 0.5))
        self.world.add_obstacle(CircleObstacle(9.0, 2.0, 0.4))

    def handle_events(self):
        """Process user input events."""
        for event in pygame.event.get():
            # Main control panel events
            gui_result = self.control_panel.handle_event(event)

            # Handle mode change
            if gui_result['mode']:
                self.switch_mode(gui_result['mode'])

            # Handle distance mode toggle
            if gui_result['distance_mode'] is not None:
                config.USE_DISTANCE_CONTROLLER = gui_result['distance_mode']
                mode = "PD Controller" if config.USE_DISTANCE_CONTROLLER else "Constant Velocity"
                print(f"Distance mode: {mode}")

            # Handle threshold toggle
            if gui_result['threshold'] is not None:
                config.USE_GOAL_THRESHOLD = gui_result['threshold']
                status = "ENABLED" if config.USE_GOAL_THRESHOLD else "DISABLED"
                print(f"Goal threshold {status}")

            # Simulation control panel events
            sim_result = self.sim_control_panel.handle_event(event)

            # Handle pause button
            if sim_result['pause'] is not None:
                self.paused = sim_result['pause']
                status = "PAUSED" if self.paused else "RESUMED"
                print(f"Simulation {status}")

            # Handle speed change
            if sim_result['speed'] is not None:
                self.sim_speed = sim_result['speed']
                print(f"Simulation speed: {self.sim_speed}x")

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self.reset()
                elif event.key == pygame.K_c:
                    self.world.clear_obstacles()
                elif event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                    # Update GUI pause button to match
                    self.sim_control_panel.pause_button.active = self.paused
                    if self.paused:
                        self.sim_control_panel.pause_button.text = "> Play"
                        self.sim_control_panel.pause_button.color = (80, 180, 80)
                    else:
                        self.sim_control_panel.pause_button.text = "|| Pause"
                        self.sim_control_panel.pause_button.color = (200, 80, 80)

                # Simulation speed controls
                elif event.key == pygame.K_LEFTBRACKET or event.key == pygame.K_MINUS:
                    # Decrease speed
                    self.sim_speed = max(0.1, self.sim_speed - 0.1)
                    print(f"Simulation speed: {self.sim_speed:.1f}x")
                elif event.key == pygame.K_RIGHTBRACKET or event.key == pygame.K_EQUALS:
                    # Increase speed
                    self.sim_speed = min(5.0, self.sim_speed + 0.1)
                    print(f"Simulation speed: {self.sim_speed:.1f}x")

                # Preset speeds (number keys)
                elif event.key == pygame.K_1:
                    self.sim_speed = 0.1
                    self.control_panel.set_speed(0.1)
                    print(f"Simulation speed: {self.sim_speed:.1f}x (slow motion)")
                elif event.key == pygame.K_2:
                    self.sim_speed = 0.25
                    print(f"Simulation speed: {self.sim_speed:.1f}x")
                elif event.key == pygame.K_3:
                    self.sim_speed = 0.5
                    self.control_panel.set_speed(0.5)
                    print(f"Simulation speed: {self.sim_speed:.1f}x")
                elif event.key == pygame.K_4:
                    self.sim_speed = 0.75
                    print(f"Simulation speed: {self.sim_speed:.1f}x")
                elif event.key == pygame.K_5:
                    self.sim_speed = 1.0
                    self.control_panel.set_speed(1.0)
                    print(f"Simulation speed: {self.sim_speed:.1f}x (normal)")
                elif event.key == pygame.K_6:
                    self.sim_speed = 2.0
                    self.control_panel.set_speed(2.0)
                    print(f"Simulation speed: {self.sim_speed:.1f}x (fast)")

                # Manual control keys (WASD)
                elif self.current_mode == "Manual":
                    self._handle_manual_control(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Ignore clicks on GUI panel
                if mouse_x >= GUI_PANEL_X:
                    continue

                world_x, world_y = screen_to_world(mouse_x, mouse_y)

                if event.button == 1:  # Left click - set goal
                    if self.world.is_in_bounds(world_x, world_y):
                        self.world.set_goal(world_x, world_y)
                        # Set goal for controllers that need it
                        if hasattr(self.controller, 'set_goal'):
                            self.controller.set_goal(world_x, world_y)

                elif event.button == 3:  # Right click - add obstacle
                    if self.world.is_in_bounds(world_x, world_y):
                        obstacle = CircleObstacle(world_x, world_y, 0.3)
                        self.world.add_obstacle(obstacle)

    def _handle_manual_control(self, event):
        """Handle keyboard input for manual control mode."""
        manual_controller = self.controllers["Manual"]

        if event.key == pygame.K_w:
            manual_controller.set_velocities(0.5, 0.0)
        elif event.key == pygame.K_s:
            manual_controller.set_velocities(-0.5, 0.0)
        elif event.key == pygame.K_a:
            manual_controller.set_velocities(0.0, 1.0)
        elif event.key == pygame.K_d:
            manual_controller.set_velocities(0.0, -1.0)
        elif event.key == pygame.K_q:
            manual_controller.set_velocities(0.0, 0.0)  # Stop

    def switch_mode(self, mode_name):
        """Switch to a different behavior mode."""
        self.current_mode = mode_name
        self.controller = self.controllers[mode_name]
        print(f"Switched to mode: {mode_name}")

    def update(self):
        """Update simulation state."""
        if self.paused:
            return

        # Apply GUI slider values to controllers and robot
        self._apply_gui_parameters()

        # Get robot state (CONTROLLER USES ODOMETRY - realistic!)
        # Controllers only know the estimated position, not true position
        robot_state = self.robot.get_odom_state()
        x_odom, y_odom, phi_odom = robot_state

        # Get true state for sensors (sensors see real world)
        x_true, y_true, phi_true = self.robot.get_true_state()

        # Adjust dt by simulation speed
        dt_scaled = self.dt * self.sim_speed

        # Measure sensors from TRUE position (sensors see reality)
        sensor_readings = self.sensors.measure_all(x_true, y_true, phi_true, self.world)

        # Compute control based on current mode (uses ODOMETRY state)
        if self.current_mode in ["Avoid Obstacles", "Wall Follow"]:
            v, omega = self.controller.compute_control(robot_state, sensor_readings, dt_scaled)
        elif self.current_mode == "Hybrid (Auto)":
            v, omega = self.controller.compute_control(robot_state, sensor_readings, dt_scaled)
        elif self.current_mode == "Manual":
            v, omega = self.controller.compute_control(robot_state, dt_scaled)
        else:  # Go-to-Goal
            v, omega = self.controller.compute_control(robot_state, dt_scaled)

        # Store desired (potentially saturated) values for diagnostics
        self.v_desired = v
        self.omega_desired = omega

        # Check saturation
        max_v = config.MAX_VELOCITY
        max_omega = config.MAX_ANGULAR_VEL

        self.v_saturated = abs(v) >= max_v * 0.99  # Within 1% of limit
        self.omega_saturated = abs(omega) >= max_omega * 0.99

        # Convert to wheel velocities
        v_r, v_l = unicycle_to_differential(v, omega)

        # Store for diagnostics display
        self.v = v
        self.omega = omega
        self.v_r = v_r
        self.v_l = v_l

        # Update robot with scaled timestep
        self.robot.update(v_r, v_l, dt_scaled)

        # Check collisions in real world (optional - just for visualization feedback)
        if self.world.is_collision(x_true, y_true):
            pass  # Could add collision response here

    def _apply_gui_parameters(self):
        """Apply GUI slider values to controllers and robot parameters."""
        # Update Distance Controller gains
        kp_dist = self.control_panel.get_value("Kp_dist")
        kd_dist = self.control_panel.get_value("Kd_dist")

        # Update Heading Controller (PID) gains
        kp = self.control_panel.get_value("Kp")
        ki = self.control_panel.get_value("Ki")
        kd = self.control_panel.get_value("Kd")

        # Apply to Go-to-Goal controller (has both distance and heading controllers)
        go_to_goal = self.controllers["Go-to-Goal"]
        go_to_goal.kp_distance = kp_dist
        go_to_goal.kd_distance = kd_dist
        go_to_goal.angle_pid.Kp = kp
        go_to_goal.angle_pid.Ki = ki
        go_to_goal.angle_pid.Kd = kd

        # Apply to Hybrid controller's internal go-to-goal
        hybrid = self.controllers["Hybrid (Auto)"]
        hybrid.go_to_goal.kp_distance = kp_dist
        hybrid.go_to_goal.kd_distance = kd_dist
        hybrid.go_to_goal.angle_pid.Kp = kp
        hybrid.go_to_goal.angle_pid.Ki = ki
        hybrid.go_to_goal.angle_pid.Kd = kd

        # Update odometry noise
        noise = self.control_panel.get_value("Noise")
        self.robot.encoder_L.noise_std = noise
        self.robot.encoder_R.noise_std = noise

        # Update encoder resolution (ticks per revolution)
        resolution = int(self.control_panel.get_value("Resolution"))
        self.robot.encoder_L.ticks_per_rev = resolution
        self.robot.encoder_R.ticks_per_rev = resolution

        # Update robot max velocities in config module
        # These are used in controller clipping
        import config
        config.MAX_VELOCITY = self.control_panel.get_value("Max Speed")
        config.MAX_ANGULAR_VEL = self.control_panel.get_value("Max Omega")

    def render(self):
        """Render the current state."""
        # Draw background
        self.renderer.draw_grid()

        # Draw obstacles
        for obstacle in self.world.obstacles:
            self.renderer.draw_obstacle(obstacle)

        # Draw goal
        if self.world.goal is not None:
            self.renderer.draw_goal(self.world.goal[0], self.world.goal[1])

        # Draw trajectories
        if SHOW_ODOMETRY:
            self.renderer.draw_trajectory(self.robot.odom_trajectory, COLOR_TRAJECTORY_ODOM)
        self.renderer.draw_trajectory(self.robot.robot.trajectory, COLOR_TRAJECTORY_TRUE)

        # Draw sensors
        if SHOW_SENSORS:
            x, y, phi = self.robot.get_true_state()
            self.renderer.draw_sensors(x, y, phi, self.sensors)

        # Draw robot (odometry estimate)
        if SHOW_ODOMETRY:
            x_odom, y_odom, phi_odom = self.robot.get_odom_state()
            self.renderer.draw_robot(x_odom, y_odom, phi_odom, COLOR_ROBOT_ODOM, "Odom")

        # Draw robot (true state)
        x, y, phi = self.robot.get_true_state()
        self.renderer.draw_robot(x, y, phi, COLOR_ROBOT_TRUE, "True")

        # Draw status overlay (top left)
        self._draw_status_overlay()

        # Draw GUI control panel
        self.control_panel.draw(self.screen)

        # Draw simulation control panel (fixed at bottom)
        self.sim_control_panel.draw(self.screen)

        # Update display
        pygame.display.flip()

    def _draw_status_overlay(self):
        """Draw comprehensive diagnostics overlay."""
        x, y, phi = self.robot.get_true_state()

        # Get current behavior name for Hybrid mode
        behavior_text = self.current_mode
        if self.current_mode == "Hybrid (Auto)":
            current_behavior = self.controllers["Hybrid (Auto)"].get_current_behavior()
            behavior_text = f"Hybrid: {current_behavior}"

        # Background panel - larger now
        panel_width = 440
        panel_height = 500
        panel = pygame.Surface((panel_width, panel_height))
        panel.set_alpha(220)
        panel.fill((240, 240, 250))
        self.screen.blit(panel, (10, 10))

        # Display info
        info_x = 20
        info_y = 20
        line_height = 22

        # === HEADER ===
        fps = self.clock.get_fps()
        self.renderer.draw_text(f"FPS: {fps:.0f}", info_x, info_y, (100, 100, 100))
        info_y += line_height

        # Simulation speed and pause status
        if self.paused:
            self.renderer.draw_text("|| PAUSED", info_x, info_y, (200, 0, 0))
        else:
            speed_color = (0, 150, 0) if self.sim_speed == 1.0 else (200, 100, 0)
            self.renderer.draw_text(f"Speed: {self.sim_speed:.1f}x", info_x, info_y, speed_color)
        info_y += line_height + 5

        # === ROBOT MODEL ===
        self.renderer.draw_text("ROBOT MODEL", info_x, info_y, (0, 100, 200))
        info_y += line_height
        self.renderer.draw_text(f"  Type: Differential Drive", info_x, info_y, (60, 60, 60))
        info_y += line_height
        self.renderer.draw_text(f"  Wheel Radius (R): {WHEEL_RADIUS:.3f} m", info_x, info_y, (60, 60, 60))
        info_y += line_height
        self.renderer.draw_text(f"  Wheelbase (L): {WHEELBASE:.3f} m", info_x, info_y, (60, 60, 60))
        info_y += line_height + 5

        # === WHEEL VELOCITIES ===
        self.renderer.draw_text("WHEEL VELOCITIES", info_x, info_y, (0, 100, 200))
        info_y += line_height
        self.renderer.draw_text(f"  v_right: {self.v_r:+.3f} m/s", info_x, info_y, (60, 60, 60))
        info_y += line_height
        self.renderer.draw_text(f"  v_left:  {self.v_l:+.3f} m/s", info_x, info_y, (60, 60, 60))
        info_y += line_height
        v_avg = 0.5 * (self.v_r + self.v_l)
        self.renderer.draw_text(f"  v_avg:   {v_avg:+.3f} m/s", info_x, info_y, (60, 60, 60))
        info_y += line_height + 5

        # === UNICYCLE MODEL ===
        self.renderer.draw_text("UNICYCLE MODEL", info_x, info_y, (0, 100, 200))
        info_y += line_height

        # Linear velocity with saturation indicator
        v_color = (200, 0, 0) if self.v_saturated else (60, 60, 60)
        v_indicator = " [!SAT]" if self.v_saturated else ""
        self.renderer.draw_text(f"  v (linear):  {self.v:+.3f} m/s{v_indicator}", info_x, info_y, v_color)
        info_y += line_height

        # Angular velocity with saturation indicator
        omega_deg = np.degrees(self.omega)
        omega_color = (200, 0, 0) if self.omega_saturated else (60, 60, 60)
        omega_indicator = " [!SAT]" if self.omega_saturated else ""
        self.renderer.draw_text(f"  ω (angular): {self.omega:+.3f} rad/s{omega_indicator}", info_x, info_y, omega_color)
        info_y += line_height

        # Show saturation limits
        if self.v_saturated or self.omega_saturated:
            self.renderer.draw_text(f"  Limits: v_max={config.MAX_VELOCITY:.2f}, ω_max={config.MAX_ANGULAR_VEL:.2f}", info_x, info_y, (150, 100, 0))
            info_y += line_height

        info_y += 5

        # === BEHAVIOR MODE ===
        self.renderer.draw_text("BEHAVIOR MODE", info_x, info_y, (0, 100, 200))
        info_y += line_height
        self.renderer.draw_text(f"  Mode: {behavior_text}", info_x, info_y, (60, 60, 60))
        info_y += line_height

        # Goal info (if applicable)
        if self.current_mode == "Go-to-Goal" or (self.current_mode == "Hybrid (Auto)" and "Goal" in behavior_text):
            if self.world.goal is not None:
                goal_x, goal_y = self.world.goal
                self.renderer.draw_text(f"  Goal: ({goal_x:.2f}, {goal_y:.2f})", info_x, info_y, (60, 60, 60))
                info_y += line_height

                # Threshold status
                threshold_status = "ON" if config.USE_GOAL_THRESHOLD else "OFF"
                threshold_color = (100, 200, 100) if config.USE_GOAL_THRESHOLD else (150, 150, 150)
                self.renderer.draw_text(f"  Threshold: {threshold_status}", info_x, info_y, threshold_color)
                info_y += line_height
            else:
                self.renderer.draw_text(f"  No goal set (click to set)", info_x, info_y, (150, 150, 150))
                info_y += line_height

        elif self.current_mode == "Manual":
            self.renderer.draw_text(f"  Use WASD keys to control", info_x, info_y, (60, 60, 60))
            info_y += line_height
            self.renderer.draw_text(f"  W=fwd, S=back, A=left, D=right, Q=stop", info_x, info_y, (80, 80, 80))
            info_y += line_height

        info_y += 5

        # ===== DISTANCE CONTROLLER =====
        if hasattr(self.controller, 'kp_distance') or self.current_mode == "Hybrid (Auto)":
            # Display mode
            if config.USE_DISTANCE_CONTROLLER:
                self.renderer.draw_text("DISTANCE CONTROLLER (PD)", info_x, info_y, (0, 150, 100))
            else:
                self.renderer.draw_text("DISTANCE CONTROLLER (Constant V)", info_x, info_y, (150, 0, 150))
            info_y += line_height

            # Get active controller
            active_controller = self.controller
            if self.current_mode == "Hybrid (Auto)":
                active_controller = self.controllers["Hybrid (Auto)"].go_to_goal

            if config.USE_DISTANCE_CONTROLLER:
                # PD Controller mode
                kp_dist = self.control_panel.get_value("Kp_dist")
                kd_dist = self.control_panel.get_value("Kd_dist")

                # Show control law
                if kd_dist > 0.001:
                    self.renderer.draw_text(f"  Law: v = Kp*dist + Kd*d(dist)/dt", info_x, info_y, (80, 80, 80))
                else:
                    self.renderer.draw_text(f"  Law: v = Kp*dist", info_x, info_y, (80, 80, 80))
                info_y += line_height

                # Show gains
                self.renderer.draw_text(f"  Gains: Kp={kp_dist:.2f}, Kd={kd_dist:.2f}", info_x, info_y, (60, 60, 60))
                info_y += line_height
            else:
                # Constant velocity mode
                self.renderer.draw_text(f"  Law: v = {config.CONSTANT_VELOCITY} m/s (constant)", info_x, info_y, (80, 80, 80))
                info_y += line_height

            # Show error and components (if goal-to-goal mode)
            if hasattr(active_controller, 'distance_error'):
                dist_error = active_controller.distance_error
                self.renderer.draw_text(f"  Error (distance): {dist_error:.3f} m", info_x, info_y, (60, 60, 60))
                info_y += line_height

                if config.USE_DISTANCE_CONTROLLER:
                    # Show PD controller components
                    P_term = active_controller.distance_P_term
                    D_term = active_controller.distance_D_term
                    self.renderer.draw_text(f"  P-term: {P_term:+.4f} m/s", info_x, info_y, (80, 80, 80))
                    info_y += line_height
                    kd_dist = self.control_panel.get_value("Kd_dist")
                    if kd_dist > 0.001:
                        self.renderer.draw_text(f"  D-term: {D_term:+.4f} m/s", info_x, info_y, (80, 80, 80))
                        info_y += line_height

                # Show output
                self.renderer.draw_text(f"  Output: v = {self.v:+.3f} m/s", info_x, info_y, (60, 60, 60))
                info_y += line_height

        info_y += 5

        # ===== HEADING CONTROLLER (PID controls angular velocity omega) =====
        if hasattr(self.controller, 'angle_pid') or self.current_mode == "Hybrid (Auto)":
            self.renderer.draw_text("HEADING CONTROLLER (PID)", info_x, info_y, (150, 0, 150))
            info_y += line_height

            kp = self.control_panel.get_value("Kp")
            ki = self.control_panel.get_value("Ki")
            kd = self.control_panel.get_value("Kd")

            # Get PID object
            pid = self.controller.angle_pid if hasattr(self.controller, 'angle_pid') else self.controllers["Hybrid (Auto)"].go_to_goal.angle_pid

            # Show control law
            self.renderer.draw_text(f"  Law: omega = Kp*e + Ki*INT(e) + Kd*de/dt", info_x, info_y, (80, 80, 80))
            info_y += line_height

            # Show gains
            self.renderer.draw_text(f"  Gains: Kp={kp:.2f}, Ki={ki:.2f}, Kd={kd:.2f}", info_x, info_y, (60, 60, 60))
            info_y += line_height

            # Show heading error (if goal-to-goal mode)
            if self.world.goal is not None and (self.current_mode == "Go-to-Goal" or "Goal" in behavior_text):
                x_robot, y_robot, phi = self.robot.get_true_state()
                goal_x, goal_y = self.world.goal
                desired_heading = np.arctan2(goal_y - y_robot, goal_x - x_robot)
                heading_error = np.arctan2(np.sin(desired_heading - phi), np.cos(desired_heading - phi))

                self.renderer.draw_text(f"  Error (heading): {heading_error:+.3f} rad", info_x, info_y, (60, 60, 60))
                info_y += line_height

            # Show PID components breakdown
            self.renderer.draw_text(f"  P-term: {pid.P_term:+.4f} rad/s", info_x, info_y, (80, 80, 80))
            info_y += line_height
            self.renderer.draw_text(f"  I-term: {pid.I_term:+.4f} rad/s", info_x, info_y, (80, 80, 80))
            info_y += line_height
            self.renderer.draw_text(f"  D-term: {pid.D_term:+.4f} rad/s", info_x, info_y, (80, 80, 80))
            info_y += line_height
            self.renderer.draw_text(f"  Accum. INT(e): {pid.integral:+.3f} rad*s", info_x, info_y, (80, 80, 80))
            info_y += line_height

            # Show output
            self.renderer.draw_text(f"  Output: omega = {self.omega:+.3f} rad/s", info_x, info_y, (60, 60, 60))
            info_y += line_height

            # Compute closed-loop poles for heading control
            # System: φ_dot = ω, where ω = PID(φ_error)
            # PID: ω = Kp*e + Ki*∫e + Kd*de/dt
            # State-space: [e, ∫e, de/dt] with φ_error = e

            if ki > 0.001:
                # Full PID: 3rd order system
                # Characteristic equation: s³ + Kd·s² + Kp·s + Ki = 0
                coeffs = [1, kd, kp, ki]
                poles = np.roots(coeffs)

                # Display poles
                pole_strs = []
                for pole in poles:
                    if np.abs(pole.imag) < 0.01:  # Real pole
                        pole_strs.append(f"{pole.real:.2f}")
                    else:  # Complex pole (only show once per conjugate pair)
                        if pole.imag > 0:
                            pole_strs.append(f"{pole.real:.2f}±{abs(pole.imag):.2f}j")

                pole_text = ", ".join(pole_strs[:2])  # Show first 2 (conjugate pair counts as 1)
                self.renderer.draw_text(f"  Poles: {pole_text}", info_x, info_y, (100, 80, 60))
                info_y += line_height

                # Check stability
                stable = all(p.real < 0 for p in poles)
                status = "Stable (OK)" if stable else "Unstable (X)"
                color = (0, 150, 0) if stable else (200, 0, 0)
                self.renderer.draw_text(f"  System: {status}", info_x, info_y, color)
                info_y += line_height

            elif kp > 0.001:
                # PD controller (Ki ≈ 0): 2nd order system
                # Characteristic equation: s² + Kd·s + Kp = 0
                # Poles: s = (-Kd ± sqrt(Kd² - 4Kp)) / 2
                discriminant = kd*kd - 4*kp
                if discriminant >= 0:
                    # Real poles
                    pole1 = (-kd + np.sqrt(discriminant)) / 2
                    pole2 = (-kd - np.sqrt(discriminant)) / 2
                    self.renderer.draw_text(f"  Poles: {pole1:.2f}, {pole2:.2f} (real)", info_x, info_y, (100, 80, 60))
                else:
                    # Complex conjugate poles
                    real_part = -kd / 2
                    imag_part = np.sqrt(-discriminant) / 2
                    damping = -real_part / np.sqrt(kp) if kp > 0 else 0
                    wn = np.sqrt(kp)
                    self.renderer.draw_text(f"  Poles: {real_part:.2f}±{imag_part:.2f}j", info_x, info_y, (100, 80, 60))
                    info_y += line_height
                    self.renderer.draw_text(f"  ζ={damping:.3f}, ωn={wn:.3f} rad/s", info_x, info_y, (120, 100, 80))
                info_y += line_height

    def reset(self):
        """Reset simulation."""
        self.robot.reset(1.0, 1.0, 0.0)
        # Reset all controller PIDs
        for controller in self.controllers.values():
            if hasattr(controller, 'angle_pid'):
                controller.angle_pid.reset()

    def run(self):
        """Main game loop."""
        print("=" * 70)
        print(" " * 15 + "MOBILE ROBOT SIMULATOR - Interactive Lab")
        print("=" * 70)
        print("\nMouse Controls:")
        print("  Left Click      - Set goal position")
        print("  Right Click     - Add circular obstacle")
        print("  GUI Buttons     - Switch behavior modes")
        print("  GUI Sliders     - Tune parameters in real-time")
        print("\nKeyboard Controls:")
        print("  R               - Reset robot")
        print("  C               - Clear obstacles")
        print("  SPACE           - Pause/Resume")
        print("  ESC             - Quit")
        print("\nSimulation Speed Controls:")
        print("  1-6             - Preset speeds (0.1x, 0.25x, 0.5x, 0.75x, 1.0x, 2.0x)")
        print("  [ or -          - Decrease speed")
        print("  ] or =          - Increase speed")
        print("  (Tip: Use slow-mo to read diagnostics!)")
        print("\nManual Mode (WASD when Manual mode active):")
        print("  W               - Forward")
        print("  S               - Backward")
        print("  A               - Turn left")
        print("  D               - Turn right")
        print("  Q               - Stop")
        print("\nBehavior Modes:")
        print("  1. Go-to-Goal     - Navigate to clicked goal")
        print("  2. Avoid Obstacles - Reactive obstacle avoidance")
        print("  3. Wall Follow    - Follow walls at fixed distance")
        print("  4. Manual         - Keyboard control (WASD)")
        print("  5. Hybrid (Auto)  - Auto-switch between behaviors")
        print("\nStarting simulation...")
        print("=" * 70)

        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

        pygame.quit()
        print("\nSimulation ended.")


def main():
    """Entry point."""
    simulator = Simulator()
    simulator.run()


if __name__ == "__main__":
    main()
