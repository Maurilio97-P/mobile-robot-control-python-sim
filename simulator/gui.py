"""
Interactive GUI widgets for the simulator.
"""

import pygame
import numpy as np


class Slider:
    """Interactive slider widget."""

    def __init__(self, x, y, width, height, min_val, max_val, initial_val, label=""):
        self.rect = pygame.Rect(x, y, width, height)
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial_val
        self.label = label
        self.dragging = False
        self.enabled = True  # Can be disabled

        # Colors
        self.color_bg = (200, 200, 200)
        self.color_fill = (100, 150, 255)
        self.color_handle = (50, 100, 200)
        self.color_text = (30, 30, 30)

        # Disabled colors
        self.color_bg_disabled = (230, 230, 230)
        self.color_fill_disabled = (180, 180, 180)
        self.color_handle_disabled = (150, 150, 150)
        self.color_text_disabled = (120, 120, 120)

    def handle_event(self, event):
        """Handle mouse events."""
        # Ignore events if disabled
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.dragging = True
                self._update_value(event.pos[0])

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self._update_value(event.pos[0])

    def _update_value(self, mouse_x):
        """Update value based on mouse position."""
        # Clamp to slider bounds
        x = max(self.rect.x, min(mouse_x, self.rect.x + self.rect.width))

        # Convert to value
        ratio = (x - self.rect.x) / self.rect.width
        self.value = self.min_val + ratio * (self.max_val - self.min_val)

    def draw(self, screen, font):
        """Draw the slider."""
        # Choose colors based on enabled state
        if self.enabled:
            bg_color = self.color_bg
            fill_color = self.color_fill
            handle_color = self.color_handle
            text_color = self.color_text
            border_color = (100, 100, 100)
        else:
            bg_color = self.color_bg_disabled
            fill_color = self.color_fill_disabled
            handle_color = self.color_handle_disabled
            text_color = self.color_text_disabled
            border_color = (180, 180, 180)

        # Background
        pygame.draw.rect(screen, bg_color, self.rect, border_radius=5)

        # Filled portion
        fill_width = ((self.value - self.min_val) / (self.max_val - self.min_val)) * self.rect.width
        fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
        pygame.draw.rect(screen, fill_color, fill_rect, border_radius=5)

        # Border
        pygame.draw.rect(screen, border_color, self.rect, 2, border_radius=5)

        # Handle (draggable circle)
        handle_x = self.rect.x + fill_width
        handle_y = self.rect.y + self.rect.height // 2
        pygame.draw.circle(screen, handle_color, (int(handle_x), handle_y), 8)
        pygame.draw.circle(screen, border_color, (int(handle_x), handle_y), 8, 2)

        # Label and value (add "DISABLED" suffix if disabled)
        label_text = f"{self.label}: {self.value:.2f}"
        if not self.enabled:
            label_text += " (disabled)"
        text_surface = font.render(label_text, True, text_color)
        screen.blit(text_surface, (self.rect.x, self.rect.y - 20))


class Button:
    """Interactive button widget."""

    def __init__(self, x, y, width, height, text, color=(150, 150, 150)):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.color_hover = tuple(min(c + 30, 255) for c in color)
        self.color_active = (100, 200, 100)
        self.active = False
        self.hovered = False

    def handle_event(self, event):
        """Handle mouse events. Returns True if clicked."""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                return True

        return False

    def draw(self, screen, font):
        """Draw the button."""
        # Choose color
        if self.active:
            color = self.color_active
        elif self.hovered:
            color = self.color_hover
        else:
            color = self.color

        # Draw button
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2, border_radius=8)

        # Draw text
        text_surface = font.render(self.text, True, (255, 255, 255) if self.active else (30, 30, 30))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)


