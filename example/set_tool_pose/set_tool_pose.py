'''
机械臂工具位姿控制, 点控 point to point
Robotic arm tool pose control, point-to-point
'''
from wlkata_mirobot import WlkataMirobot
import time
# 创建机械臂 / Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("运动到目标点 A / Moving to target point A")
arm.set_tool_pose(200,  20, 230)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("运动到目标点 B / Moving to target point B")
arm.set_tool_pose(200,  20, 150)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("运动到目标点 C, 指定末端的姿态角 / Moving to target point C, specifying end effector orientation")
arm.set_tool_pose(150,  -20,  230, roll=30.0, pitch=0, yaw=45.0)
print(f"当前末端在机械臂坐标系下的位姿 / Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("机械臂回零 / Robotic arm returning to zero")
arm.go_to_zero()