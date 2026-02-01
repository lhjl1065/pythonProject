"""DNF Automation - Keyboard input recorder.

This script records keyboard inputs for character skill rotations.
"""

import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.automation.keyboard_controller import KeyboardController


def generate_file_name(character_name: str, room_number: int, config_dir: str = "conf") -> str:
    """Generate keyboard events file name.

    Args:
        character_name: Character name
        room_number: Room number
        config_dir: Configuration directory

    Returns:
        Full file path
    """
    filename = f"keyboard_events_{character_name}_{character_name}_{room_number}.json"
    return str(Path(config_dir) / filename)


def record_mode(character_name: str, room_number: int, duration: int, config_dir: str):
    """Record keyboard input.

    Args:
        character_name: Character name
        room_number: Room number
        duration: Recording duration in seconds
        config_dir: Configuration directory
    """
    file_name = generate_file_name(character_name, room_number, config_dir)
    print(f"\n开始记录键盘输入 {duration} 秒到文件 {file_name}")
    print("请准备好，记录即将开始...\n")

    keyboard = KeyboardController()
    keyboard.record(duration, file_name)

    print(f"\n记录完成！文件已保存到: {file_name}")


def replay_mode(character_name: str, room_number: int, config_dir: str):
    """Replay keyboard input.

    Args:
        character_name: Character name
        room_number: Room number
        config_dir: Configuration directory
    """
    file_name = generate_file_name(character_name, room_number, config_dir)

    if not Path(file_name).exists():
        print(f"错误: 文件不存在 {file_name}")
        return

    print(f"\n开始复现键盘输入: {file_name}")
    print("请准备好，复现即将开始...\n")

    keyboard = KeyboardController()
    keyboard.replay(file_name, delay=2.0)

    print("\n复现完成！")


def interactive_mode():
    """Interactive mode for recording/replaying."""
    print("\n" + "="*60)
    print("DNF自动化 - 键盘输入记录工具")
    print("="*60)

    # Get mode
    mode = input("\n请选择模式 (record/replay): ").strip().lower()

    if mode not in ['record', 'replay', 'r', 'p']:
        print("无效的模式，请输入 'record' 或 'replay'")
        return

    is_record = mode in ['record', 'r']

    # Get character name
    character_name = input("请输入角色名: ").strip()
    if not character_name:
        print("角色名不能为空")
        return

    # Get room number
    try:
        room_number = int(input("请输入房间号 (1-6): ").strip())
        if room_number < 1 or room_number > 6:
            print("房间号必须在 1-6 之间")
            return
    except ValueError:
        print("无效的房间号")
        return

    # Get config directory
    config_dir = input("配置目录 (默认: conf): ").strip() or "conf"

    if is_record:
        try:
            duration = int(input("请输入记录时长(秒): ").strip())
            if duration <= 0:
                print("时长必须大于0")
                return
        except ValueError:
            print("无效的时长")
            return

        record_mode(character_name, room_number, duration, config_dir)
    else:
        replay_mode(character_name, room_number, config_dir)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='DNF键盘输入记录/复现工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 交互模式
  python record_keyboard.py

  # 记录模式
  python record_keyboard.py --mode record --character qiangpao --room 1 --duration 60

  # 复现模式
  python record_keyboard.py --mode replay --character qiangpao --room 1
        """
    )

    parser.add_argument(
        '--mode',
        choices=['record', 'replay'],
        help='运行模式: record(记录) 或 replay(复现)'
    )
    parser.add_argument(
        '--character',
        help='角色名'
    )
    parser.add_argument(
        '--room',
        type=int,
        choices=range(1, 7),
        help='房间号 (1-6)'
    )
    parser.add_argument(
        '--duration',
        type=int,
        help='记录时长(秒) - 仅在record模式下需要'
    )
    parser.add_argument(
        '--config-dir',
        default='conf',
        help='配置目录 (默认: conf)'
    )

    args = parser.parse_args()

    # If no arguments provided, run interactive mode
    if not args.mode:
        interactive_mode()
        return 0

    # Validate arguments
    if not args.character or args.room is None:
        parser.error("--character 和 --room 是必需的参数")

    if args.mode == 'record':
        if not args.duration:
            parser.error("record模式需要 --duration 参数")
        record_mode(args.character, args.room, args.duration, args.config_dir)
    else:
        replay_mode(args.character, args.room, args.config_dir)

    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n用户中断，程序退出")
        sys.exit(130)
