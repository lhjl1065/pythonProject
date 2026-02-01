# DNF 自动化搬砖脚本 (重构版)

这是一个用于《地下城与勇士》(DNF) 游戏的自动化脚本，可以记录并重放角色在科涅恩山副本中的键盘操作，实现自动刷图（搬砖）。

## 项目重构说明

本项目已进行全面重构，主要改进包括：

### 代码结构优化
- **模块化设计**: 将代码分为配置、自动化、角色、副本等独立模块
- **清晰的职责分离**: 每个模块负责特定功能
- **可维护性提升**: 代码更易于理解和修改

### 新增功能
- **配置文件管理**: 使用 JSON 配置文件管理设置和角色信息
- **日志系统**: 完整的日志记录，便于调试和追踪
- **命令行界面**: 支持命令行参数，更灵活的使用方式
- **错误处理**: 完善的异常处理机制

### 代码质量
- **类型提示**: 添加类型注解，提高代码可读性
- **文档字符串**: 完整的函数和类文档
- **命名规范**: 统一的命名风格
- **消除硬编码**: 所有配置项可通过配置文件修改

## 项目结构

```
pythonProject/
├── src/                          # 源代码目录
│   ├── config/                   # 配置管理模块
│   │   ├── settings.py          # 全局设置管理
│   │   └── character_config.py  # 角色配置管理
│   ├── automation/               # 自动化控制模块
│   │   ├── keyboard_controller.py  # 键盘控制
│   │   ├── mouse_controller.py     # 鼠标控制
│   │   └── image_detector.py       # 图像识别
│   ├── dungeon/                  # 副本运行模块
│   │   └── dungeon_runner.py    # 副本自动化逻辑
│   └── utils/                    # 工具模块
│       └── logger.py            # 日志工具
├── conf/                         # 配置文件目录
│   ├── settings.json            # 全局设置
│   ├── characters.json          # 角色配置
│   └── keyboard_events_*.json   # 键盘输入记录文件
├── images/                       # 图像资源目录
│   └── ZEROPL.png               # 疲劳值耗尽检测图像
├── logs/                         # 日志文件目录
├── run_automation.py            # 主程序入口
├── record_keyboard.py           # 键盘输入记录工具
└── requirements.txt             # 依赖包列表
```

## 安装

### 1. 安装 Python
确保已安装 Python 3.8 或更高版本。

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 记录角色技能

首先需要为每个角色的每个房间记录键盘输入：

#### 交互模式（推荐新手使用）
```bash
python record_keyboard.py
```
然后按照提示输入：
- 模式: `record`
- 角色名: 例如 `qiangpao`
- 房间号: `1` 到 `6`
- 记录时长: 例如 `60` (秒)

#### 命令行模式
```bash
# 记录枪炮师在房间1的技能
python record_keyboard.py --mode record --character qiangpao --room 1 --duration 60

# 测试复现
python record_keyboard.py --mode replay --character qiangpao --room 1
```

### 2. 配置角色信息

编辑 `conf/characters.json` 文件，配置角色信息：

```json
{
  "characters": [
    {
      "name": "qiangpao",           // 角色名
      "profession": "qiangpao",     // 职业
      "move_speed": 166,            // 移动速度
      "action_points": 1,           // 行动点数
      "position_x": 1080,           // 角色选择界面X坐标
      "position_y": 1138            // 角色选择界面Y坐标
    }
  ]
}
```

### 3. 配置副本设置

编辑 `conf/settings.json` 文件，配置副本和自动化参数：

```json
{
  "dungeon": {
    "room_adjustments": [0, -77, 69, 23, 95, -180]  // 每个房间的位置调整
  },
  "image_recognition": {
    "zero_pl_image_path": "images/ZEROPL.png",  // 疲劳值检测图像路径
    "threshold": 0.9                             // 图像匹配阈值
  }
}
```

### 4. 运行自动化脚本

#### 运行所有角色
```bash
python run_automation.py
```

#### 从第N个角色开始
```bash
python run_automation.py --start-from 2
```

#### 只运行指定角色
```bash
python run_automation.py --single-character qiangpao
```

#### 延迟启动
```bash
python run_automation.py --delay 120  # 延迟120秒后开始
```

#### 使用自定义配置文件
```bash
python run_automation.py --config my_settings.json --characters my_characters.json
```

## 配置说明

### 角色移动速度

角色的移动速度影响位置调整的准确性。可以通过以下方式获取：
1. 在游戏中查看角色属性面板
2. 记录实际移动距离和时间，计算速度
3. 通过测试调整，直到位置准确

### 房间位置调整

`room_adjustments` 数组定义了每个房间需要调整的位置：
- 正数：向上移动
- 负数：向下移动
- 0：不移动

需要根据实际情况调整这些值。

### 图像识别

脚本使用图像识别来检测疲劳值是否耗尽：
1. 截取疲劳值为0时的图像
2. 保存为 `images/ZEROPL.png`
3. 调整 `threshold` 参数以获得最佳识别效果

## 注意事项

### 安全性
- **仅供学习研究使用**
- 使用自动化脚本可能违反游戏服务条款
- 使用风险自负

### 使用建议
1. 首次使用前，先用单个角色测试
2. 确保游戏窗口在前台且未被遮挡
3. 建议在游戏窗口化模式下运行
4. 记录技能时，确保操作流畅完整
5. 定期检查日志文件，排查问题

### 故障排除

#### 键盘输入不准确
- 检查记录的 JSON 文件是否完整
- 重新记录该房间的技能
- 确保游戏窗口处于激活状态

#### 位置调整不准确
- 调整角色的 `move_speed` 参数
- 修改 `room_adjustments` 数组
- 使用测试模式验证位置

#### 疲劳值检测失败
- 重新截取疲劳值为0的图像
- 调整 `threshold` 参数
- 检查图像路径是否正确

## 开发

### 添加新角色
1. 在 `conf/characters.json` 中添加角色配置
2. 为该角色记录6个房间的技能
3. 运行测试确保正常工作

### 修改副本逻辑
编辑 `src/dungeon/dungeon_runner.py` 文件，修改副本运行逻辑。

### 自定义自动化行为
- 键盘控制: `src/automation/keyboard_controller.py`
- 鼠标控制: `src/automation/mouse_controller.py`
- 图像识别: `src/automation/image_detector.py`

## 工具脚本

### 获取鼠标坐标
```bash
python get_mouse_position.py
```
用于获取游戏中特定位置的坐标，配置角色选择位置时使用。

## 文档

- **QUICKSTART.md**: 5分钟快速上手指南
- **REFACTORING_SUMMARY.md**: 详细的重构总结报告

## 许可证

本项目仅供学习和研究使用。

## 更新日志

### v2.0.0 (重构版)
- 完全重构代码结构
- 添加配置文件管理
- 添加日志系统
- 改进命令行界面
- 添加类型提示和文档
- 提高代码可维护性
- 清理旧版本文件

### v1.0.0 (原始版本)
- 基础的键盘记录和重放功能
- 多角色自动切换
- 简单的图像识别
