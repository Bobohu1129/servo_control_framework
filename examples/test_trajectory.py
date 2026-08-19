"""
测试轨迹规划模块
运行: python examples/test_trajectory.py
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.trajectory import TrajectoryPlanner, TrajectoryType


def main():
    print("=== 轨迹规划测试 ===\n")
    
    planner = TrajectoryPlanner()
    
    # 测试参数
    start = 0.0
    end = 180.0
    num_points = 21  # 包含起点和终点，共21个点
    
    # 测试不同轨迹类型
    trajectory_types = [
        TrajectoryType.LINEAR,
        TrajectoryType.SMOOTH,
        TrajectoryType.SINUSOIDAL,
        TrajectoryType.TRAPEZOIDAL
    ]
    
    for traj_type in trajectory_types:
        print(f"--- {traj_type} 轨迹 ---")
        trajectory = planner.generate_trajectory(
            start, end, 
            duration=1.0, 
            num_points=num_points,
            traj_type=traj_type
        )
        
        # 打印轨迹点（每5个打印一个，避免输出太多）
        print("轨迹点（采样）:")
        for i in range(0, len(trajectory), 5):
            print(f"  t={i/(num_points-1):.2f}s, position={trajectory[i]:.1f}°")
        print(f"  终点: {trajectory[-1]:.1f}°")
        
        # 计算速度
        velocities = planner.get_velocity_profile(trajectory)
        max_velocity = max(velocities)
        print(f"  最大速度: {max_velocity:.1f}°/s")
        print()
    
    # 测试多舵机同步轨迹
    print("--- 多舵机同步轨迹 ---")
    starts = [0, 45, 90]
    ends = [180, 135, 0]
    multi_traj = planner.generate_multi_servo_trajectory(
        starts, ends, 
        duration=1.0, 
        num_points=11,
        traj_type=TrajectoryType.SMOOTH
    )
    
    print("各舵机轨迹（每2个点采样）:")
    for i in range(0, 11, 2):
        print(f"  t={i/10:.1f}s: ", end="")
        for j, traj in enumerate(multi_traj):
            print(f"舵机{j+1}={traj[i]:.1f}°  ", end="")
        print()
    
    print("\n=== 测试完成 ===")


if __name__ == "__main__":
    main()