"""
舵机组管理模块
用于同时管理和控制多个舵机
"""

from typing import Dict, List, Optional
from core.servo_base import ServoBase, ServoState


class ServoGroup:
    """
    舵机组管理器
    可以同时控制多个舵机，支持同步和异步运动
    """
    
    def __init__(self, name: str = "servo_group"):
        """
        初始化舵机组
        
        Args:
            name: 组名称
        """
        self.name = name
        self._servos: Dict[int, ServoBase] = {}
        
    # ========== 舵机管理 ==========
    
    def add_servo(self, servo: ServoBase) -> bool:
        """
        添加舵机到组
        
        Args:
            servo: 舵机实例
            
        Returns:
            bool: 是否添加成功
        """
        if servo.servo_id in self._servos:
            print(f"[{self.name}] 警告: 舵机ID {servo.servo_id} 已存在，添加失败")
            return False
        
        self._servos[servo.servo_id] = servo
        print(f"[{self.name}] 添加舵机: {servo.name} (ID: {servo.servo_id})")
        return True
    
    def remove_servo(self, servo_id: int) -> bool:
        """
        从组中移除舵机
        
        Args:
            servo_id: 舵机ID
            
        Returns:
            bool: 是否移除成功
        """
        if servo_id not in self._servos:
            print(f"[{self.name}] 警告: 舵机ID {servo_id} 不存在")
            return False
        
        servo = self._servos.pop(servo_id)
        print(f"[{self.name}] 移除舵机: {servo.name} (ID: {servo_id})")
        return True
    
    def get_servo(self, servo_id: int) -> Optional[ServoBase]:
        """获取指定舵机"""
        return self._servos.get(servo_id)
    
    def get_all_servos(self) -> List[ServoBase]:
        """获取所有舵机"""
        return list(self._servos.values())
    
    def get_servo_count(self) -> int:
        """获取舵机数量"""
        return len(self._servos)
    
    # ========== 连接管理 ==========
    
    def connect_all(self) -> bool:
        """连接所有舵机"""
        success = True
        for servo in self._servos.values():
            if not servo.connect():
                success = False
        return success
    
    def disconnect_all(self) -> None:
        """断开所有舵机"""
        for servo in self._servos.values():
            servo.disconnect()
    
    # ========== 批量控制 ==========
    
    def set_all_positions(self, positions: Dict[int, float]) -> Dict[int, bool]:
        """
        批量设置舵机位置（异步运动）
        
        Args:
            positions: {舵机ID: 目标角度} 字典
            
        Returns:
            Dict[int, bool]: 每个舵机的设置结果
        """
        results = {}
        for servo_id, position in positions.items():
            servo = self._servos.get(servo_id)
            if servo is None:
                print(f"[{self.name}] 警告: 舵机ID {servo_id} 不存在")
                results[servo_id] = False
            else:
                results[servo_id] = servo.set_position(position)
        return results
    
    def set_all_positions_sync(self, positions: Dict[int, float], 
                               speed: Optional[float] = None) -> Dict[int, bool]:
        """
        批量设置舵机位置（同步运动）
        所有舵机使用相同速度，同时开始运动
        
        Args:
            positions: {舵机ID: 目标角度} 字典
            speed: 统一速度（度/秒），None表示各自默认速度
            
        Returns:
            Dict[int, bool]: 每个舵机的设置结果
        """
        results = {}
        
        # 如果指定了统一速度，先设置所有舵机速度
        if speed is not None:
            for servo in self._servos.values():
                servo.set_speed(speed)
        
        # 同时设置所有位置
        for servo_id, position in positions.items():
            servo = self._servos.get(servo_id)
            if servo is None:
                print(f"[{self.name}] 警告: 舵机ID {servo_id} 不存在")
                results[servo_id] = False
            else:
                results[servo_id] = servo.set_position(position, speed)
        
        return results
    
    def enable_torque_all(self, enable: bool) -> None:
        """使能/失能所有舵机力矩"""
        for servo in self._servos.values():
            servo.enable_torque(enable)
    
    # ========== 状态获取 ==========
    
    def get_all_states(self) -> Dict[int, ServoState]:
        """获取所有舵机状态"""
        states = {}
        for servo_id, servo in self._servos.items():
            states[servo_id] = servo.get_state()
        return states
    
    def is_all_moving(self) -> bool:
        """检查是否有舵机在运动"""
        for servo in self._servos.values():
            if servo.get_state().is_moving:
                return True
        return False
    
    def wait_until_done(self, timeout: float = 10.0, check_interval: float = 0.1) -> bool:
        """
        等待所有舵机运动完成
        
        Args:
            timeout: 超时时间（秒）
            check_interval: 检查间隔（秒）
            
        Returns:
            bool: 是否在超时前完成
        """
        import time
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if not self.is_all_moving():
                return True
            time.sleep(check_interval)
        
        print(f"[{self.name}] 警告: 等待超时")
        return False
    
    # ========== 信息显示 ==========
    
    def print_status(self) -> None:
        """打印所有舵机状态"""
        print(f"\n=== {self.name} 状态 ===")
        print(f"舵机数量: {self.get_servo_count()}")
        for servo in self._servos.values():
            state = servo.get_state()
            print(f"  {servo.name}: {state}")
        print()
    
    def __str__(self) -> str:
        return f"ServoGroup '{self.name}' ({self.get_servo_count()} servos)"