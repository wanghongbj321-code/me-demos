import numpy as np
import matplotlib.pyplot as plt
import os

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def 运行演示():
    # -----------------------------
    # 1. 定义函数和它的导数
    # -----------------------------
    def 原函数_f(x):
        return x**2  # 这是一个抛物线 y = x^2
    
    def 导函数_df(x):
        return 2*x   # 导数是 y' = 2x (斜率)
        
    # -----------------------------
    # 2. 设置我们要观察的点
    # -----------------------------
    观察点_x0 = 1.0
    观察点_y0 = 原函数_f(观察点_x0)
    斜率_k = 导函数_df(观察点_x0)
    
    print(f"在点 x={观察点_x0} 处:")
    print(f"函数值 y = {观察点_y0}")
    print(f"导数值 (斜率) k = {斜率_k}")
    
    # -----------------------------
    # 3. 准备绘图数据
    # -----------------------------
    x = np.linspace(-2, 2, 100)
    y = 原函数_f(x)
    
    # 计算切线方程: y - y0 = k(x - x0) => y = k(x - x0) + y0
    切线_x = np.linspace(观察点_x0 - 1, 观察点_x0 + 1, 100)
    切线_y = 斜率_k * (切线_x - 观察点_x0) + 观察点_y0
    
    # -----------------------------
    # 4. 画图
    # -----------------------------
    plt.figure(figsize=(8, 6))
    
    # 画原函数曲线
    plt.plot(x, y, 'b-', linewidth=2, label='原函数 y=x²')
    
    # 画切线
    plt.plot(切线_x, 切线_y, 'r--', linewidth=2, label=f'切线 (斜率={斜率_k})')
    
    # 标记切点
    plt.plot(观察点_x0, 观察点_y0, 'ko', markersize=8, label='切点')
    
    # 添加辅助线
    plt.plot([观察点_x0, 观察点_x0], [0, 观察点_y0], 'k:', alpha=0.5)
    plt.plot([-2, 2], [0, 0], 'k-', linewidth=0.5) # x轴
    plt.plot([0, 0], [-1, 5], 'k-', linewidth=0.5) # y轴

    plt.title(f'导数的几何意义: 切线斜率 (x={观察点_x0})')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.ylim(-1, 5)
    
    # 保存图片
    图片路径 = '切线演示.png'
    plt.savefig(图片路径)
    print(f"结果已保存为: {图片路径}")

if __name__ == "__main__":
    运行演示()
