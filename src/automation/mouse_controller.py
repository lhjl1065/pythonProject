"""Mouse automation controller."""

import time
import random
import pyautogui
from typing import Tuple


class MouseController:
    """Handles mouse movement and clicking automation."""

    def __init__(self, move_duration: float = 1.0, move_steps: int = 100):
        """Initialize mouse controller.

        Args:
            move_duration: Default duration for mouse movements
            move_steps: Number of steps for smooth movement
        """
        self.move_duration = move_duration
        self.move_steps = move_steps
        pyautogui.FAILSAFE = True  # Move mouse to corner to abort

    @staticmethod
    def bezier_curve(t: float, p0: float, p1: float, p2: float) -> float:
        """Calculate point on a quadratic Bezier curve.

        Args:
            t: Parameter value (0 to 1)
            p0: Start point
            p1: Control point
            p2: End point

        Returns:
            Point on the curve
        """
        return (1 - t) ** 2 * p0 + 2 * t * (1 - t) * p1 + t ** 2 * p2

    def smooth_move_to(self, x: int, y: int, duration: float = None, steps: int = None):
        """Move mouse smoothly to target position using Bezier curve.

        Args:
            x: Target x coordinate
            y: Target y coordinate
            duration: Movement duration (uses default if None)
            steps: Number of steps (uses default if None)
        """
        if duration is None:
            duration = self.move_duration
        if steps is None:
            steps = self.move_steps

        start_x, start_y = pyautogui.position()

        # Random control point for natural movement
        control_x = random.randint(min(start_x, x), max(start_x, x))
        control_y = random.randint(min(start_y, y), max(start_y, y))

        for t in range(steps):
            t_normalized = t / steps
            new_x = self.bezier_curve(t_normalized, start_x, control_x, x)
            new_y = self.bezier_curve(t_normalized, start_y, control_y, y)
            pyautogui.moveTo(new_x, new_y, duration=0)
            time.sleep(duration / steps)

    def click_at(self, x: int, y: int, button: str = 'left', delay_before: float = 0, delay_after: float = 0):
        """Click at specified position.

        Args:
            x: X coordinate
            y: Y coordinate
            button: Mouse button ('left', 'right', 'middle')
            delay_before: Delay before clicking
            delay_after: Delay after clicking
        """
        if delay_before > 0:
            time.sleep(delay_before)

        pyautogui.click(x, y, button=button)

        if delay_after > 0:
            time.sleep(delay_after)

    def move_and_click(self, x: int, y: int, button: str = 'left',
                       move_duration: float = None, delay_before: float = 3.0,
                       delay_after: float = 1.0):
        """Move to position and click.

        Args:
            x: Target x coordinate
            y: Target y coordinate
            button: Mouse button to click
            move_duration: Duration for mouse movement
            delay_before: Delay before moving
            delay_after: Delay after clicking
        """
        if delay_before > 0:
            time.sleep(delay_before)

        self.smooth_move_to(x, y, duration=move_duration)
        time.sleep(0.5)  # Small delay before clicking
        pyautogui.click(x, y, button=button)

        if delay_after > 0:
            time.sleep(delay_after)

    def drag_to(self, x: int, y: int, duration: float = 0.5, button: str = 'left'):
        """Drag mouse to target position.

        Args:
            x: Target x coordinate
            y: Target y coordinate
            duration: Drag duration
            button: Mouse button to use
        """
        pyautogui.dragTo(x, y, duration=duration, button=button)

    def get_position(self) -> Tuple[int, int]:
        """Get current mouse position.

        Returns:
            Tuple of (x, y) coordinates
        """
        return pyautogui.position()
