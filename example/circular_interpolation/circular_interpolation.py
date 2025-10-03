'''
机械臂工具位姿控制
插补算法: 圆弧插补(circular interpolation.)
Robotic arm tool pose control
Interpolation algorithm: Circular interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# 创建机械臂 / Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("运动到目标点 A / Moving to target point A")
arm.set_tool_pose(200,  40, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("运动到目标点 B(圆弧插补) / Moving to target point B (circular interpolation)")
ex, ey = (0, -80) 	# 末端目标坐标, 单位mm(相对于当前点) / End effector target coordinates in mm (relative to current point)
radius = 100		# 半径, 单位mm / Radius in mm
is_cw = False		# 运动方向 True: 顺时针, False: 逆时针 / Motion direction True: clockwise, False: counterclockwise
arm.circular_interpolation(ex, ey, radius, is_cw=is_cw)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

