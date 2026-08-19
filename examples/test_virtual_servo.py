"""
测试虚拟舵机
运行: python examples/test_virtual_servo.py
"""

import sys
import os
import time

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from drivers.virtual_servo import VirtualServo


def main():
    print("=== 虚拟舵机测试 ===\n")
    
    # 创建舵机实例
    servo = VirtualServo(servo_id=1, name="测试舵机", default_speed=90)
    
    # 连接
    servo.connect()
    print()
    
    # 使能力矩
    servo.enable_torque(True)
    print()
    
    # 测试位置控制
    print("移动到 90 度...")
    servo.set_position(90)
    time.sleep(1)
    state = servo.get_state()
    print(f"当前位置: {state.position:.1f}°\n")
    
    print("移动到 180 度...")
    servo.set_position(180)
    time.sleep(1)
    state = servo.get_state()
    print(f"当前位置: {state.position:.1f}°\n")
    
    print("移动到 0 度...")
    servo.set_position(0)
    time.sleep(1)
    state = servo.get_state()
    print(f"当前位置: {state.position:.1f}°\n")
    
    # 测试超范围保护
    print("测试超范围: 200度")
    servo.set_position(200)
    time.sleep(1)
    state = servo.get_state()
    print(f"当前位置: {state.position:.1f}°\n")
    
    # 断开连接
    servo.disconnect()


if __name__ == "__main__":
    main()