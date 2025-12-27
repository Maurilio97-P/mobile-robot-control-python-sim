"""
Pygame visualization for the mobile robot simulator.
"""

import pygame
import numpy as np
from config import *


def world_to_screen(x, y):
    """Convert world coordinates (meters) to screen coordinates (pixels)."""
    screen_x = int(x * PIXELS_PER_METER)
    screen_y = int(WINDOW_HEIGHT - y * PIXELS_PER_METER)
    return screen_x, screen_y


def screen_to_world(screen_x, screen_y):
    """Convert screen coordinates (pixels) to world coordinates (meters)."""
    x = screen_x / PIXELS_PER_METER
    y = (WINDOW_HEIGHT - screen_y) / PIXELS_PER_METER
    return x, y


class Renderer:
    """Handles all Pygame rendering."""

    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)

    def draw_grid(self):
        """Draw background grid."""
        self.screen.fill(COLOR_BACKGROUND)

        # Draw grid lines every meter
        for i in range(int(WORLD_WIDTH) + 1):
            x_screen, _ = world_to_screen(i, 0)
            pygame.draw.line(self.screen, COLOR_GRID,
                           (x_screen, 0), (x_screen, WINDOW_HEIGHT), 1)

        for i in range(int(WORLD_HEIGHT) + 1):
            _, y_screen = world_to_screen(0, i)
            pygame.draw.line(self.screen, COLOR_GRID,
                           (0, y_screen), (WINDOW_WIDTH, y_screen), 1)

    def draw_robot(self, x, y, phi, color, label=""):
        """
        Draw robot with both unicycle (circle) and differential drive (wheels) representation.

        Shows:
        - Circle body (unicycle model abstraction)
        - Two wheels separated by wheelbase L (differential drive physical model)
        - Axle connecting wheels
        - Heading arrow

        Args:
            x, y: position (meters)
            phi: heading (radians)
            color: RGB tuple
            label: text label
        """
        screen_x, screen_y = world_to_screen(x, y)
        radius_pixels = int(ROBOT_RADIUS * PIXELS_PER_METER)

        # Convert robot dimensions to pixels
        wheelbase_pixels = int(WHEELBASE * PIXELS_PER_METER)
        wheel_radius_pixels = int(WHEEL_RADIUS * PIXELS_PER_METER)

        # Wheel dimensions (rectangles)
        wheel_width = wheel_radius_pixels * 2  # Wheel thickness
        wheel_height = int(wheel_radius_pixels * 3)  # Wheel length (visible part)

        # Axle dimensions
        axle_width = wheelbase_pixels
        axle_height = max(3, int(wheelbase_pixels * 0.1))  # Thin axle

        # Calculate wheel positions (perpendicular to heading)
        # Axle is perpendicular to heading direction
        # Left wheel is at +L/2 perpendicular to heading (left side when looking forward)
        # Right wheel is at -L/2 perpendicular to heading (right side when looking forward)
        half_wheelbase = wheelbase_pixels / 2
        perp_angle = phi + np.pi / 2  # Perpendicular to heading

        # Left wheel center (90° counterclockwise from heading)
        left_x = screen_x + int(half_wheelbase * np.cos(perp_angle))
        left_y = screen_y - int(half_wheelbase * np.sin(perp_angle))

        # Right wheel center (90° clockwise from heading)
        right_x = screen_x - int(half_wheelbase * np.cos(perp_angle))
        right_y = screen_y + int(half_wheelbase * np.sin(perp_angle))

        # Draw axle (line connecting wheels, perpendicular to heading)
        pygame.draw.line(self.screen, (80, 80, 80),
                        (int(left_x), int(left_y)),
                        (int(right_x), int(right_y)),
                        max(2, axle_height))

        # Draw wheels as rotated rectangles using polygon drawing
        # Each wheel is a rectangle aligned with heading direction
        def draw_wheel_rect(center_x, center_y, width, height, angle):
            """Draw a rotated rectangle (wheel) using same math as heading arrow."""
            # Calculate corner offsets in local coords
            hw = width / 2  # half width
            hh = height / 2  # half height

            # Four corners in local coords (before rotation)
            corners_local = [
                (-hw, -hh),  # top-left
                (hw, -hh),   # top-right
                (hw, hh),    # bottom-right
                (-hw, hh)    # bottom-left
            ]

            # Rotate each corner by angle phi and translate to center
            corners_screen = []
            for dx, dy in corners_local:
                # Rotate by angle (same as heading arrow math)
                rotated_x = dx * np.cos(angle) - dy * np.sin(angle)
                rotated_y = dx * np.sin(angle) + dy * np.cos(angle)
                # Translate to screen position (y is flipped in pygame)
                screen_corner_x = center_x + rotated_x
                screen_corner_y = center_y - rotated_y  # Negative for screen coords
                corners_screen.append((int(screen_corner_x), int(screen_corner_y)))

            # Draw filled polygon
            pygame.draw.polygon(self.screen, (40, 40, 40), corners_screen)
            # Draw border
            pygame.draw.polygon(self.screen, (0, 0, 0), corners_screen, 2)

        # Draw left wheel (aligned with heading phi)
        draw_wheel_rect(left_x, left_y, wheel_width, wheel_height, phi)

        # Draw right wheel (aligned with heading phi)
        draw_wheel_rect(right_x, right_y, wheel_width, wheel_height, phi)

        # Robot body (circle) - drawn on top for unicycle representation
        pygame.draw.circle(self.screen, color, (screen_x, screen_y), radius_pixels)
        pygame.draw.circle(self.screen, (0, 0, 0), (screen_x, screen_y), radius_pixels, 2)

        # Heading arrow (on top of everything)
        arrow_length = radius_pixels * 1.5
        end_x = screen_x + int(arrow_length * np.cos(phi))
        end_y = screen_y - int(arrow_length * np.sin(phi))  # Negative for screen coords
        pygame.draw.line(self.screen, (0, 0, 0), (screen_x, screen_y), (end_x, end_y), 3)

        # Label
        if label:
            text = self.small_font.render(label, True, COLOR_TEXT)
            self.screen.blit(text, (screen_x + radius_pixels + 5, screen_y - 10))

    def draw_trajectory(self, trajectory, color, max_points=TRAJECTORY_LENGTH):
        """
        Draw robot trajectory.

        Args:
            trajectory: list of [x, y, phi] states
            color: RGB tuple
            max_points: maximum points to draw (most recent)
        """
        if len(trajectory) < 2:
            return

        # Draw only recent points
        recent = trajectory[-max_points:]

        points = []
        for state in recent:
            x, y = state[0], state[1]
            screen_x, screen_y = world_to_screen(x, y)
            points.append((screen_x, screen_y))

        if len(points) > 1:
            pygame.draw.lines(self.screen, color, False, points, 2)

    def draw_goal(self, x, y):
        """Draw goal marker."""
        screen_x, screen_y = world_to_screen(x, y)
        radius = int(0.2 * PIXELS_PER_METER)

        # Outer circle
        pygame.draw.circle(self.screen, COLOR_GOAL, (screen_x, screen_y), radius)
        pygame.draw.circle(self.screen, (0, 0, 0), (screen_x, screen_y), radius, 2)

        # Inner cross
        pygame.draw.line(self.screen, (255, 255, 255),
                        (screen_x - radius//2, screen_y),
                        (screen_x + radius//2, screen_y), 2)
        pygame.draw.line(self.screen, (255, 255, 255),
                        (screen_x, screen_y - radius//2),
                        (screen_x, screen_y + radius//2), 2)

    def draw_obstacle(self, obstacle):
        """Draw an obstacle."""
        from environment import CircleObstacle, RectangleObstacle

        if isinstance(obstacle, CircleObstacle):
            screen_x, screen_y = world_to_screen(obstacle.x, obstacle.y)
            radius_pixels = int(obstacle.radius * PIXELS_PER_METER)
            pygame.draw.circle(self.screen, COLOR_OBSTACLE,
                             (screen_x, screen_y), radius_pixels)
            pygame.draw.circle(self.screen, (0, 0, 0),
                             (screen_x, screen_y), radius_pixels, 2)

        elif isinstance(obstacle, RectangleObstacle):
            screen_x, screen_y = world_to_screen(obstacle.x, obstacle.y)
            width_pixels = int(obstacle.width * PIXELS_PER_METER)
            height_pixels = int(obstacle.height * PIXELS_PER_METER)

            # Rectangle is centered
            rect = pygame.Rect(screen_x - width_pixels//2,
                             screen_y - height_pixels//2,
                             width_pixels, height_pixels)
            pygame.draw.rect(self.screen, COLOR_OBSTACLE, rect)
            pygame.draw.rect(self.screen, (0, 0, 0), rect, 2)

    def draw_text(self, text, x, y, color=COLOR_TEXT):
        """Draw text at screen position."""
        surface = self.font.render(text, True, color)
        self.screen.blit(surface, (x, y))

    def draw_sensors(self, x, y, phi, sensor_array):
        """
        Draw range sensor rays.

        Args:
            x, y: robot position (meters)
            phi: robot heading (radians)
            sensor_array: RangeSensorArray object
        """
        if sensor_array is None:
            return

        screen_x, screen_y = world_to_screen(x, y)

        for sensor in sensor_array.sensors:
            # Sensor angle in world frame
            sensor_angle = phi + sensor.angle_offset

            # End point of sensor ray
            if sensor.last_hit_point is not None:
                # Hit an obstacle
                hit_x, hit_y = sensor.last_hit_point
                end_screen_x, end_screen_y = world_to_screen(hit_x, hit_y)
                color = (255, 100, 100)  # Red for hits

                # Draw hit point
                pygame.draw.circle(self.screen, color, (end_screen_x, end_screen_y), 4)
            else:
                # No hit, draw to max range
                end_x = x + sensor.max_range * np.cos(sensor_angle)
                end_y = y + sensor.max_range * np.sin(sensor_angle)
                end_screen_x, end_screen_y = world_to_screen(end_x, end_y)
                color = (255, 200, 100, 100)  # Yellow/transparent for no hit

            # Draw ray
            pygame.draw.line(self.screen, color, (screen_x, screen_y),
                           (end_screen_x, end_screen_y), 1)

    def draw_ui(self, robot_state, odom_state, controller, fps):
        """
        Draw UI overlay with robot state info.

        Args:
            robot_state: [x, y, phi]
            odom_state: [x_odom, y_odom, phi_odom]
            controller: controller object
            fps: frames per second
        """
        x, y, phi = robot_state
        x_odom, y_odom, phi_odom = odom_state

        # Background panel
        panel = pygame.Surface((300, 200))
        panel.set_alpha(200)
        panel.fill((240, 240, 240))
        self.screen.blit(panel, (10, 10))

        # Display info
        info_y = 20
        line_height = 25

        self.draw_text(f"FPS: {fps:.0f}", 20, info_y)
        info_y += line_height

        self.draw_text(f"True Pos: ({x:.2f}, {y:.2f}) m", 20, info_y)
        info_y += line_height

        self.draw_text(f"Heading: {np.degrees(phi):.1f}°", 20, info_y)
        info_y += line_height

        # Odometry error
        odom_error = np.linalg.norm([x - x_odom, y - y_odom])
        self.draw_text(f"Odom Error: {odom_error:.3f} m", 20, info_y)
        info_y += line_height

        # Goal status
        if controller.goal is not None:
            dist_to_goal = np.linalg.norm(controller.goal - np.array([x, y]))
            self.draw_text(f"Goal Dist: {dist_to_goal:.2f} m", 20, info_y)
            info_y += line_height

            if controller.is_at_goal():
                self.draw_text("STATUS: At Goal!", 20, info_y, (0, 200, 0))
            else:
                self.draw_text("STATUS: Moving", 20, info_y, (200, 100, 0))
        else:
            self.draw_text("Click to set goal", 20, info_y, (150, 150, 150))

        # Instructions at bottom
        inst_y = WINDOW_HEIGHT - 80
        self.draw_text("Controls:", 20, inst_y, (100, 100, 100))
        inst_y += 20
        self.draw_text("Left Click: Set Goal", 20, inst_y, (80, 80, 80))
        inst_y += 20
        self.draw_text("R: Reset  |  C: Clear  |  ESC: Quit", 20, inst_y, (80, 80, 80))
