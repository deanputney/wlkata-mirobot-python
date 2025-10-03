'''
机械臂工具位姿控制
插补算法: 门式插补(door interpolation.)
Robotic arm tool pose control
Interpolation algorithm: Door interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# 创建机械臂 / Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()
# 设置门式轨迹规划抬升高度 / Set door trajectory planning lift height
arm.set_door_lift_distance(50)

print("运动到目标点 A / Moving to target point A")
arm.set_tool_pose(200,  40, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("运动到目标点 B(门型插补) / Moving to target point B (door interpolation)")
arm.door_interpolation(200, -40, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

