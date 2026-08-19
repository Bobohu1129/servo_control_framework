"""
测试舵机组管理
运行: python examples/test_servo_group.py
"""

import sys
import os
import time

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from drivers.virtual_servo import VirtualServo
from core.servo_group import ServoGroup


def main():
    print("=== 舵机组管理测试 ===\n")
    
    # 创建舵机组
    group = ServoGroup(name="测试组")
    
    # 创建三个虚拟舵机
    servo1 = VirtualServo(servo_id=1, name="舵机1", default_speed=60)
    servo2 = VirtualServo(servo_id=2, name="舵机2", default_speed=90)
    servo3 = VirtualServo(servo_id=3, name="舵机3", default_speed=120)
    
    # 添加到组
    group.add_servo(servo1)
    group.add_servo(servo2)
    group.add_servo(servo3)
    print()
    
    # 连接所有舵机
    print("连接所有舵机...")
    group.connect_all()
    print()
    
    # 使能所有舵机力矩
    print("使能所有舵机力矩...")
    group.enable_torque_all(True)
    print()
    
    # 测试异步运动（各自不同速度）
    print("异步运动测试（各自不同速度）...")
    group.set_all_positions({
        1: 90,
        2: 120,
        3: 60
    })
    time.sleep(2)
    group.print_status()
    
    # 测试同步运动（统一速度）
    print("同步运动测试（统一速度 90°/s）...")
    group.set_all_positions_sync({
        1: 180,
        2: 0,
        3: 90
    }, speed=90)
    time.sleep(2)
    group.print_status()
    
    # 等待所有舵机完成
    print("等待所有舵机完成运动...")
    if group.wait_until_done(timeout=10):
        print("所有舵机已完成运动\n")
    else:
        print("等待超时\n")
    
    group.print_status()
    
    # 断开所有舵机
    print("断开所有舵机...")
    group.disconnect_all()
    print()
    
    print("=== 测试完成 ===")


if __name__ == "__main__":
    main()