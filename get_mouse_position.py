"""Mouse position utility - Get current mouse coordinates.

This utility helps you find mouse coordinates for configuration.
"""

import pyautogui
import time
import sys


def main():
    """Display current mouse position continuously."""
    print("="*60)
    print("鼠标坐标获取工具")
    print("="*60)
    print("\n将鼠标移动到目标位置，程序会显示当前坐标")
    print("按 Ctrl+C 退出\n")
    print("-"*60)

    try:
        while True:
            x, y = pyautogui.position()
            position_str = f"X: {x:4d}  Y: {y:4d}"
            print(f"\r{position_str}", end='', flush=True)
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\n\n程序已退出")
        return 0


if __name__ == '__main__':
    sys.exit(main())
