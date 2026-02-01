"""Image detection and recognition module."""

import time
import cv2
import numpy as np
import pyautogui
from pathlib import Path
from typing import Tuple, Optional


class ImageNotFoundException(Exception):
    """Exception raised when target image is not found."""
    pass


class ImageDetector:
    """Handles image detection and recognition on screen."""

    def __init__(self, threshold: float = 0.9):
        """Initialize image detector.

        Args:
            threshold: Matching threshold (0.0 to 1.0)
        """
        self.threshold = threshold

    def capture_screenshot(self) -> np.ndarray:
        """Capture current screen.

        Returns:
            Screenshot as numpy array in BGR format
        """
        screen = pyautogui.screenshot()
        screen = cv2.cvtColor(np.array(screen), cv2.COLOR_RGB2BGR)
        return screen

    def find_image(self, screenshot: np.ndarray, target_image_path: str,
                   threshold: float = None) -> bool:
        """Check if target image exists in screenshot.

        Args:
            screenshot: Screenshot to search in
            target_image_path: Path to target image
            threshold: Matching threshold (uses default if None)

        Returns:
            True if image found, False otherwise
        """
        if threshold is None:
            threshold = self.threshold

        target_path = Path(target_image_path)
        if not target_path.exists():
            raise FileNotFoundError(f"Target image not found: {target_image_path}")

        target_image = cv2.imread(str(target_path))
        if target_image is None:
            raise ValueError(f"Failed to load image: {target_image_path}")

        gray_screenshot = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
        gray_target_image = cv2.cvtColor(target_image, cv2.COLOR_BGR2GRAY)

        result = cv2.matchTemplate(gray_screenshot, gray_target_image, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        return max_val > threshold

    def find_image_location(self, screenshot: np.ndarray, target_image_path: str,
                           threshold: float = None) -> Optional[Tuple[int, int, int, int]]:
        """Find location of target image in screenshot.

        Args:
            screenshot: Screenshot to search in
            target_image_path: Path to target image
            threshold: Matching threshold (uses default if None)

        Returns:
            Tuple of (x, y, width, height) if found, None otherwise
        """
        if threshold is None:
            threshold = self.threshold

        target_path = Path(target_image_path)
        if not target_path.exists():
            raise FileNotFoundError(f"Target image not found: {target_image_path}")

        target_image = cv2.imread(str(target_path))
        if target_image is None:
            raise ValueError(f"Failed to load image: {target_image_path}")

        gray_screenshot = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
        gray_target_image = cv2.cvtColor(target_image, cv2.COLOR_BGR2GRAY)

        result = cv2.matchTemplate(gray_screenshot, gray_target_image, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val > threshold:
            h, w = gray_target_image.shape
            return (max_loc[0], max_loc[1], w, h)
        return None

    def wait_for_image(self, target_image_path: str, timeout: float = 30.0,
                      check_interval: float = 1.0, threshold: float = None) -> bool:
        """Wait for target image to appear on screen.

        Args:
            target_image_path: Path to target image
            timeout: Maximum wait time in seconds
            check_interval: Time between checks in seconds
            threshold: Matching threshold (uses default if None)

        Returns:
            True if image found within timeout, False otherwise
        """
        start_time = time.time()
        while time.time() - start_time < timeout:
            screenshot = self.capture_screenshot()
            if self.find_image(screenshot, target_image_path, threshold):
                return True
            time.sleep(check_interval)
        return False

    def check_zero_action_points(self, image_path: str, delay: float = 3.0) -> bool:
        """Check if action points are zero by detecting specific image.

        Args:
            image_path: Path to the zero action points indicator image
            delay: Delay before checking

        Returns:
            True if action points are zero, False otherwise
        """
        if delay > 0:
            time.sleep(delay)

        screenshot = self.capture_screenshot()
        result = self.find_image(screenshot, image_path)
        print(f"检测疲劳值: {'已耗尽' if result else '仍有剩余'}")
        return result
