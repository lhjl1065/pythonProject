"""Character configuration management."""

from dataclasses import dataclass
from typing import List, Optional
from pathlib import Path
import json


@dataclass
class Character:
    """Represents a game character with their attributes."""

    name: str
    profession: str
    move_speed: float
    action_points: int = 1
    position_x: int = 1080
    position_y: int = 1138

    def get_keyboard_events_file(self, room_number: int, config_dir: str = "conf") -> Path:
        """Get the keyboard events file path for a specific room.

        Args:
            room_number: Room number (1-6)
            config_dir: Configuration directory path

        Returns:
            Path to the keyboard events JSON file
        """
        filename = f"keyboard_events_{self.name}_{self.profession}_{room_number}.json"
        return Path(config_dir) / filename

    def calculate_move_duration(self, distance: float) -> float:
        """Calculate how long to hold movement key for given distance.

        Args:
            distance: Distance to move (positive or negative)

        Returns:
            Duration in seconds
        """
        return abs(distance) / (self.move_speed * 2.011)


class CharacterConfig:
    """Manages character configurations."""

    def __init__(self, config_file: str = "conf/characters.json"):
        """Initialize character configuration.

        Args:
            config_file: Path to the character configuration file
        """
        self.config_file = Path(config_file)
        self.characters: List[Character] = []
        self._load_characters()

    def _load_characters(self):
        """Load characters from configuration file."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.characters = [
                        Character(**char_data) for char_data in data.get('characters', [])
                    ]
            except Exception as e:
                print(f"Error loading characters: {e}")
                self._load_default_characters()
        else:
            self._load_default_characters()

    def _load_default_characters(self):
        """Load default character list."""
        self.characters = [
            Character('qiangpao', 'qiangpao', 166),
            Character('qigong', 'qigong', 177),
            Character('jianhun', 'jianhun', 206),
            Character('manyou', 'manyou', 261),
            Character('hongyan', 'hongyan', 286),
            Character('siling', 'siling', 165.5),
            Character('zhaohuan2', 'zhaohuan2', 146),
            Character('naima', 'naima', 166),
        ]

    def save(self):
        """Save characters to configuration file."""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        data = {
            'characters': [
                {
                    'name': char.name,
                    'profession': char.profession,
                    'move_speed': char.move_speed,
                    'action_points': char.action_points,
                    'position_x': char.position_x,
                    'position_y': char.position_y
                }
                for char in self.characters
            ]
        }
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def get_character(self, name: str) -> Optional[Character]:
        """Get a character by name.

        Args:
            name: Character name

        Returns:
            Character object or None if not found
        """
        for char in self.characters:
            if char.name == name:
                return char
        return None

    def add_character(self, character: Character):
        """Add a new character.

        Args:
            character: Character to add
        """
        self.characters.append(character)

    def remove_character(self, name: str) -> bool:
        """Remove a character by name.

        Args:
            name: Character name

        Returns:
            True if removed, False if not found
        """
        for i, char in enumerate(self.characters):
            if char.name == name:
                self.characters.pop(i)
                return True
        return False
