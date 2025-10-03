'''
气泵控制
Air pump control
'''
from wlkata_mirobot import WlkataMirobot
import time

arm = WlkataMirobot()
arm.home()

# 气泵开启-吸气 / Air pump on - suction
arm.pump_suction()
# 等待5s / Wait 5s
time.sleep(5)

# 气泵关闭 / Air pump off
arm.pump_off()
# 等待5s / Wait 5s
time.sleep(2)

# 气泵开启-吹气 / Air pump on - blowing
arm.pump_blowing()
# 等待5s / Wait 5s
time.sleep(5)

# 气泵关闭 / Air pump off
arm.pump_off()
# 等待5s / Wait 5s
time.sleep(2)