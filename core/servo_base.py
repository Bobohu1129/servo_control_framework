"""
舵机控制框架 - 核心抽象层
定义所有舵机必须实现的统一接口
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ServoMode(Enum):
    """舵机控制模式"""
    POSITION = "position"      # 位置控制模式
    VELOCITY = "velocity"      # 速度控制模式
    TORQUE = "torque"          # 力矩控制模式


@dataclass
class ServoState:
    """舵机状态信息"""
    servo_id: int              # 舵机ID
    position: float            # 当前位置（角度）
    velocity: float            # 当前速度
    torque: float              # 当前力矩
    temperature: float         # 温度
    voltage: float             # 电压
    is_moving: bool            # 是否在运动中
    error_code: int            # 错误码（0表示正常）
    
    def __str__(self):
        return (f"Servo {self.servo_id}: "
                f"pos={self.position:.1f}°, "
                f"vel={self.velocity:.1f}°/s, "
                f"torque={self.torque:.2f}, "
                f"temp={self.temperature:.1f}°C, "
                f"voltage={self.voltage:.1f}V, "
                f"moving={self.is_moving}, "
                f"error={self.error_code}")


class ServoBase(ABC):
    """
    舵机抽象基类
    所有具体舵机驱动（如SG90、飞特STS等）都必须继承此类并实现所有抽象方法
    """
    
    def __init__(self, servo_id: int, name: str = "", 
                 min_angle: float = 0.0, max_angle: float = 180.0):
        """
        初始化舵机
        
        Args:
            servo_id: 舵机ID（用于多舵机管理）
            name: 舵机名称（可选）
            min_angle: 最小角度限制
            max_angle: 最大角度限制
        """
        self.servo_id = servo_id
        self.name = name or f"servo_{servo_id}"
        self.min_angle = min_angle
        self.max_angle = max_angle
        self._mode = ServoMode.POSITION
        self._connected = False
        self._target_position = 0.0
        
    # ========== 连接管理 ==========
    
    @abstractmethod
    def connect(self) -> bool:
        """连接舵机，返回是否成功"""
        pass
    
    @abstractmethod
    def disconnect(self) -> None:
        """断开舵机连接"""
        pass
    
    @property
    def is_connected(self) -> bool:
        """是否已连接"""
        return self._connected
    
    # ========== 基本控制 ==========
    
    @abstractmethod
    def set_position(self, position: float, speed: Optional[float] = None) -> bool:
        """
        设置目标位置
        
        Args:
            position: 目标角度（度）
            speed: 运动速度（度/秒），None表示默认速度
            
        Returns:
            bool: 是否设置成功
        """
        pass
    
    @abstractmethod
    def get_position(self) -> float:
        """获取当前位置（度）"""
        pass
    
    @abstractmethod
    def set_speed(self, speed: float) -> bool:
        """设置运动速度（度/秒）"""
        pass
    
    @abstractmethod
    def get_state(self) -> ServoState:
        """获取舵机完整状态"""
        pass
    
    @abstractmethod
    def enable_torque(self, enable: bool) -> bool:
        """使能/失能力矩"""
        pass
    
    # ========== 通用方法 ==========
    
    def set_mode(self, mode: ServoMode) -> None:
        """设置控制模式"""
        self._mode = mode
        print(f"[{self.name}] 模式切换为: {mode.value}")
    
    def get_mode(self) -> ServoMode:
        """获取当前控制模式"""
        return self._mode
    
    def _check_angle_range(self, angle: float) -> float:
        """检查并限制角度范围"""
        if angle < self.min_angle:
            print(f"[{self.name}] 警告: 角度 {angle}° 超出最小值 {self.min_angle}°，已限制")
            return self.min_angle
        if angle > self.max_angle:
            print(f"[{self.name}] 警告: 角度 {angle}° 超出最大值 {self.max_angle}°，已限制")
            return self.max_angle
        return angle
    
    def __str__(self):
        return f"{self.name} (ID: {self.servo_id}, Connected: {self._connected})"