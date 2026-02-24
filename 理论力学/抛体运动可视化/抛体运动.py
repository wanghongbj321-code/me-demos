import numpy as np
import matplotlib.pyplot as plt
import os

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']  # Mac系统常用中文字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

def 运行仿真():
    # -----------------------------
    # 1. 物理参数设置
    # -----------------------------
    初速度_v0 = 20.0     # m/s
    发射角度_deg = 45.0  # 度
    重力加速度_g = 9.8   # m/s^2
    
    # 将角度转换为弧度
    发射角度_rad = np.radians(发射角度_deg)
    
    # -----------------------------
    # 2. 运动学计算
    # -----------------------------
    # 水平分速度 vx = v0 * cos(theta)
    # 垂直分速度 vy = v0 * sin(theta)
    vx = 初速度_v0 * np.cos(发射角度_rad)
    vy = 初速度_v0 * np.sin(发射角度_rad)
    
    # 计算飞行总时间 t_total = 2 * vy / g
    飞行时间 = 2 * vy / 重力加速度_g
    
    # 生成时间轴
    t = np.linspace(0, 飞行时间, 100)
    
    # 计算位置
    # x = vx * t
    # y = vy * t - 0.5 * g * t^2
    x = vx * t
    y = vy * t - 0.5 * 重力加速度_g * t**2
    
    # 计算最大高度和射程
    最大高度 = (vy**2) / (2 * 重力加速度_g)
    最大射程 = vx * 飞行时间
    
    print(f"仿真参数: 初速度={初速度_v0} m/s, 角度={发射角度_deg}°")
    print(f"计算结果: 飞行时间={飞行时间:.2f} s, 最大高度={最大高度:.2f} m, 最大射程={最大射程:.2f} m")
    
    # -----------------------------
    # 3. 画图展示
    # -----------------------------
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='抛体轨迹')
    
    # 标记关键点
    plt.plot([0, 最大射程], [0, 0], 'k-', linewidth=1) # 地面
    plt.plot(最大射程/2, 最大高度, 'ro', label='最高点')
    plt.plot(最大射程, 0, 'go', label='落地点')
    
    # 添加标注
    plt.text(最大射程/2, 最大高度 + 0.5, f'最高点: {最大高度:.1f}m', ha='center')
    plt.text(最大射程, 0.5, f'射程: {最大射程:.1f}m', ha='center')
    
    plt.title(f'抛体运动轨迹 (v0={初速度_v0}m/s, θ={发射角度_deg}°)')
    plt.xlabel('水平距离 (m)')
    plt.ylabel('垂直高度 (m)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.axis('equal') # 保证x,y轴比例一致，这样看到的轨迹才是真实的形状
    plt.ylim(bottom=-1) # 地面以下稍微留一点空隙
    
    # 保存图片
    图片路径 = '抛体轨迹.png'
    plt.savefig(图片路径)
    print(f"结果已保存为: {图片路径}")
    # plt.show() # 在某些环境如果不方便弹窗，可以注释掉这行

if __name__ == "__main__":
    运行仿真()
