"""
测试轨迹可视化
运行: python examples/test_visualizer.py
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.trajectory import TrajectoryPlanner, TrajectoryType
from core.visualizer import TrajectoryVisualizer


def main():
    print("=== 轨迹可视化测试 ===\n")
    
    planner = TrajectoryPlanner()
    visualizer = TrajectoryVisualizer()
    
    start = 0.0
    end = 180.0
    num_points = 101  # 更多点让曲线更平滑
    
    # 生成并绘制各种轨迹
    print("生成轨迹并绘图...")
    
    # 1. 线性轨迹
    linear_traj = planner.generate_trajectory(
        start, end, num_points=num_points, traj_type=TrajectoryType.LINEAR
    )
    visualizer.plot_trajectory(
        linear_traj, 
        title="线性轨迹（匀速运动）",
        save_name="linear_trajectory"
    )
    print()
    
    # 2. 平滑轨迹
    smooth_traj = planner.generate_trajectory(
        start, end, num_points=num_points, traj_type=TrajectoryType.SMOOTH
    )
    visualizer.plot_trajectory(
        smooth_traj,
        title="平滑轨迹（缓入缓出）",
        save_name="smooth_trajectory"
    )
    print()
    
    # 3. 正弦轨迹
    sinusoidal_traj = planner.generate_trajectory(
        start, end, num_points=num_points, traj_type=TrajectoryType.SINUSOIDAL
    )
    visualizer.plot_trajectory(
        sinusoidal_traj,
        title="正弦轨迹（正弦速度曲线）",
        save_name="sinusoidal_trajectory"
    )
    print()
    
    # 4. 梯形速度轨迹
    trapezoidal_traj = planner.generate_trajectory(
        start, end, num_points=num_points, traj_type=TrajectoryType.TRAPEZOIDAL
    )
    visualizer.plot_trajectory(
        trapezoidal_traj,
        title="梯形速度轨迹（加速-匀速-减速）",
        save_name="trapezoidal_trajectory"
    )
    print()
    
    # 5. 四种轨迹对比
    print("生成轨迹对比图...")
    visualizer.plot_trajectory_comparison(
        [linear_traj, smooth_traj, sinusoidal_traj, trapezoidal_traj],
        ["线性", "平滑", "正弦", "梯形"],
        title="四种轨迹类型对比",
        save_name="trajectory_comparison"
    )
    print()
    
    # 6. 多舵机同步轨迹
    print("生成多舵机同步轨迹图...")
    multi_traj = planner.generate_multi_servo_trajectory(
        starts=[0, 45, 90],
        ends=[180, 135, 0],
        num_points=num_points,
        traj_type=TrajectoryType.SMOOTH
    )
    visualizer.plot_multi_servo_trajectory(
        multi_traj,
        ["舵机1", "舵机2", "舵机3"],
        title="多舵机同步运动轨迹",
        save_name="multi_servo_sync"
    )
    
    print("\n=== 可视化测试完成 ===")
    print(f"所有图片已保存到 docs/images/ 目录")


if __name__ == "__main__":
    main()