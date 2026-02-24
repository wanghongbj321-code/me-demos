# AI Coding for Mechanical Engineering Education

本项目旨在演示如何利用 AI 编程辅助工具（如 Trae/Copilot 等）帮助机械工程（ME）本科生更好地学习专业课程。

通过 Python 等编程语言，结合 AI 的代码生成与解释能力，我们可以将抽象的数学公式和物理概念转化为直观的模拟和可视化结果。

## 涵盖课程方向 (Planned Modules)

1.  **材料力学 (Mechanics of Materials)**
    - 梁的挠度与应力分析 (Beam Deflection & Stress Analysis)
    - 莫尔圆绘制 (Mohr's Circle)
2.  **自动控制原理 (Control Systems)**
    - PID 控制器仿真 (PID Controller Simulation)
    - 频率响应分析 (Bode Plots)
3.  **热力学与流体力学 (Thermodynamics & Fluid Mechanics)**
    - 理想气体循环可视化 (Ideal Gas Cycles)
    - 简单流体管道流动计算 (Pipe Flow)
4.  **机械原理 (Theory of Machines)**
    - 连杆机构运动分析 (Linkage Kinematics)
    - 齿轮参数计算 (Gear Calculations)

## 如何获取代码 (How to Download)

### 方法 1：直接下载 (Download ZIP)
如果你不熟悉 Git 命令行，可以直接下载压缩包：
1.  点击页面右上角的绿色 **<> Code** 按钮。
2.  选择 **Download ZIP**。
3.  解压下载的文件即可。

### 方法 2：使用 Git 克隆 (Git Clone)
如果你熟悉 Git，推荐使用命令行克隆，方便后续更新：
```bash
git clone https://github.com/wanghongbj321-code/me-demos.git
cd me-demos
```

## 环境配置

本项目主要使用 Python 进行科学计算与绘图。

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 演示示例 (Demos)

### 1. 梁的挠度分析 (Beam Deflection)
计算并绘制简支梁在点载荷作用下的剪力图、弯矩图和挠度曲线。

```bash
python3 mechanics_of_materials/beam_deflection.py
```
- **输出**: `mechanics_of_materials/beam_analysis.png`

### 2. PID 控制器仿真 (PID Control)
模拟质量-弹簧-阻尼系统在 PID 控制下的阶跃响应。

```bash
python3 control_systems/pid_simulation.py
```
- **输出**: `control_systems/pid_response.png`
