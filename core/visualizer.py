"""
轨迹可视化模块
用于绘制舵机运动轨迹曲线
"""

import os
from typing import List, Optional
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端，适合服务器/脚本环境


class TrajectoryVisualizer:
    """
    轨迹可视化器
    绘制轨迹曲线、速度曲线，支持多舵机对比
    """
    
    def __init__(self, save_dir: str = "docs/images"):
        """
        初始化可视化器
        
        Args:
            save_dir: 图片保存目录
        """
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
        
        # 设置中文字体
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False
    
    def plot_trajectory(self, 
                       trajectory: List[float],
                       title: str = "舵机运动轨迹",
                       save_name: Optional[str] = None,
                       show_velocity: bool = True,
                       time_step: float = 0.02) -> str:
        """
        绘制单个轨迹曲线
        
        Args:
            trajectory: 轨迹点列表
            title: 图标题
            save_name: 保存文件名（不含扩展名）
            show_velocity: 是否同时显示速度曲线
            time_step: 时间步长（秒）
            
        Returns:
            str: 保存的图片路径
        """
        num_points = len(trajectory)
        time_points = [i * time_step for i in range(num_points)]
        
        if show_velocity:
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        else:
            fig, ax1 = plt.subplots(1, 1, figsize=(10, 6))
        
        # 位置曲线
        ax1.plot(time_points, trajectory, 'b-', linewidth=2, label='位置')
        ax1.set_xlabel('时间 (s)')
        ax1.set_ylabel('角度 (度)')
        ax1.set_title(title)
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # 速度曲线
        if show_velocity:
            velocities = [0.0]
            for i in range(1, len(trajectory)):
                v = (trajectory[i] - trajectory[i-1]) / time_step
                velocities.append(v)
            
            ax2.plot(time_points, velocities, 'r-', linewidth=2, label='速度')
            ax2.set_xlabel('时间 (s)')
            ax2.set_ylabel('速度 (度/秒)')
            ax2.grid(True, alpha=0.3)
            ax2.legend()
        
        plt.tight_layout()
        
        if save_name is None:
            save_name = title.replace(" ", "_").replace("/", "_")
        
        save_path = os.path.join(self.save_dir, f"{save_name}.png")
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"图片已保存: {save_path}")
        return save_path
    
    def plot_trajectory_comparison(self,
                                  trajectories: List[List[float]],
                                  labels: List[str],
                                  title: str = "轨迹对比",
                                  save_name: Optional[str] = None,
                                  time_step: float = 0.02) -> str:
        """
        绘制多个轨迹对比图
        
        Args:
            trajectories: 多个轨迹点列表
            labels: 每个轨迹的标签
            title: 图标题
            save_name: 保存文件名
            time_step: 时间步长
            
        Returns:
            str: 保存的图片路径
        """
        if len(trajectories) != len(labels):
            raise ValueError("trajectories和labels长度必须相同")
        
        plt.figure(figsize=(10, 6))
        
        colors = ['b', 'r', 'g', 'orange', 'purple', 'brown']
        
        for i, (traj, label) in enumerate(zip(trajectories, labels)):
            num_points = len(traj)
            time_points = [j * time_step for j in range(num_points)]
            color = colors[i % len(colors)]
            plt.plot(time_points, traj, color=color, linewidth=2, label=label)
        
        plt.xlabel('时间 (s)')
        plt.ylabel('角度 (度)')
        plt.title(title)
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        
        if save_name is None:
            save_name = title.replace(" ", "_").replace("/", "_")
        
        save_path = os.path.join(self.save_dir, f"{save_name}.png")
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"对比图已保存: {save_path}")
        return save_path
    
    def plot_multi_servo_trajectory(self,
                                   trajectories: List[List[float]],
                                   servo_names: List[str],
                                   title: str = "多舵机同步轨迹",
                                   save_name: Optional[str] = None,
                                   time_step: float = 0.02) -> str:
        """
        绘制多舵机同步运动轨迹
        
        Args:
            trajectories: 各舵机的轨迹点列表
            servo_names: 舵机名称列表
            title: 图标题
            save_name: 保存文件名
            time_step: 时间步长
            
        Returns:
            str: 保存的图片路径
        """
        return self.plot_trajectory_comparison(
            trajectories, servo_names, title, save_name, time_step
        )