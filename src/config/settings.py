"""Settings management for DNF automation."""

import json
import os
from pathlib import Path
from typing import Dict, Any


class Settings:
    """Manages application settings and configuration."""

    DEFAULT_SETTINGS = {
        "game": {
            "window_title": "地下城与勇士",
            "resolution": {"width": 1920, "height": 1080}
        },
        "automation": {
            "mouse_move_duration": 1.0,
            "mouse_move_steps": 100,
            "click_delay": 3.0,
            "action_delay": 1.0
        },
        "dungeon": {
            "name": "科涅恩山",
            "difficulty": "英噩级",
            "room_count": 6,
            "room_adjustments": [0, -77, 69, 23, 95, -180]
        },
        "image_recognition": {
            "zero_pl_image_path": "images/ZEROPL.png",
            "threshold": 0.9,
            "check_position": {"x": 1768, "y": 1290}
        },
        "paths": {
            "config_dir": "conf",
            "keyboard_events_dir": "conf",
            "images_dir": "images"
        }
    }

    def __init__(self, config_file: str = "conf/settings.json"):
        """Initialize settings.

        Args:
            config_file: Path to the configuration file
        """
        self.config_file = Path(config_file)
        self.settings = self._load_settings()

    def _load_settings(self) -> Dict[str, Any]:
        """Load settings from file or create default."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading settings: {e}, using defaults")
                return self.DEFAULT_SETTINGS.copy()
        else:
            return self.DEFAULT_SETTINGS.copy()

    def save(self):
        """Save current settings to file."""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, indent=2, ensure_ascii=False)

    def get(self, key_path: str, default=None):
        """Get a setting value by dot-separated path.

        Args:
            key_path: Dot-separated path to the setting (e.g., 'game.resolution.width')
            default: Default value if key not found

        Returns:
            The setting value or default
        """
        keys = key_path.split('.')
        value = self.settings
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

    def set(self, key_path: str, value: Any):
        """Set a setting value by dot-separated path.

        Args:
            key_path: Dot-separated path to the setting
            value: Value to set
        """
        keys = key_path.split('.')
        target = self.settings
        for key in keys[:-1]:
            if key not in target:
                target[key] = {}
            target = target[key]
        target[keys[-1]] = value
