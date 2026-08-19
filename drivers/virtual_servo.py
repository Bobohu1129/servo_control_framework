"""
虚拟舵机驱动 - 用于测试和开发，不依赖真实硬件
"""

import time
from typing import Optional
from core.servo_base import ServoBase, ServoState, ServoMode


class VirtualServo(ServoBase):
    """
    虚拟舵机
    模拟真实舵机的行为，但不连接任何硬件
    用于开发测试和演示
    """
    
    def __init__(self, servo_id: int, name: str = "", 
                 min_angle: float = 0.0, max_angle: float = 180.0,
                 default_speed: float = 60.0):
        """
        初始化虚拟舵机
        
        Args:
            servo_id: 舵机ID
            name: 舵机名称
            min_angle: 最小角度
            max_angle: 最大角度
            default_speed: 默认速度（度/秒）
        """
        super().__init__(servo_id, name, min_angle, max_angle)
        self._current_position = 0.0
        self._target_position = 0.0
        self._current_speed = 0.0
        self._default_speed = default_speed
        self._torque_enabled = False
        self._temperature = 25.0
        self._voltage = 5.0
        self._last_update_time = time.time()
        
    def connect(self) -> bool:
        """连接虚拟舵机（总是成功）"""
        self._connected = True
        print(f"[{self.name}] 虚拟舵机已连接")
        return True
    
    def disconnect(self) -> None:
        """断开虚拟舵机"""
        self._connected = False
        self._torque_enabled = False
        print(f"[{self.name}] 虚拟舵机已断开")
    
    def set_position(self, position: float, speed: Optional[float] = None) -> bool:
        """设置目标位置"""
        if not self._connected:
            print(f"[{self.name}] 错误: 舵机未连接")
            return False
        
        position = self._check_angle_range(position)
        self._target_position = position
        
        if speed is not None:
            self._current_speed = speed
        else:
            self._current_speed = self._default_speed
            
        print(f"[{self.name}] 目标位置: {position:.1f}°, 速度: {self._current_speed:.1f}°/s")
        return True
    
    def get_position(self) -> float:
        """获取当前位置"""
        self._update_position()
        return self._current_position
    
    def set_speed(self, speed: float) -> bool:
        """设置运动速度"""
        if speed < 0:
            print(f"[{self.name}] 错误: 速度不能为负数")
            return False
        self._current_speed = speed
        self._default_speed = speed
        print(f"[{self.name}] 速度设置为: {speed:.1f}°/s")
        return True
    
    def get_state(self) -> ServoState:
        """获取舵机状态"""
        self._update_position()
        is_moving = abs(self._current_position - self._target_position) > 0.1
        
        return ServoState(
            servo_id=self.servo_id,
            position=self._current_position,
            velocity=self._current_speed if is_moving else 0.0,
            torque=0.1 if is_moving else 0.0,
            temperature=self._temperature,
            voltage=self._voltage,
            is_moving=is_moving,
            error_code=0
        )
    
    def enable_torque(self, enable: bool) -> bool:
        """使能/失能力矩"""
        self._torque_enabled = enable
        status = "使能" if enable else "失能"
        print(f"[{self.name}] 力矩{status}")
        return True
    
    def _update_position(self):
        """模拟位置更新（基于时间）"""
        if not self._torque_enabled:
            return
            
        current_time = time.time()
        dt = current_time - self._last_update_time
        self._last_update_time = current_time
        
        if abs(self._current_position - self._target_position) > 0.1:
            direction = 1 if self._target_position > self._current_position else -1
            step = self._current_speed * dt
            self._current_position += direction * min(step, abs(self._target_position - self._current_position))
