"""
舵机控制命令行工具
用法示例：
    python -m cli.servo_cli list
    python -m cli.servo_cli move --id 1 --angle 90
    python -m cli.servo_cli group-move --positions "1:90,2:120"
"""

import sys
import os
import argparse

# 确保项目根目录在 Python 路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from drivers.virtual_servo import VirtualServo
from core.servo_group import ServoGroup


def create_demo_group() -> ServoGroup:
    """创建一个示例舵机组"""
    group = ServoGroup(name="CLI演示组")
    
    servo1 = VirtualServo(servo_id=1, name="舵机1", default_speed=60)
    servo2 = VirtualServo(servo_id=2, name="舵机2", default_speed=90)
    servo3 = VirtualServo(servo_id=3, name="舵机3", default_speed=120)
    
    group.add_servo(servo1)
    group.add_servo(servo2)
    group.add_servo(servo3)
    
    group.connect_all()
    group.enable_torque_all(True)
    
    return group


def cmd_list(args):
    """列出所有可用舵机"""
    print("=== 可用舵机 ===")
    print("1: 虚拟舵机1")
    print("2: 虚拟舵机2")
    print("3: 虚拟舵机3")
    print("\n提示: 当前为虚拟舵机模式，接入真实硬件后可替换为实际舵机")


def cmd_move(args):
    """控制单个舵机移动到指定角度"""
    print(f"=== 控制舵机 {args.id} ===")
    
    group = create_demo_group()
    servo = group.get_servo(args.id)
    
    if servo is None:
        print(f"错误: 舵机ID {args.id} 不存在")
        return
    
    print(f"目标角度: {args.angle}°")
    if args.speed:
        print(f"指定速度: {args.speed}°/s")
        servo.set_position(args.angle, speed=args.speed)
    else:
        servo.set_position(args.angle)
    
    import time
    time.sleep(1)
    
    state = servo.get_state()
    print(f"当前位置: {state.position:.1f}°")
    print(f"是否运动: {state.is_moving}")
    
    group.disconnect_all()


def cmd_group_move(args):
    """控制多个舵机同时运动"""
    print("=== 多舵机同步运动 ===")
    
    # 解析位置参数，格式: "1:90,2:120,3:60"
    positions = {}
    try:
        for item in args.positions.split(","):
            servo_id, angle = item.split(":")
            positions[int(servo_id)] = float(angle)
    except ValueError:
        print("错误: 位置格式应为 '1:90,2:120'")
        return
    
    print(f"目标位置: {positions}")
    
    group = create_demo_group()
    
    if args.sync:
        group.set_all_positions_sync(positions, speed=args.speed)
    else:
        group.set_all_positions(positions)
    
    import time
    time.sleep(2)
    
    group.print_status()
    group.disconnect_all()


def cmd_status(args):
    """查看所有舵机状态"""
    print("=== 舵机状态 ===")
    
    group = create_demo_group()
    group.print_status()
    group.disconnect_all()


def main():
    parser = argparse.ArgumentParser(
        description="舵机控制命令行工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s list
  %(prog)s move --id 1 --angle 90
  %(prog)s move --id 2 --angle 45 --speed 30
  %(prog)s group-move --positions "1:90,2:120,3:60"
  %(prog)s group-move --positions "1:0,2:180" --sync --speed 60
  %(prog)s status
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # list 命令
    parser_list = subparsers.add_parser("list", help="列出所有可用舵机")
    parser_list.set_defaults(func=cmd_list)
    
    # move 命令
    parser_move = subparsers.add_parser("move", help="控制单个舵机移动")
    parser_move.add_argument("--id", type=int, required=True, help="舵机ID")
    parser_move.add_argument("--angle", type=float, required=True, help="目标角度（度）")
    parser_move.add_argument("--speed", type=float, help="运动速度（度/秒）")
    parser_move.set_defaults(func=cmd_move)
    
    # group-move 命令
    parser_group = subparsers.add_parser("group-move", help="控制多个舵机运动")
    parser_group.add_argument("--positions", type=str, required=True,
                             help='目标位置，格式: "1:90,2:120"')
    parser_group.add_argument("--sync", action="store_true", help="是否同步运动")
    parser_group.add_argument("--speed", type=float, help="统一速度（度/秒）")
    parser_group.set_defaults(func=cmd_group_move)
    
    # status 命令
    parser_status = subparsers.add_parser("status", help="查看舵机状态")
    parser_status.set_defaults(func=cmd_status)
    
    args = parser.parse_args()
    
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()