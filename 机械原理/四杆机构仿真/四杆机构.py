import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def 计算四杆机构位置(theta2, L1, L2, L3, L4):
    """
    计算四杆机构的连接点坐标
    L1: 机架长度 (固定)
    L2: 曲柄长度 (驱动)
    L3: 连杆长度
    L4: 摇杆长度
    theta2: 曲柄角度 (弧度)
    """
    # A点 (曲柄转轴，原点)
    Ax, Ay = 0, 0
    
    # D点 (摇杆转轴，机架另一端)
    Dx, Dy = L1, 0
    
    # B点 (曲柄末端)
    Bx = L2 * np.cos(theta2)
    By = L2 * np.sin(theta2)
    
    # C点 (连杆与摇杆连接点)
    # 这是一个几何问题：已知B点坐标，BC长度为L3，CD长度为L4，求C点坐标
    # 这相当于求两个圆的交点：
    # (x - Bx)^2 + (y - By)^2 = L3^2
    # (x - Dx)^2 + (y - Dy)^2 = L4^2
    
    # 为了简化计算，我们可以使用向量法或者解析几何法
    # 这里使用解析几何法求解
    BD_dist_sq = (Bx - Dx)**2 + (By - Dy)**2
    BD_dist = np.sqrt(BD_dist_sq)
    
    # 如果无法构成三角形 (机构卡死或不可达)
    if BD_dist > L3 + L4 or BD_dist < abs(L3 - L4):
        return None, None, None, None # 无解
    
    # 余弦定理求角 BDC (C点相对于BD连线的角度)
    # L3^2 = BD^2 + L4^2 - 2 * BD * L4 * cos(alpha)
    cos_alpha = (BD_dist_sq + L4**2 - L3**2) / (2 * BD_dist * L4)
    alpha = np.arccos(cos_alpha)
    
    # BD连线与水平线的夹角 beta
    beta = np.arctan2(By - Dy, Bx - Dx)
    
    # C点坐标 (通常取其中一个解，这里取上方解)
    # theta4 = beta + alpha (或者 beta - alpha)
    theta4 = beta - alpha # 对应一种装配模式
    
    Cx = Dx + L4 * np.cos(theta4)
    Cy = Dy + L4 * np.sin(theta4)
    
    return Ax, Ay, Bx, By, Cx, Cy, Dx, Dy

def 运行仿真():
    # -----------------------------
    # 1. 机构参数 (单位: mm)
    # -----------------------------
    L1 = 400.0 # 机架
    L2 = 150.0 # 曲柄 (最短杆)
    L3 = 350.0 # 连杆
    L4 = 300.0 # 摇杆
    
    # 检查 Grashof 条件 (最短杆 + 最长杆 <= 其余两杆之和)
    lengths = [L1, L2, L3, L4]
    shortest = min(lengths)
    longest = max(lengths)
    sum_others = sum(lengths) - shortest - longest
    
    print(f"参数: L1={L1}, L2={L2}, L3={L3}, L4={L4}")
    if shortest + longest <= sum_others:
        print("✅ 满足 Grashof 条件：这是一个曲柄摇杆机构 (曲柄可以转360度)")
    else:
        print("❌ 不满足 Grashof 条件：这是一个双摇杆机构 (曲柄不能转360度)")

    # -----------------------------
    # 2. 生成动画
    # -----------------------------
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_xlim(-200, 600)
    ax.set_ylim(-300, 400)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.set_title("四杆机构运动仿真")
    
    # 初始化绘图元素
    line_AB, = ax.plot([], [], 'r-o', linewidth=3, markersize=8, label='曲柄')
    line_BC, = ax.plot([], [], 'g-o', linewidth=3, markersize=8, label='连杆')
    line_CD, = ax.plot([], [], 'b-o', linewidth=3, markersize=8, label='摇杆')
    line_AD, = ax.plot([], [], 'k--', linewidth=2, label='机架') # 固定不动的机架
    trace_C, = ax.plot([], [], 'c:', linewidth=1, label='C点轨迹') # 记录C点轨迹
    
    C_history_x = []
    C_history_y = []
    
    def init():
        line_AB.set_data([], [])
        line_BC.set_data([], [])
        line_CD.set_data([], [])
        line_AD.set_data([], [])
        trace_C.set_data([], [])
        return line_AB, line_BC, line_CD, line_AD, trace_C
    
    def update(frame):
        theta2 = np.radians(frame) # 角度转弧度
        Ax, Ay, Bx, By, Cx, Cy, Dx, Dy = 计算四杆机构位置(theta2, L1, L2, L3, L4)
        
        if Ax is None: # 如果解算失败
            return line_AB, line_BC, line_CD, line_AD, trace_C
            
        # 更新各杆位置
        line_AB.set_data([Ax, Bx], [Ay, By])
        line_BC.set_data([Bx, Cx], [By, Cy])
        line_CD.set_data([Cx, Dx], [Cy, Dy])
        line_AD.set_data([Ax, Dx], [Ay, Dy])
        
        # 更新轨迹
        C_history_x.append(Cx)
        C_history_y.append(Cy)
        # 只保留最近100个点，避免太长
        if len(C_history_x) > 360: 
            C_history_x.pop(0)
            C_history_y.pop(0)
        trace_C.set_data(C_history_x, C_history_y)
        
        return line_AB, line_BC, line_CD, line_AD, trace_C

    # 创建动画 (从0度转到360度)
    ani = FuncAnimation(fig, update, frames=np.arange(0, 360, 2),
                        init_func=init, blit=True, interval=20)
    
    ax.legend(loc='upper right')
    
    # 保存为GIF (如果环境支持)
    try:
        gif_path = '四杆机构.gif'
        # 需要安装imagemagick或者ffmpeg，如果失败会报错
        # 为了演示简单，这里只保存最后一帧的静态图
        print("正在计算...")
        # ani.save(gif_path, writer='pillow', fps=30) 
        # print(f"动画已保存为: {gif_path}")
    except Exception as e:
        print(f"无法保存动画: {e}")

    # 保存一张静态截图作为示例
    update(45) # 计算45度时的位置
    plt.savefig('四杆机构_截图.png')
    print("静态截图已保存为: 四杆机构_截图.png")
    
    # plt.show()

if __name__ == "__main__":
    运行仿真()
