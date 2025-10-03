'''
机械臂回归机械零点与状态查询
Robotic arm homing to mechanical zero point and status query
'''
from wlkata_mirobot import WlkataMirobot
import time

print("实例化Mirobot机械臂实例 / Instantiating Mirobot robotic arm instance")
debug = False # 调试模式 配置为True可以显示更多的日志信息 / Debug mode - set to True to display more log information
# 自动检索端口号 / Auto-detect port number
arm = WlkataMirobot(debug=debug)
# Ubuntu操作系统上， 指定设备名称 / On Ubuntu, specify device name
# arm = WlkataMirobot(debug=debug, portname="/dev/ttyUSB0")
# Windows操作系统上， 指定设备名称 / On Windows, specify device name
# arm = WlkataMirobot(debug=debug, portname="COM5")

# 机械臂Home 多轴并行 / Robotic arm home - multi-axis parallel
print("机械臂Homing开始 / Robotic arm homing started")
# 注: / Note:
# - 一般情况，在无第七轴的时候， 直接执行 arm.home() 即可, / Normally, when there is no 7th axis, simply execute arm.home()
# 参数has_slider默认为False。 / The has_slider parameter defaults to False.
# - 如有有滑台(第七轴), 将has_slider设置为True / If there is a slider (7th axis), set has_slider to True
arm.home()
# arm.home(has_slider=False)
# arm.home(has_slider=True)
print("机械臂Homing结束 / Robotic arm homing completed")

# 状态更新与查询 / Status update and query
print("更新机械臂状态 / Updating robotic arm status")
arm.get_status()
print(f"更新后的状态对象 / Updated status object: {arm.status}")
print(f"更新后的状态名称 / Updated status name: {arm.status.state}")