class ControlPanel:
    """Main control panel with all UI elements."""

    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.Font(None, 20)
        self.title_font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)

        # Widgets
        self.sliders = {}
        self.buttons = {}
        self.labels = []

        # Scrolling
        self.scroll_offset = 0
        self.content_height = 0
        self.max_scroll = 0
        self.scrollbar_dragging = False
        self.scrollbar_width = 12
        self.scroll_deadzone = 20  # Right margin deadzone for scrolling

        self._build_panel()

    def _build_panel(self):
        """Build all UI elements."""
        panel_x = self.rect.x + 20
        current_y = self.rect.y + 20
        # Leave space for scrollbar on the right
        slider_width = self.rect.width - 40 - self.scroll_deadzone

        # Title
        self.labels.append(("CONTROL PANEL", panel_x, current_y, self.title_font, True))
        current_y += 35

        # === BEHAVIOR MODES ===
        self.labels.append(("Behavior Modes:", panel_x, current_y, self.font, True))
        current_y += 28

        button_width = slider_width
        button_height = 32  # Slightly smaller

        modes = [
            ("Go-to-Goal", (100, 150, 255)),
            ("Avoid Obstacles", (255, 150, 100)),
            ("Wall Follow", (150, 255, 150)),
            ("Manual", (200, 200, 100)),
            ("Hybrid (Auto)", (200, 100, 255))
        ]

        for mode_name, color in modes:
            self.buttons[mode_name] = Button(panel_x, current_y, button_width, button_height, mode_name, color)
            current_y += button_height + 5  # Reduced gap

        current_y += 10  # Reduced spacing

        # === DISTANCE CONTROLLER ===
        self.labels.append(("Distance Controller:", panel_x, current_y, self.font, True))
        current_y += 35

        # Distance controller mode toggle
        self.distance_mode_button = Button(panel_x, current_y, slider_width, 28, "Constant Velocity Mode: ON", (180, 120, 180))
        self.distance_mode_button.active = False  # Default: constant velocity (False)
        current_y += 33

        # Goal threshold toggle (distance-based stopping)
        self.threshold_button = Button(panel_x, current_y, slider_width, 28, "Goal Threshold: ON", (100, 200, 100))
        self.threshold_button.active = True  # Default: enabled (ON)
        current_y += 50

        self.sliders["Kp_dist"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 2.0, 0.5, "Kp_distance")
        self.sliders["Kp_dist"].enabled = False  # Disabled by default (constant velocity mode)
        current_y += 50

        self.sliders["Kd_dist"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 2.0, 0.0, "Kd_distance")
        self.sliders["Kd_dist"].enabled = False  # Disabled by default (constant velocity mode)
        current_y += 60


        # === HEADING CONTROLLER (PID) ===
        self.labels.append(("Heading Controller (PID):", panel_x, current_y, self.font, True))
        current_y += 40

        self.sliders["Kp"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 5.0, 2.0, "Kp_heading")
        current_y += 50

        self.sliders["Ki"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 2.0, 0.0, "Ki_heading")
        current_y += 50

        self.sliders["Kd"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 3.0, 0.5, "Kd_heading")
        current_y += 60

        # === ODOMETRY ===
        self.labels.append(("Odometry:", panel_x, current_y, self.font, True))
        current_y += 35

        self.sliders["Noise"] = Slider(panel_x, current_y, slider_width, 15, 0.0, 5.0, 1.0, "Encoder Noise")
        current_y += 50

        self.sliders["Resolution"] = Slider(panel_x, current_y, slider_width, 15, 36, 3600, 360, "Ticks/Rev")
        current_y += 60

        # === ROBOT PARAMS ===
        self.labels.append(("Robot Parameters:", panel_x, current_y, self.font, True))
        current_y += 35

        self.sliders["Max Speed"] = Slider(panel_x, current_y, slider_width, 15, 0.1, 4.0, 1.0, "Max Speed (m/s)")
        current_y += 55

        self.sliders["Max Omega"] = Slider(panel_x, current_y, slider_width, 15, 0.5, 8.0, 2.0, "Max ω (rad/s)")
        current_y += 60

        # Calculate content height and max scroll
        self.content_height = current_y - self.rect.y
        self.max_scroll = max(0, self.content_height - self.rect.height + 40)  # +40 for bottom padding

    def handle_event(self, event):
        """Handle events for all widgets."""
        result = {'mode': None, 'threshold': None, 'distance_mode': None}

        mouse_pos = pygame.mouse.get_pos()
        mouse_x, mouse_y = mouse_pos

        # Check if mouse is in scrollbar area (right side deadzone)
        scrollbar_x = self.rect.x + self.rect.width - self.scrollbar_width - 4
        in_scrollbar_zone = (mouse_x >= self.rect.x + self.rect.width - self.scroll_deadzone and
                             mouse_x <= self.rect.x + self.rect.width and
                             mouse_y >= self.rect.y and
                             mouse_y <= self.rect.y + self.rect.height)

        # Handle scrollbar dragging
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if in_scrollbar_zone and self.max_scroll > 0:
                # Start dragging scrollbar
                self.scrollbar_dragging = True
                self._update_scroll_from_mouse(mouse_y)

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.scrollbar_dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if self.scrollbar_dragging:
                self._update_scroll_from_mouse(mouse_y)

        # Handle mouse wheel scrolling (disabled if dragging scrollbar)
        if event.type == pygame.MOUSEWHEEL and not self.scrollbar_dragging:
            if self.rect.collidepoint(mouse_pos):
                # Scroll up (positive) or down (negative)
                scroll_speed = 30
                self.scroll_offset -= event.y * scroll_speed
                # Clamp scroll offset
                self.scroll_offset = max(0, min(self.scroll_offset, self.max_scroll))

        # If mouse is in scrollbar zone, don't handle widget events
        if in_scrollbar_zone:
            return result

        # Offset widgets for event handling (to account for scroll)
        y_offset = -self.scroll_offset
        self._offset_widgets(y_offset)

        # Handle sliders (only if not in scrollbar zone)
        for slider in self.sliders.values():
            slider.handle_event(event)

        # Handle mode buttons
        for mode_name, button in self.buttons.items():
            if button.handle_event(event):
                result['mode'] = mode_name
                # Set all buttons inactive, then activate clicked one
                for b in self.buttons.values():
                    b.active = False
                button.active = True

        # Handle distance mode button
        if self.distance_mode_button.handle_event(event):
            self.distance_mode_button.active = not self.distance_mode_button.active
            result['distance_mode'] = self.distance_mode_button.active
            # Update button text
            if self.distance_mode_button.active:
                self.distance_mode_button.text = "PD Controller Mode: ON"
                self.distance_mode_button.color = (100, 200, 100)
                # Enable PD sliders
                self.sliders["Kp_dist"].enabled = True
                self.sliders["Kd_dist"].enabled = True
            else:
                self.distance_mode_button.text = "Constant Velocity Mode: ON"
                self.distance_mode_button.color = (180, 120, 180)
                # Disable PD sliders
                self.sliders["Kp_dist"].enabled = False
                self.sliders["Kd_dist"].enabled = False

        # Handle threshold button
        if self.threshold_button.handle_event(event):
            self.threshold_button.active = not self.threshold_button.active
            result['threshold'] = self.threshold_button.active
            # Update button text
            if self.threshold_button.active:
                self.threshold_button.text = "Goal Threshold: ON"
                self.threshold_button.color = (100, 200, 100)
            else:
                self.threshold_button.text = "Goal Threshold: OFF"
                self.threshold_button.color = (150, 150, 150)

        # Restore widget positions
        self._offset_widgets(-y_offset)

        return result

    def _update_scroll_from_mouse(self, mouse_y):
        """Update scroll position based on mouse Y position (for scrollbar dragging)."""
        if self.max_scroll <= 0:
            return

        # Calculate scrollbar track area
        scrollbar_track_height = self.rect.height - 8

        # Convert mouse Y to scroll position
        relative_y = mouse_y - self.rect.y - 4
        relative_y = max(0, min(relative_y, scrollbar_track_height))

        scroll_ratio = relative_y / scrollbar_track_height
        self.scroll_offset = int(scroll_ratio * self.max_scroll)
        self.scroll_offset = max(0, min(self.scroll_offset, self.max_scroll))

    def draw(self, screen):
        """Draw the control panel with scrolling support."""
        # Panel background
        pygame.draw.rect(screen, (240, 240, 245), self.rect)
        pygame.draw.rect(screen, (100, 100, 100), self.rect, 2)

        # Set clipping region to panel area (excludes border)
        clip_rect = pygame.Rect(self.rect.x + 2, self.rect.y + 2,
                                self.rect.width - 4, self.rect.height - 4)
        screen.set_clip(clip_rect)

        # Apply scroll offset
        y_offset = -self.scroll_offset

        # Draw labels with offset
        for label_text, x, y, font, bold in self.labels:
            y_scrolled = y + y_offset
            # Only draw if visible
            if y_scrolled + font.get_height() < self.rect.y or y_scrolled > self.rect.y + self.rect.height:
                continue

            if bold:
                # Underline for section headers
                text_surface = font.render(label_text, True, (30, 30, 30))
                screen.blit(text_surface, (x, y_scrolled))
                underline_y = y_scrolled + font.get_height() + 2
                pygame.draw.line(screen, (100, 100, 100),
                               (x, underline_y),
                               (x + text_surface.get_width(), underline_y), 2)
            else:
                text_surface = font.render(label_text, True, (60, 60, 60))
                screen.blit(text_surface, (x, y_scrolled))

        # Temporarily offset widget positions for drawing
        self._offset_widgets(y_offset)

        # Draw mode buttons
        for button in self.buttons.values():
            button.draw(screen, self.font)

        # Draw sliders
        for slider in self.sliders.values():
            slider.draw(screen, self.font)

        # Draw distance mode button
        self.distance_mode_button.draw(screen, self.small_font)

        # Draw threshold button
        self.threshold_button.draw(screen, self.small_font)

        # Restore widget positions
        self._offset_widgets(-y_offset)

        # Remove clipping
        screen.set_clip(None)

        # Draw scrollbar if content is scrollable
        if self.max_scroll > 0:
            self._draw_scrollbar(screen)

    def _offset_widgets(self, y_offset):
        """Temporarily offset all widget positions for scrolling."""
        # Offset sliders
        for slider in self.sliders.values():
            slider.rect.y += y_offset

        # Offset mode buttons
        for button in self.buttons.values():
            button.rect.y += y_offset

        # Offset distance mode button
        self.distance_mode_button.rect.y += y_offset

        # Offset threshold button
        self.threshold_button.rect.y += y_offset

    def _draw_scrollbar(self, screen):
        """Draw interactive scrollbar."""
        # Scrollbar dimensions
        scrollbar_x = self.rect.x + self.rect.width - self.scrollbar_width - 4
        scrollbar_track_height = self.rect.height - 8

        # Calculate scrollbar handle size and position
        visible_ratio = self.rect.height / self.content_height
        handle_height = max(20, int(scrollbar_track_height * visible_ratio))

        scroll_ratio = self.scroll_offset / self.max_scroll if self.max_scroll > 0 else 0
        handle_y = self.rect.y + 4 + int((scrollbar_track_height - handle_height) * scroll_ratio)

        # Check if mouse is hovering over scrollbar
        mouse_x, mouse_y = pygame.mouse.get_pos()
        in_scrollbar_zone = (mouse_x >= self.rect.x + self.rect.width - self.scroll_deadzone and
                             mouse_x <= self.rect.x + self.rect.width and
                             mouse_y >= self.rect.y and
                             mouse_y <= self.rect.y + self.rect.height)

        # Draw scrollbar track (more visible when hovering or dragging)
        track_rect = pygame.Rect(scrollbar_x, self.rect.y + 4,
                                self.scrollbar_width, scrollbar_track_height)
        track_color = (210, 210, 210) if in_scrollbar_zone or self.scrollbar_dragging else (230, 230, 230)
        pygame.draw.rect(screen, track_color, track_rect, border_radius=6)

        # Draw scrollbar handle (darker when hovering or dragging)
        handle_rect = pygame.Rect(scrollbar_x, handle_y, self.scrollbar_width, handle_height)
        if self.scrollbar_dragging:
            handle_color = (80, 120, 200)  # Blue when dragging
        elif in_scrollbar_zone:
            handle_color = (100, 100, 100)  # Dark gray when hovering
        else:
            handle_color = (150, 150, 150)  # Light gray normally
        pygame.draw.rect(screen, handle_color, handle_rect, border_radius=6)

        # Draw subtle border on handle
        pygame.draw.rect(screen, (80, 80, 80), handle_rect, 1, border_radius=6)

    def get_value(self, name):
        """Get current value of a slider."""
        return self.sliders[name].value if name in self.sliders else None

    def set_active_mode(self, mode_name):
        """Set active mode button."""
        for name, button in self.buttons.items():
            button.active = (name == mode_name)


