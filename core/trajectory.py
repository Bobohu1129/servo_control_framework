"""
轨迹规划模块
用于生成舵机运动轨迹点
"""

from typing import List, Tuple, Optional
import math


class TrajectoryType:
    """轨迹类型常量"""
    LINEAR = "linear"           # 线性（匀速）
    SMOOTH = "smooth"           # 平滑（加速-匀速-减速）
    SINUSOIDAL = "sinusoidal"   # 正弦曲线
    TRAPEZOIDAL = "trapezoidal" # 梯形速度曲线


class TrajectoryPlanner:
    """
    轨迹规划器
    生成从起点到终点的运动轨迹点
    """
    
    def __init__(self, default_type: str = TrajectoryType.LINEAR):
        """
        初始化轨迹规划器
        
        Args:
            default_type: 默认轨迹类型
        """
        self.default_type = default_type
    
    def generate_trajectory(self, 
                           start: float, 
                           end: float, 
                           duration: float = 1.0,
                           num_points: int = 50,
                           traj_type: Optional[str] = None) -> List[float]:
        """
        生成轨迹点列表
        
        Args:
            start: 起始角度（度）
            end: 目标角度（度）
            duration: 运动时长（秒）
            num_points: 轨迹点数量
            traj_type: 轨迹类型，None表示使用默认类型
            
        Returns:
            List[float]: 轨迹点列表（包含起点和终点）
        """
        if traj_type is None:
            traj_type = self.default_type
        
        if traj_type == TrajectoryType.LINEAR:
            return self._linear_trajectory(start, end, num_points)
        elif traj_type == TrajectoryType.SMOOTH:
            return self._smooth_trajectory(start, end, num_points)
        elif traj_type == TrajectoryType.SINUSOIDAL:
            return self._sinusoidal_trajectory(start, end, num_points)
        elif traj_type == TrajectoryType.TRAPEZOIDAL:
            return self._trapezoidal_trajectory(start, end, num_points)
        else:
            print(f"警告: 未知轨迹类型 {traj_type}，使用线性轨迹")
            return self._linear_trajectory(start, end, num_points)
    
    def _linear_trajectory(self, start: float, end: float, num_points: int) -> List[float]:
        """线性轨迹（匀速运动）"""
        if num_points <= 1:
            return [start, end]
        
        trajectory = []
        for i in range(num_points):
            t = i / (num_points - 1)
            point = start + (end - start) * t
            trajectory.append(point)
        return trajectory
    
    def _smooth_trajectory(self, start: float, end: float, num_points: int) -> List[float]:
        """平滑轨迹（使用smoothstep函数，缓入缓出）"""
        if num_points <= 1:
            return [start, end]
        
        trajectory = []
        for i in range(num_points):
            t = i / (num_points - 1)
            # Smoothstep函数: 3t² - 2t³
            smooth_t = 3 * t**2 - 2 * t**3
            point = start + (end - start) * smooth_t
            trajectory.append(point)
        return trajectory
    
    def _sinusoidal_trajectory(self, start: float, end: float, num_points: int) -> List[float]:
        """正弦轨迹（速度按正弦变化）"""
        if num_points <= 1:
            return [start, end]
        
        trajectory = []
        for i in range(num_points):
            t = i / (num_points - 1)
            # 使用正弦函数生成平滑轨迹
            smooth_t = (1 - math.cos(math.pi * t)) / 2
            point = start + (end - start) * smooth_t
            trajectory.append(point)
        return trajectory
    
    def _trapezoidal_trajectory(self, start: float, end: float, num_points: int,
                               accel_ratio: float = 0.3) -> List[float]:
        """
        梯形速度轨迹（加速-匀速-减速）
        
        Args:
            accel_ratio: 加速段占总时间的比例（0-0.5）
        """
        if num_points <= 1:
            return [start, end]
        
        trajectory = []
        for i in range(num_points):
            t = i / (num_points - 1)
            
            if t < accel_ratio:
                # 加速段
                velocity_t = (t / accel_ratio) ** 2 / 2
            elif t < 1 - accel_ratio:
                # 匀速段
                velocity_t = accel_ratio / 2 + (t - accel_ratio)
            else:
                # 减速段
                remaining = 1 - t
                velocity_t = 1 - (remaining / accel_ratio) ** 2 / 2
            
            # 归一化
            normalized_t = velocity_t / (1 - accel_ratio)
            point = start + (end - start) * normalized_t
            trajectory.append(point)
        
        return trajectory
    
    def generate_multi_servo_trajectory(self,
                                       starts: List[float],
                                       ends: List[float],
                                       duration: float = 1.0,
                                       num_points: int = 50,
                                       traj_type: Optional[str] = None) -> List[List[float]]:
        """
        生成多舵机同步轨迹
        
        Args:
            starts: 各舵机起始角度列表
            ends: 各舵机目标角度列表
            duration: 运动时长（秒）
            num_points: 轨迹点数量
            traj_type: 轨迹类型
            
        Returns:
            List[List[float]]: 每个舵机的轨迹点列表
        """
        if len(starts) != len(ends):
            raise ValueError("starts和ends长度必须相同")
        
        trajectories = []
        for start, end in zip(starts, ends):
            traj = self.generate_trajectory(start, end, duration, num_points, traj_type)
            trajectories.append(traj)
        
        return trajectories
    
    def get_velocity_profile(self, trajectory: List[float], time_step: float = 0.02) -> List[float]:
        """
        计算轨迹的速度分布
        
        Args:
            trajectory: 轨迹点列表
            time_step: 时间步长（秒）
            
        Returns:
            List[float]: 各时间点的速度
        """
        if len(trajectory) < 2:
            return [0.0] * len(trajectory)
        
        velocities = [0.0]  # 初始速度为0
        for i in range(1, len(trajectory)):
            velocity = (trajectory[i] - trajectory[i-1]) / time_step
            velocities.append(velocity)
        
        return velocities