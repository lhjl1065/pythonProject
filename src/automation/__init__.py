"""Automation module for keyboard, mouse, and image recognition."""

from .keyboard_controller import KeyboardController
from .mouse_controller import MouseController
from .image_detector import ImageDetector

__all__ = ['KeyboardController', 'MouseController', 'ImageDetector']
