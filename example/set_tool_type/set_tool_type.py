'''
设置末端工具类型
Set end effector tool type
'''
import time
from wlkata_mirobot import WlkataMirobot, WlkataMirobotTool

print("实例化Mirobot机械臂实例 / Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# 机械臂Home 多轴并行 / Robotic arm home - multi-axis parallel
print("机械臂Homing开始 / Robotic arm homing started")
arm.home()
print("机械臂Homing结束 / Robotic arm homing completed")

# 注: 默认工具为无 / Note: Default tool is none
# 状态更新与查询 / Status update and query
print("更新机械臂状态 / Updating robotic arm status")
arm.get_status()
print(f"机械臂工具位姿 / Robotic arm tool pose: {arm.cartesian}")

# 更换工具-选择为吸头 / Change tool - select suction cup
arm.set_tool_type(WlkataMirobotTool.SUCTION_CUP)

# 状态更新与查询 / Status update and query
print("更新机械臂状态 / Updating robotic arm status")
arm.get_status()
print(f"机械臂工具位姿(气泵) / Robotic arm tool pose (air pump): {arm.cartesian}")
