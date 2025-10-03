'''
设置机械臂末端的移动速度
Set robotic arm end effector movement speed
'''
from wlkata_mirobot import WlkataMirobot
import time
# 创建机械臂 / Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("设置速度为 2000 mm/min, 移动到A点 / Set speed to 2000 mm/min, move to point A")
arm.set_speed(2000)
arm.set_tool_pose(100,  100, 230)
time.sleep(1)

print("设置速度为 3000 mm/min, 移动到B点 / Set speed to 3000 mm/min, move to point B")
arm.set_speed(3000)
arm.set_tool_pose(100,  -100, 230)
time.sleep(1)
