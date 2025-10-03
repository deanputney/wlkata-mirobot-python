'''
设置机械臂关节的角度, 单位°
Set robotic arm joint angles in degrees
'''
from wlkata_mirobot import WlkataMirobot
import time
arm = WlkataMirobot()
print("Homing")
arm.home()

# 设置单个关节的角度 / Set single joint angle
print("测试设置单个关节的角度 / Testing setting single joint angle")
arm.set_joint_angle({1:100.0})
print("动作执行完毕 / Action completed")
# 状态查询 / Status query
print(f"状态查询 / Status query: {arm.get_status()}")
# 打印关节1的角度 / Print joint 1 angle
print(f"关节1的角度 / Joint 1 angle: {arm.status.angle.a}")
# 停顿2s / Wait 2s
time.sleep(2)

# 设置多个关节的角度 / Set multiple joint angles
print("设置多个关节的角度 / Setting multiple joint angles")
target_angles = {1:90.0, 2:30.0, 3:-20.0, 4:10.0, 5:0.0, 6:90.0}
arm.set_joint_angle(target_angles)
print("动作执行完毕 / Action completed")
# 状态查询 / Status query
print(f"状态查询 / Status query: {arm.get_status()}")
# 打印关节1的角度 / Print joint 1 angle
print(f"关节1的角度 / Joint 1 angle: {arm.status.angle.a}")
# 停顿2s / Wait 2s
time.sleep(2)
