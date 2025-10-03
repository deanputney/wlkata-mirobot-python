'''
机械臂爪相关API测试
Robotic arm gripper API test
'''
from wlkata_mirobot import WlkataMirobot
import time

arm = WlkataMirobot()
arm.home()

# 设置爪子的间距 / Set gripper spacing
spacing_mm = 20.0
arm.set_gripper_spacing(spacing_mm)
time.sleep(2)
# 爪子张开 / Open gripper
arm.gripper_open()
time.sleep(2)
# 爪子闭合 / Close gripper
arm.gripper_close()
time.sleep(2)