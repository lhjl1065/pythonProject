# 快速开始指南

## 5分钟快速上手

### 1. 安装依赖 (1分钟)

```bash
pip install -r requirements.txt
```

### 2. 准备疲劳值检测图像 (1分钟)

1. 在游戏中等待疲劳值耗尽
2. 截取疲劳值为0的图像
3. 创建 `images` 目录
4. 保存图像为 `images/ZEROPL.png`

### 3. 记录第一个角色的技能 (2分钟)

```bash
# 启动记录工具
python record_keyboard.py

# 按提示输入:
# 模式: record
# 角色名: qiangpao (或你的角色名)
# 房间号: 1
# 配置目录: conf
# 记录时长: 60
```

在记录开始后，在游戏中执行该房间的技能循环。

重复此步骤，记录房间 2-6 的技能。

### 4. 测试运行 (1分钟)

```bash
# 测试单个角色
python run_automation.py --single-character qiangpao
```

## 完整配置流程

### 步骤 1: 配置角色信息

编辑 `conf/characters.json`，添加或修改你的角色：

```json
{
  "characters": [
    {
      "name": "qiangpao",
      "profession": "qiangpao",
      "move_speed": 166,
      "action_points": 1,
      "position_x": 1080,
      "position_y": 1138
    }
  ]
}
```

**如何获取移动速度:**
1. 在游戏中查看角色属性
2. 或通过测试调整，直到位置准确

**如何获取角色位置坐标:**
1. 运行 `getMouseXY.py` (如果存在)
2. 或使用 `python -c "import pyautogui; print(pyautogui.position())"` 获取鼠标位置
3. 将鼠标移动到角色选择界面的角色头像上，记录坐标

### 步骤 2: 记录所有房间的技能

对于每个角色，需要记录6个房间的技能：

```bash
# 房间 1
python record_keyboard.py --mode record --character qiangpao --room 1 --duration 60

# 房间 2
python record_keyboard.py --mode record --character qiangpao --room 2 --duration 60

# ... 依此类推，直到房间 6
```

**记录技巧:**
- 确保游戏窗口在前台
- 记录时长要足够完成技能循环
- 建议多留几秒缓冲时间
- 记录完成后可以用 replay 模式测试

### 步骤 3: 调整房间位置

编辑 `conf/settings.json`，调整每个房间的位置偏移：

```json
{
  "dungeon": {
    "room_adjustments": [0, -77, 69, 23, 95, -180]
  }
}
```

**调整方法:**
1. 先使用默认值测试
2. 观察角色在每个房间的位置
3. 如果位置偏上，增加负数值
4. 如果位置偏下，增加正数值
5. 反复测试直到位置准确

### 步骤 4: 运行自动化

```bash
# 运行所有角色
python run_automation.py

# 或只运行特定角色
python run_automation.py --single-character qiangpao

# 延迟启动 (例如2小时后)
python run_automation.py --delay 7200
```

## 常用命令

### 记录技能

```bash
# 交互模式 (推荐)
python record_keyboard.py

# 命令行模式
python record_keyboard.py --mode record --character 角色名 --room 房间号 --duration 时长
```

### 测试技能

```bash
# 测试某个房间的技能
python record_keyboard.py --mode replay --character 角色名 --room 房间号
```

### 运行自动化

```bash
# 所有角色
python run_automation.py

# 单个角色
python run_automation.py --single-character 角色名

# 从第N个角色开始
python run_automation.py --start-from 2

# 延迟启动
python run_automation.py --delay 秒数
```

## 检查清单

在正式运行前，确保：

- [ ] 已安装所有依赖包
- [ ] 已创建疲劳值检测图像 `images/ZEROPL.png`
- [ ] 已配置角色信息 `conf/characters.json`
- [ ] 已记录所有角色的6个房间技能
- [ ] 已调整房间位置偏移 `conf/settings.json`
- [ ] 已测试单个角色运行正常
- [ ] 游戏窗口在前台且未被遮挡
- [ ] 游戏分辨率与配置匹配

## 故障排除

### 问题: 键盘输入不执行

**解决方案:**
1. 确保游戏窗口在前台
2. 检查是否以管理员权限运行
3. 确认键盘事件文件存在且格式正确

### 问题: 位置不准确

**解决方案:**
1. 调整角色的 `move_speed` 参数
2. 修改 `room_adjustments` 数组
3. 多次测试找到最佳值

### 问题: 疲劳值检测失败

**解决方案:**
1. 重新截取更清晰的图像
2. 降低 `threshold` 值 (例如从 0.9 改为 0.8)
3. 确保图像路径正确

### 问题: 程序崩溃

**解决方案:**
1. 查看 `logs/` 目录下的日志文件
2. 检查是否缺少依赖包
3. 确认配置文件格式正确

## 进阶技巧

### 1. 批量记录技能

创建一个批处理脚本 `record_all.bat`:

```batch
@echo off
python record_keyboard.py --mode record --character qiangpao --room 1 --duration 60
timeout /t 5
python record_keyboard.py --mode record --character qiangpao --room 2 --duration 60
timeout /t 5
REM ... 继续其他房间
```

### 2. 定时启动

使用 Windows 任务计划程序或 cron (Linux) 定时运行脚本。

### 3. 多账号支持

为每个账号创建独立的配置文件：

```bash
python run_automation.py --config conf/account1_settings.json --characters conf/account1_characters.json
```

### 4. 自定义日志级别

修改 `run_automation.py` 中的日志级别：

```python
logger = setup_logger(level=logging.DEBUG)  # 更详细的日志
```

## 下一步

- 阅读 `README_REFACTORED.md` 了解完整功能
- 查看 `MIGRATION_GUIDE.md` 了解从旧版本迁移
- 探索 `src/` 目录下的代码，自定义功能

## 获取帮助

遇到问题时：
1. 查看日志文件: `logs/dnf_automation_*.log`
2. 检查配置文件格式
3. 确认所有文件路径正确
4. 参考完整文档
