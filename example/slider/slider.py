'''
机械臂滑台示例
Robotic arm slider example
'''
import time
from wlkata_mirobot import WlkataMirobot

print("实例化Mirobot机械臂实例 / Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# 机械臂本体与滑台是否同时Homing / Whether robotic arm body and slider home simultaneously
is_home_simultaneously = True
# 归零 / Homing
if is_home_simultaneously:
	print("本体跟滑台同时归零 / Body and slider homing simultaneously")
	arm.home(has_slider=True)
else:
	print("机械臂本体Homing / Robotic arm body homing")
	arm.home()
	print("滑台Homing / Slider homing")
	arm.home_slider()

print("延时2s / Delay 2s")
time.sleep(2)

print('设置滑台的位置 300mm, 速度 2000 mm/min / Set slider position to 300mm, speed 2000 mm/min')
arm.set_slider_posi(300, speed=2000)

print("延时2s / Delay 2s")
time.sleep(2)

print('设置滑台的位置 100mm / Set slider position to 100mm')
arm.set_slider_posi(100)

print('设置滑台的位置 相对移动 +50mm / Set slider position relative movement +50mm')
arm.set_slider_posi(50, is_relative=True)

# 更新机械臂的状态 / Update robotic arm status
arm.get_status()
print(f"当前的滑台的位置 / Current slider position: {arm.slider} mm")
