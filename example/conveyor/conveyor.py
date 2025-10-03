'''
机械臂传送带示例
Robotic arm conveyor example
'''
import time
from wlkata_mirobot import WlkataMirobot

print("实例化Mirobot机械臂实例 / Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# 机械臂本体与滑台是否同时Homing / Whether robotic arm body and slider home simultaneously
is_home_simultaneously = True

# 注: 机械臂不需要Homing / Note: Robotic arm does not need homing
print("机械臂本体Homing / Robotic arm body homing")
arm.home()

# 设置传动带的运动范围 / Set conveyor belt motion range
arm.set_conveyor_range(-30000, 30000)
print("延时2s / Delay 2s")
time.sleep(2)

print('设置传送带的位置 1000mm / Set conveyor position to 1000mm')
arm.set_conveyor_posi(1000)

print("延时2s / Delay 2s")
time.sleep(2)

print('设置传送带的位置 -3000mm / Set conveyor position to -3000mm')
arm.set_conveyor_posi(-3000)

print("延时2s / Delay 2s")
time.sleep(2)

print('设置传送带的位置 相对移动 -1000mm / Set conveyor position relative movement -1000mm')
arm.set_conveyor_posi(-1000, is_relative=True)

# 更新机械臂的状态 / Update robotic arm status
arm.get_status()
print(f"当前的传送带的的位置 / Current conveyor position: {arm.conveyor} mm")
