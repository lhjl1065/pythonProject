"""Dungeon runner for automating dungeon completion."""

import time
import pyautogui
from typing import List
from pathlib import Path

from ..config.character_config import Character
from ..automation.keyboard_controller import KeyboardController
from ..automation.mouse_controller import MouseController
from ..automation.image_detector import ImageDetector


class DungeonRunner:
    """Handles dungeon automation for characters."""

    def __init__(self, keyboard: KeyboardController, mouse: MouseController,
                 detector: ImageDetector, config_dir: str = "conf"):
        """Initialize dungeon runner.

        Args:
            keyboard: Keyboard controller instance
            mouse: Mouse controller instance
            detector: Image detector instance
            config_dir: Configuration directory path
        """
        self.keyboard = keyboard
        self.mouse = mouse
        self.detector = detector
        self.config_dir = config_dir

    def navigate_to_nospis(self):
        """Navigate character to Nospis (诺斯匹斯) dungeon entrance."""
        print("传送到诺斯匹斯...")
        time.sleep(1)

        # Click teleport button
        self.mouse.move_and_click(745, 1270, delay_before=0, delay_after=1)

        # Open map
        self.mouse.move_and_click(1058, 766, delay_before=0, delay_after=1)

        # Select map
        self.mouse.move_and_click(810, 197, delay_before=0, delay_after=1)

        # Select Heaven area (天界)
        self.mouse.move_and_click(743, 270, delay_before=0, delay_after=1)

        # Select Nospis
        self.mouse.move_and_click(1037, 323, delay_before=0, delay_after=1)

        # Click dungeon entrance
        self.mouse.move_and_click(869, 799, delay_before=0, delay_after=1)

        # Confirm teleport
        self.mouse.move_and_click(1037, 770, delay_before=0, delay_after=1)

        print("已到达诺斯匹斯")

    def enter_konyan_mountain(self):
        """Enter Konyan Mountain dungeon (恩山英噩级)."""
        print("进入科涅恩山英噩级...")
        events_file = Path(self.config_dir) / "keyboard_events_moveto_en_san.json"
        if events_file.exists():
            self.keyboard.replay(str(events_file), delay=1.0)
        else:
            print(f"警告: 未找到进入副本的配置文件 {events_file}")

    def adjust_position(self, character: Character, distance: float):
        """Adjust character position in room.

        Args:
            character: Character to adjust
            distance: Distance to move (positive=up, negative=down)
        """
        if distance == 0:
            return

        hold_duration = character.calculate_move_duration(distance)

        if distance > 0:
            self.keyboard.hold_key('clear', hold_duration)
        else:
            self.keyboard.hold_key('down', hold_duration)

        time.sleep(0.1)

    def execute_room_skills(self, character: Character, room_number: int):
        """Execute character skills for a specific room.

        Args:
            character: Character performing skills
            room_number: Room number (1-6)
        """
        events_file = character.get_keyboard_events_file(room_number, self.config_dir)

        if not events_file.exists():
            print(f"警告: 未找到房间 {room_number} 的技能配置文件 {events_file}")
            return

        print(f"{character.name} 在房间 {room_number} 开始输出...")
        events = self.keyboard.load_events(str(events_file))
        self.keyboard.replay_events(events)

    def complete_room(self, character: Character, room_number: int, position_adjustment: float):
        """Complete a single dungeon room.

        Args:
            character: Character to use
            room_number: Room number (1-6)
            position_adjustment: Position adjustment for this room
        """
        print(f"\n=== 房间 {room_number} ===")

        # Adjust position
        if position_adjustment != 0:
            print(f"{character.name} 调整位置 (距离: {position_adjustment})...")
            self.adjust_position(character, position_adjustment)

        # Execute skills
        self.execute_room_skills(character, room_number)

        time.sleep(1)

    def run_dungeon(self, character: Character, room_adjustments: List[float],
                   zero_pl_image: str, check_position: tuple = (1768, 1290)) -> bool:
        """Run complete dungeon with character.

        Args:
            character: Character to use
            room_adjustments: List of position adjustments for each room
            zero_pl_image: Path to zero action points indicator image
            check_position: Position to move mouse for PL check

        Returns:
            True if action points depleted, False otherwise
        """
        print(f"\n{'='*50}")
        print(f"角色: {character.name} | 职业: {character.profession} | 移速: {character.move_speed}")
        print(f"{'='*50}")

        # Complete all rooms
        for room_num, adjustment in enumerate(room_adjustments, start=1):
            self.complete_room(character, room_num, adjustment)

        # Check if action points are depleted
        pyautogui.moveTo(*check_position)
        time.sleep(1)
        is_zero_pl = self.detector.check_zero_action_points(zero_pl_image)

        return is_zero_pl

    def farm_until_depleted(self, character: Character, room_adjustments: List[float],
                           zero_pl_image: str, check_position: tuple = (1768, 1290)):
        """Farm dungeon repeatedly until action points are depleted.

        Args:
            character: Character to use
            room_adjustments: List of position adjustments for each room
            zero_pl_image: Path to zero action points indicator image
            check_position: Position to move mouse for PL check
        """
        run_count = 0
        while True:
            run_count += 1
            print(f"\n{'#'*50}")
            print(f"第 {run_count} 次刷图")
            print(f"{'#'*50}")

            is_depleted = self.run_dungeon(character, room_adjustments, zero_pl_image, check_position)

            if is_depleted:
                print(f"\n{character.name} 疲劳值已耗尽，完成 {run_count} 次刷图")
                break

            time.sleep(5)  # Wait before next run

    def switch_character(self, position_x: int = 1080, position_y: int = 1138):
        """Switch to next character.

        Args:
            position_x: X coordinate of character selection
            position_y: Y coordinate of character selection
        """
        print("\n切换角色...")

        # Press F12 to open character selection
        time.sleep(10)
        self.keyboard.press_key('f12', 0.1)
        time.sleep(10)

        # Press ESC
        self.keyboard.press_key('esc', 0.1)
        time.sleep(1)

        # Click character
        self.mouse.move_and_click(position_x, position_y, delay_before=0, delay_after=3)

        # Press Page Down
        self.keyboard.press_key('page down', 0.1)
        time.sleep(2)

        # Press Space to confirm
        self.keyboard.press_key('space', 0.1)
        time.sleep(2)

        # Navigate to dungeon
        self.navigate_to_nospis()
        self.enter_konyan_mountain()

        print("角色切换完成")
