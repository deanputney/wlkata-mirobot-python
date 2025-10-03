'''
获取机械臂的状态
Get robotic arm status
'''
from wlkata_mirobot import WlkataMirobot
# 创建机械臂对象 / Create robotic arm object
arm = WlkataMirobot()
# 机械臂回归零点 / Robotic arm home to zero point
arm.home()
# 打印机械臂当前的状态 / Print current robotic arm status
print("获取机械臂的状态 / Get robotic arm status ?")
print(arm.get_status())