class SimulationControlPanel:
    """Fixed panel for simulation controls (pause, speed) - always visible."""

    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.Font(None, 20)
        self.small_font = pygame.font.Font(None, 18)

        panel_x = self.rect.x + 10
        current_y = self.rect.y + 30  # Leave space for title at top (drawn at y+5)
        panel_width = self.rect.width - 20

        # Pause/Play button
        self.pause_button = Button(panel_x, current_y, panel_width, 32, "|| Pause", (200, 80, 80))
        self.pause_button.active = False
        current_y += 37

        # Speed label and buttons
        label_surface = self.font.render("Speed:", True, (30, 30, 30))
        self.speed_label_pos = (panel_x, current_y)
        current_y += 25

        # Speed buttons (4 buttons in 2 rows)
        button_width = (panel_width - 10) // 2
        self.speed_buttons = {}

        # Row 1: 0.1x, 0.5x
        self.speed_buttons["0.1x"] = Button(panel_x, current_y, button_width, 28, "0.1x", (100, 150, 200))
        self.speed_buttons["0.5x"] = Button(panel_x + button_width + 10, current_y, button_width, 28, "0.5x", (100, 150, 200))
        current_y += 32

        # Row 2: 1.0x, 2.0x
        self.speed_buttons["1.0x"] = Button(panel_x, current_y, button_width, 28, "1.0x", (80, 180, 80))
        self.speed_buttons["1.0x"].active = True  # Default speed
        self.speed_buttons["2.0x"] = Button(panel_x + button_width + 10, current_y, button_width, 28, "2.0x", (100, 150, 200))

    def handle_event(self, event):
        """Handle events for simulation controls."""
        result = {'pause': None, 'speed': None}

        # Handle pause button
        if self.pause_button.handle_event(event):
            self.pause_button.active = not self.pause_button.active
            result['pause'] = self.pause_button.active
            # Update button text
            if self.pause_button.active:
                self.pause_button.text = "> Play"
                self.pause_button.color = (80, 180, 80)
            else:
                self.pause_button.text = "|| Pause"
                self.pause_button.color = (200, 80, 80)

        # Handle speed buttons
        for speed_label, button in self.speed_buttons.items():
            if button.handle_event(event):
                speed_value = float(speed_label.replace('x', ''))
                result['speed'] = speed_value
                # Set all speed buttons inactive, then activate clicked one
                for b in self.speed_buttons.values():
                    b.active = False
                button.active = True

        return result

    def draw(self, screen):
        """Draw the simulation control panel."""
        # Panel background
        pygame.draw.rect(screen, (220, 230, 240), self.rect)
        pygame.draw.rect(screen, (100, 100, 100), self.rect, 2)

        # Title
        title_surface = self.font.render("SIMULATION", True, (0, 100, 200))
        title_x = self.rect.x + (self.rect.width - title_surface.get_width()) // 2
        screen.blit(title_surface, (title_x, self.rect.y + 5))

        # Draw pause button
        self.pause_button.draw(screen, self.font)

        # Draw speed label
        speed_surface = self.font.render("Speed:", True, (30, 30, 30))
        screen.blit(speed_surface, self.speed_label_pos)

        # Draw speed buttons
        for button in self.speed_buttons.values():
            button.draw(screen, self.small_font)

    def set_speed(self, speed_value):
        """Set active speed button based on speed value."""
        speed_str = f"{speed_value}x"
        if speed_str in self.speed_buttons:
            for button in self.speed_buttons.values():
                button.active = False
            self.speed_buttons[speed_str].active = True
