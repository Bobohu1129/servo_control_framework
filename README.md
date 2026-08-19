# Servo Control Framework

一个通用的多舵机控制框架，支持多种舵机型号、多舵机协同运动、轨迹规划和实时状态监控。

## 项目背景

本项目源于仿生机器人开发中的实际需求：在唇音同步机器人开发过程中，需要同时控制多个舵机完成复杂的面部表情动作。市面上的舵机控制库往往只支持特定型号，且缺少轨迹规划和多舵机协同能力。因此开发了这个通用的舵机控制框架。

## 功能特性

- **硬件抽象层**：通过统一接口支持不同型号舵机，当前已实现虚拟舵机（用于开发测试）
- **多舵机管理**：支持批量连接、批量控制、同步/异步运动
- **轨迹规划**：支持线性、平滑、正弦、梯形速度曲线
- **状态监控**：实时获取舵机位置、速度、力矩、温度、电压等状态
- **命令行工具**：提供 CLI 工具，方便快速测试和调试
- **角度保护**：自动检测并限制超出范围的指令

## 项目结构
servo_control_framework/
├── core/ # 核心抽象层
│ ├── servo_base.py # 舵机抽象基类
│ ├── servo_group.py # 舵机组管理
│ └── trajectory.py # 轨迹规划
├── drivers/ # 具体舵机驱动
│ └── virtual_servo.py # 虚拟舵机（开发测试用）
├── cli/ # 命令行工具
│ └── servo_cli.py # CLI 入口
├── examples/ # 示例代码
│ ├── test_virtual_servo.py
│ ├── test_servo_group.py
│ └── test_trajectory.py
├── tests/ # 单元测试
├── docs/ # 文档
├── requirements.txt # 依赖
└── README.md

## 快速开始

### 环境要求

- Python 3.8+
- pyserial（用于真实硬件通信）

### 安装

```bash
git clone <your-repo-url>
cd servo_control_framework
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

python -m pip install -r requirements.txt

```

### 运行示例

```bash
# 测试虚拟舵机
python examples/test_virtual_servo.py

# 测试多舵机管理
python examples/test_servo_group.py

# 测试轨迹规划
python examples/test_trajectory.py
```

### 使用 CLI 工具

```bash
# 列出可用舵机
python -m cli.servo_cli list

# 控制单个舵机
python -m cli.servo_cli move --id 1 --angle 90

# 多舵机同步运动
python -m cli.servo_cli group-move --positions "1:90,2:120,3:60" --sync --speed 60

# 查看状态
python -m cli.servo_cli status
```

### 使用示例
```python
# 导入相关模块
from drivers.virtual_servo import VirtualServo
from core.servo_group import ServoGroup
from core.trajectory import TrajectoryPlanner

# 创建舵机
servo = VirtualServo(servo_id=1, name="舵机1")
servo.connect()
servo.enable_torque(True)
servo.set_position(90)

# 多舵机管理
group = ServoGroup()
group.add_servo(servo)
group.set_all_positions_sync({1: 180}, speed=60)

# 轨迹规划
planner = TrajectoryPlanner()
trajectory = planner.generate_trajectory(0, 180, duration=1.0, traj_type="smooth")
```

### 后续规划
添加 SG90 真实舵机驱动
添加 Dynamixel 舵机驱动
支持 ROS2 集成
添加轨迹可视化工具
添加单元测试
添加速度/加速度限制功能