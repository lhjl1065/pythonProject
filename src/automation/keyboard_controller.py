"""Keyboard input recording and replay controller."""

import json
import time
import keyboard
from pathlib import Path
from typing import List, Dict, Any, Optional


class KeyboardController:
    """Handles keyboard input recording and replay."""

    def __init__(self):
        """Initialize keyboard controller."""
        self.is_recording = False
        self.keyboard_events: List[Dict[str, Any]] = []
        self.key_states: Dict[str, bool] = {}

    def record(self, duration: float, output_file: str):
        """Record keyboard input for a specified duration.

        Args:
            duration: Recording duration in seconds
            output_file: Path to save the recorded events
        """
        self.keyboard_events = []
        self.key_states = {}
        self.is_recording = True

        def on_key_event(event):
            if not self.is_recording:
                return

            key_state = keyboard.is_pressed(event.name)
            if self.key_states.get(event.name) != key_state:
                self.key_states[event.name] = key_state
                event_dict = {
                    'event_type': event.event_type,
                    'name': event.name,
                    'time': event.time
                }
                self.keyboard_events.append(event_dict)

        keyboard.hook(on_key_event)

        print(f"开始记录键盘输入，请在 {duration} 秒内操作...")
        time.sleep(duration)

        self.is_recording = False
        keyboard.unhook_all()

        self.save_events(output_file)
        print(f"记录完毕，已保存到 {output_file}")

    def save_events(self, output_file: str):
        """Save recorded events to a JSON file.

        Args:
            output_file: Path to save the events
        """
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.keyboard_events, f, indent=2, ensure_ascii=False)

    def load_events(self, input_file: str) -> List[Dict[str, Any]]:
        """Load keyboard events from a JSON file.

        Args:
            input_file: Path to the events file

        Returns:
            List of keyboard events
        """
        with open(input_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def replay(self, input_file: str, delay: float = 1.0):
        """Replay keyboard input from a file.

        Args:
            input_file: Path to the events file
            delay: Delay before starting replay
        """
        print(f"{delay}秒后开始复现键盘输入...")
        time.sleep(delay)

        events = self.load_events(input_file)
        self._execute_events(events)

        print("键盘输入复现完成！")

    def replay_events(self, events: List[Dict[str, Any]], delay: float = 0):
        """Replay keyboard events from a list.

        Args:
            events: List of keyboard events
            delay: Delay before starting replay
        """
        if delay > 0:
            time.sleep(delay)

        self._execute_events(events)

    def _execute_events(self, events: List[Dict[str, Any]]):
        """Execute a list of keyboard events.

        Args:
            events: List of keyboard events to execute
        """
        prev_time = 0
        for event in events:
            if prev_time != 0:
                sleep_time = event['time'] - prev_time
                if sleep_time > 0:
                    time.sleep(sleep_time)

            if event['event_type'] == keyboard.KEY_DOWN:
                keyboard.press(event['name'])
            elif event['event_type'] == keyboard.KEY_UP:
                keyboard.release(event['name'])

            prev_time = event['time']

    def press_key(self, key: str, duration: float = 0.1):
        """Press and release a key.

        Args:
            key: Key name to press
            duration: Duration to hold the key
        """
        keyboard.press(key)
        time.sleep(duration)
        keyboard.release(key)

    def hold_key(self, key: str, duration: float):
        """Hold a key for a specified duration.

        Args:
            key: Key name to hold
            duration: Duration to hold the key
        """
        keyboard.press(key)
        time.sleep(duration)
        keyboard.release(key)
