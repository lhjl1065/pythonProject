"""DNF Automation - Main entry point for dungeon farming.

This script automates dungeon runs for multiple characters in DNF.
"""

import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config.settings import Settings
from src.config.character_config import CharacterConfig
from src.automation.keyboard_controller import KeyboardController
from src.automation.mouse_controller import MouseController
from src.automation.image_detector import ImageDetector
from src.dungeon.dungeon_runner import DungeonRunner
from src.utils.logger import setup_logger


def main():
    """Main entry point for dungeon farming automation."""
    parser = argparse.ArgumentParser(
        description='DNF自动化搬砖脚本 - 科涅恩山副本',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        '--config',
        default='conf/settings.json',
        help='配置文件路径 (默认: conf/settings.json)'
    )
    parser.add_argument(
        '--characters',
        default='conf/characters.json',
        help='角色配置文件路径 (默认: conf/characters.json)'
    )
    parser.add_argument(
        '--start-from',
        type=int,
        default=0,
        help='从第N个角色开始 (默认: 0)'
    )
    parser.add_argument(
        '--single-character',
        type=str,
        help='只运行指定角色'
    )
    parser.add_argument(
        '--delay',
        type=int,
        default=0,
        help='延迟启动时间(秒) (默认: 0)'
    )

    args = parser.parse_args()

    # Setup logger
    logger = setup_logger()
    logger.info("="*60)
    logger.info("DNF自动化搬砖脚本启动")
    logger.info("="*60)

    # Load settings
    settings = Settings(args.config)
    char_config = CharacterConfig(args.characters)

    # Initialize controllers
    keyboard = KeyboardController()
    mouse = MouseController(
        move_duration=settings.get('automation.mouse_move_duration', 1.0),
        move_steps=settings.get('automation.mouse_move_steps', 100)
    )
    detector = ImageDetector(
        threshold=settings.get('image_recognition.threshold', 0.9)
    )

    # Initialize dungeon runner
    runner = DungeonRunner(
        keyboard=keyboard,
        mouse=mouse,
        detector=detector,
        config_dir=settings.get('paths.keyboard_events_dir', 'conf')
    )

    # Get dungeon configuration
    room_adjustments = settings.get('dungeon.room_adjustments', [0, -77, 69, 23, 95, -180])
    zero_pl_image = settings.get('image_recognition.zero_pl_image_path', 'images/ZEROPL.png')
    check_position = (
        settings.get('image_recognition.check_position.x', 1768),
        settings.get('image_recognition.check_position.y', 1290)
    )

    # Delay if specified
    if args.delay > 0:
        import time
        logger.info(f"延迟 {args.delay} 秒后开始...")
        time.sleep(args.delay)

    # Get characters to run
    if args.single_character:
        character = char_config.get_character(args.single_character)
        if not character:
            logger.error(f"未找到角色: {args.single_character}")
            return 1
        characters = [character]
    else:
        characters = char_config.characters[args.start_from:]

    if not characters:
        logger.error("没有可用的角色")
        return 1

    logger.info(f"将运行 {len(characters)} 个角色")

    # Run dungeon for each character
    try:
        for i, character in enumerate(characters):
            logger.info(f"\n{'='*60}")
            logger.info(f"开始角色 {i+1}/{len(characters)}: {character.name}")
            logger.info(f"{'='*60}")

            # Farm until action points depleted
            runner.farm_until_depleted(
                character=character,
                room_adjustments=room_adjustments,
                zero_pl_image=zero_pl_image,
                check_position=check_position
            )

            # Switch to next character if not last
            if i < len(characters) - 1:
                runner.switch_character(character.position_x, character.position_y)

        logger.info("\n" + "="*60)
        logger.info("所有角色搬砖完成！")
        logger.info("="*60)
        return 0
    except KeyboardInterrupt:
        logger.info("\n用户中断，程序退出")
        return 130
    except Exception as e:
        logger.error(f"发生错误: {e}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
