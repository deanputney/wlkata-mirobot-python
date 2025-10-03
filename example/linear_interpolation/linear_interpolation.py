'''
机械臂工具位姿控制
插补算法: 直线插补(linear_interpolation.)
Robotic arm tool pose control
Interpolation algorithm: Linear interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# 创建机械臂 / Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("运动到目标点 A / Moving to target point A")
arm.linear_interpolation(200,  50, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("运动到目标点 B / Moving to target point B")
arm.linear_interpolation(200,  -50, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)
