# WLKATA MIROBOT Python SDK User Manual



## Version History

| Version | Update Date | Change Log                          | Author           |
| ------- | ----------- | ----------------------------------- | ---------------- |
| 1.0     | 2021-10-09  | Document initialization             | Xing Shunkai (Akai) |
| 1.1     | 2021-11-17  | Added conveyor belt adaptation      | Xing Shunkai (Akai) |
| 1.2     | 2022-04-02  | Modified some examples and code     | Xing Shunkai (Akai) |



 ## Table of Contents

[toc]

## Mirobot Coordinate System Definition



![image-20211009074918548](image/Mirobot机械臂SDK使用教程(Python)/image-20211009074918548.png)

The Mirobot 6-DOF robotic arm joint (axis) definitions are shown in the left diagram, with joint angles measured in degrees (°). Additionally, the slider/conveyor belt is considered the 7th axis, with position measured in mm.

The robotic arm's base coordinate system is shown in the right diagram.



![image-20211009075621515](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075621515.png)

Tool coordinate system definition: By default, the center point of the bottom surface of the 6th joint end flange is the tool coordinate origin. If other tools are installed, you can select a point on the tool as a reference point and set its XYZ offset relative to the flange center. In Cartesian coordinate mode, the end effector pose controlled will be the pose of this point.



Robotic arm end effector workspace:

![image-20211009075848819](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075848819.png)

## Installing Mirobot Python SDK

The Mirobot Python SDK code repository is called `wlkata-mirobot-python`

[Github Repository](https://github.com/mushroom-x/wlkata-mirobot-python)

**Windows** operating system, install Mirobot Python SDK via pip3:

```bash
pip install wlkata-mirobot-python
```

**Ubuntu** operating system, install Mirobot Python SDK via pip3:

```bash
sudo pip3 install wlkata-mirobot-python
```



## Creating a Robotic Arm Object

Import dependencies:

```python
from wlkata_mirobot import WlkataMirobot
```

Create robotic arm object:

```python
arm = WlkataMirobot()
```

By default, it uses automatic device discovery mode, scanning serial port devices and attempting communication. If robotic arm status information is received, a connection is established.

If you want to manually specify the Mirobot device number, you can pass the port name `portname`:

On Windows platform, the port name format is `COM` + `number`, example:

```python
# - Windows: COM + ID, exp: 'COM3'
arm = WlkataMirobot(portname='COM3')
```

On Linux platform, the port name format is `/dev/ttyUSB` + `number`, example:

```python
arm = WlkataMirobot(portname='/dev/ttyUSB0')
```

In this document, `arm` refers to the Mirobot object.

## Robotic Arm Homing

When the robotic arm is powered on, or when a serial connection is first established, each axis is in a locked state. You must perform the homing action to unlock the axes before executing any movements.

### API-`home` - Simultaneous Homing

Home the robotic arm body or robotic arm body + slider simultaneously.

**Function Prototype**

```python
def home(self, has_slider=False):
```

**Input Parameters**

* `has_slider` : `bool`  Whether there is a slider rail

**Usage Example**

The default value is `False`, meaning only the robotic arm body is present. Simply execute:

```python
arm.home()
```

If there is a slider, set the `has_slider` parameter to `True`:

```python
arm.home(has_slider=True)
```

### API-`home_1axis` - Single Axis Homing

Home a single axis.

**Function Prototype**

```python
def home_1axis(self, axis_id):
```

**Input Parameters**

* `axis_id`:`int` Axis number

  Range: $[1, 7]$

**Usage Example**

```python
# Home joint 1
arm.home_1axis(1)
```



### API-`home_slider` - Slider Homing

Home the slider independently.

**Function Prototype**

```python
def home_slider(self)
```

**Usage Example**

```python
arm.home_slider()
```



### Example Script - Robotic Arm Homing

```python
'''
Robotic arm homing to mechanical zero point and status query
'''
from wlkata_mirobot import WlkataMirobot
import time

print("Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# Robotic arm home - multi-axis parallel
print("Robotic arm homing started")
# Note:
# - Normally, when there is no 7th axis, simply execute arm.home()
# The has_slider parameter defaults to False.
# - If there is a slider (7th axis), set has_slider to True
arm.home()
# arm.home(has_slider=False)
# arm.home(has_slider=True)
print("Robotic arm homing completed")

# Status update and query
print("Updating robotic arm status")
arm.get_status()
print(f"Updated status object: {arm.status}")
print(f"Updated status name: {arm.status.state}")
```



## Limits

When the robotic arm motion triggers a soft limit, the robotic arm stops moving. Movement in the opposite direction can release the limit.
When the robotic arm triggers a hard limit, the robotic arm locks. The robotic arm must be restarted.



### API-`set_hard_limit` - Set Hard Limit

Set whether to enable hard limit for limit switches.

**Function Prototype**

```python
def set_hard_limit(self, enable):
```

**Input Parameters**

* `enable` : `bool` Enable
  * `True` : Enable hard limit
  * `False`: Disable hard limit

**Usage Example**

```python
arm.set_hard_limit(True)
```



### API-`set_soft_limit` - Set Soft Limit

Set whether to enable soft limit.

**Function Prototype**

```python
def set_soft_limit(self, enable)
```

**Input Parameters**

* `enable` : `bool` Enable
  * `True` : Enable soft limit
  * `False`: Disable soft limit

**Usage Example**

```python
arm.set_soft_limit(True)
```



## Unlock All Axes

### API-`unlock_all_axis` - Unlock All Axes

Release the locked state of all axes. Use this API with caution.

**Function Prototype**

```python
def unlock_all_axis(self)
```

**Usage Example**

```python
arm.unlock_all_axis()
```



## Set Default Motion Speed



### API-`set_speed` - Set Default Motion Speed

**Function Prototype**

```python
def set_speed(self, speed):
```

**Input Parameters**

* `speed` : `float`  Movement speed in mm/min

  Range: $(0, 3000]$,  default speed is $2000$

**Usage Example**

```python
arm.set_speed(2000)
```



## Robotic Arm Go To Zero

### API-`go_to_zero` - Go To Zero

Control the robotic arm axes to enter the nominal zero point.

**Function Prototype**

```python
def go_to_zero(self):
```

**Usage Example**

```python
arm.go_to_zero()
```



## Set Joint Angle

Set joint angle.

### API-`set_joint_angle`

**Function Prototype**

```python
def set_joint_angle(self, joint_angles, is_relative=False, speed=None, wait_ok=None):
```

**Input Parameters**

* `joint_angles` : `dict` Target joint angle dictionary

  Key is the joint ID number, range: $[1, 7]$

  For joints 1 to 6, value is angle (in degrees °); for the 7th axis, unit is mm

   Example: `{1:45.0, 2:-30.0}`

* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
target_angles = {1:90.0, 2:30.0, 3:-20.0, 4:10.0, 5:0.0, 6:90.0}
arm.set_joint_angle(target_angles)
```



### Example Script - Set Robotic Arm Joint Angle

`set_joint_angle.py`

```python
'''
Set robotic arm joint angles in degrees
'''
from wlkata_mirobot import WlkataMirobot
import time
arm = WlkataMirobot()
arm.home()

# Set single joint angle
print("Testing setting single joint angle")
arm.set_joint_angle({1:100.0})
print("Action completed")
# Status query
print(f"Status query: {arm.get_status()}")
# Wait 2s
time.sleep(2)

# Set multiple joint angles
print("Setting multiple joint angles")
target_angles = {1:90.0, 2:30.0, 3:-20.0, 4:10.0, 5:0.0, 6:90.0}
arm.set_joint_angle(target_angles)
print("Action completed")
# Status query
print(f"Status query: {arm.get_status()}")
# Wait 2s
time.sleep(2)

```



## Slider Control



### API-`set_slider_posi` - Set Slider Position

**Function Prototype**

```python
def set_slider_posi(self, d, speed=None, is_relative=False, wait_ok=True):
```

**Input Parameters**

* `d` : `float` Slider position in mm
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
print('Set slider position to 300mm, speed 2000 mm/min')
arm.set_slider_posi(300, speed=2000)
```



### Example Script - Slider Position Control

`slider.py`

```python
'''
Slider control example
'''
import time
from wlkata_mirobot import WlkataMirobot

print("Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# Whether robotic arm body and slider home simultaneously
is_home_simultaneously = True
# Homing
if is_home_simultaneously:
	print("Body and slider homing simultaneously")
	arm.home(has_slider=True)
else:
	print("Robotic arm body homing")
	arm.home()
	print("Slider homing")
	arm.home_slider()

print("Delay 2s")
time.sleep(2)

print('Set slider position to 300mm, speed 2000 mm/min')
arm.set_slider_posi(300, speed=2000)

print("Delay 2s")
time.sleep(2)

print('Set slider position to 100mm')
arm.set_slider_posi(100)

print('Set slider position relative movement +50mm')
arm.set_slider_posi(50, is_relative=True)

# Update robotic arm status
arm.get_status()
print(f"Current slider position: {arm.slider} mm")

```

## Conveyor Control

### API - `set_conveyor_range` - Set Conveyor Range

**Function Prototype**

```python
def set_conveyor_range(self, d_min=-30000, d_max=30000):
```



**Input Parameters**

* `d_min` : `float` Conveyor minimum position in mm

  Minimum value cannot be less than `-30000`

* `d_max` : `float` Conveyor maximum position in mm

  Maximum value cannot exceed `30000`

**Usage Example**

```python
# Set conveyor belt motion range
arm.set_conveyor_range(-30000, 30000)
```



### API-`set_conveyor_posi` - Set Conveyor Position

**Function Prototype**

```python
def set_conveyor_posi(self, d, speed=None, is_relative=False, wait_ok=True):
```

**Input Parameters**

* `d` : `float` Conveyor position in mm
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
print('Set conveyor position to 1000mm')
arm.set_conveyor_posi(1000)
```



### Example Script - Conveyor Control

`conveyor.py`

```python
'''
Robotic arm conveyor example
'''
import time
from wlkata_mirobot import WlkataMirobot

print("Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# Whether robotic arm body and slider home simultaneously
is_home_simultaneously = True

# Note: Robotic arm does not need homing
print("Robotic arm body homing")
arm.home()

# Set conveyor belt motion range
arm.set_conveyor_range(-30000, 30000)
print("Delay 2s")
time.sleep(2)

print('Set conveyor position to 1000mm')
arm.set_conveyor_posi(1000)

print("Delay 2s")
time.sleep(2)

print('Set conveyor position to -3000mm')
arm.set_conveyor_posi(-3000)

print("Delay 2s")
time.sleep(2)

print('Set conveyor position relative movement -1000mm')
arm.set_conveyor_posi(-1000, is_relative=True)

# Update robotic arm status
arm.get_status()
print(f"Current conveyor position: {arm.conveyor} mm")

```









## Tool - Select End Effector Tool

### API-`WlkataMirobotTool` - End Effector Tool

In the library file, the `WlkataMirobotTool` class defines the Mirobot robotic arm end effector tool types, inheriting from the `Enum` class.

```python
class WlkataMirobotTool(Enum):
	NO_TOOL = 0         # No tool
	SUCTION_CUP = 1     # Air pump suction cup
	GRIPPER = 2         # Servo gripper
	FLEXIBLE_CLAW = 3   # Three-finger flexible gripper
```

When using, you need to import this class:

```python
from wlkata_mirobot import WlkataMirobotTool
```

**Usage Example**

```python
# Suction cup tool
WlkataMirobotTool.SUCTION_CUP
```



### API-`set_tool_type` - Select End Effector Tool

**Function Prototype**

```python
def set_tool_type(self, tool, wait_ok=True):
```

**Input Parameters**

* `tool` : `WlkataMirobotTool` End effector tool object
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
# Change tool - select suction cup
arm.set_tool_type(WlkataMirobotTool.SUCTION_CUP)
```

### Example Script - Set End Effector Tool Type

`set_tool_type.py`

```python
'''
Set end effector tool type
'''
import time
from wlkata_mirobot import WlkataMirobot, WlkataMirobotTool

print("Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# Robotic arm home - multi-axis parallel
print("Robotic arm homing started")
arm.home()
print("Robotic arm homing completed")

# Note: Default tool is none
# Status update and query
print("Updating robotic arm status")
arm.get_status()
print(f"Robotic arm tool pose: {arm.cartesian}")

# Change tool - select suction cup
arm.set_tool_type(WlkataMirobotTool.SUCTION_CUP)

# Status update and query
print("Updating robotic arm status")
arm.get_status()
print(f"Robotic arm tool pose (air pump): {arm.cartesian}")

```



## Tool - Set Tool Offset

### API-`set_tool_offset` - Set Tool Offset

**Function Prototype**

```python
def set_tool_offset(self, offset_x, offset_y, offset_z, wait_ok=True):
```

**Input Parameters**

The offset definition is based on the wrist joint coordinate system origin.

* `offset_x` : `float`  X-axis offset in mm
* `offset_y` : `float`  Y-axis offset in mm
* `offset_z` : `float`  Z-axis offset in mm
* `wait_ok`:  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
# Offset definition in mm
offset_x = 0
offset_y = 0
offset_z = -20.0
arm.set_tool_offset(offset_x, offset_y, offset_z)
```



### Example Script - Set Tool Offset

`set_tool_offset.py`

```python
'''
Manually set tool coordinate system offset, suitable for custom end effectors.
Note: For standard end effector tools, it is recommended to use the API `set_tool_type`.
'''
import time
from wlkata_mirobot import WlkataMirobot, WlkataMirobotTool

print("Instantiating Mirobot robotic arm instance")
arm = WlkataMirobot()

# Robotic arm home - multi-axis parallel
print("Robotic arm homing started")
arm.home()
print("Robotic arm homing completed")

# Note: Default tool is none
# Status update and query
print("Updating robotic arm status")
arm.get_status()
print(f"Robotic arm tool pose: {arm.cartesian}")

# Offset definition in mm
offset_x = 0
offset_y = 0
offset_z = -20.0
print(f'Manually setting tool coordinate system offset ({offset_x}, {offset_y}, {offset_z}) ')
arm.set_tool_offset(offset_x, offset_y, offset_z)

# Status update and query
print("Updating robotic arm status")
arm.get_status()
print(f"Robotic arm tool pose (air pump): {arm.cartesian}")

```



## Tool - Air Pump

### API-`pump_suction` - Air Pump Suction

Air pump suction. If the end effector is a flexible gripper, air pump suction represents gripper opening.

**Function Prototype**

```python
def pump_suction(self):
```

**Usage Example**

```python
arm.pump_suction()
```



### API-`pump_blowing` - Air Pump Blowing

Air pump blowing. If the end effector is a flexible gripper, air pump blowing represents gripper closing.

**Function Prototype**

```python
def pump_blowing(self):
```

**Usage Example**

```python
arm.pump_blowing()
```



### API-`pump_off` - Air Pump Off

Air pump off. If the end effector is a flexible gripper, air pump off represents gripper relaxing.

**Function Prototype**

```python
def pump_off(self):
```

**Usage Example**

```python
arm.pump_off()
```

### Example Script - Air Pump Control

`air_pump.py`

```python
'''
Air pump control
'''
from wlkata_mirobot import WlkataMirobot
import time

arm = WlkataMirobot()
arm.home()

# Air pump on - suction
arm.pump_suction()
# Wait 5s
time.sleep(5)

# Air pump off
arm.pump_off()
# Wait 5s
time.sleep(2)

# Air pump on - blowing
arm.pump_blowing()
# Wait 5s
time.sleep(5)

# Air pump off
arm.pump_off()
# Wait 5s
time.sleep(2)
```





## Tool - Servo Gripper

### API-`gripper_open` - Open Gripper

Open gripper. The gripper spacing is at maximum.

**Function Prototype**

```python
def gripper_open(self):
```

**Usage Example**

```python
arm.gripper_open()
```



### API-`gripper_close` - Close Gripper

Close gripper. The gripper spacing is at minimum.

**Function Prototype**

```python
def gripper_close(self):
```

**Usage Example**

```python
arm.gripper_close()
```



### API-`set_gripper_spacing` - Set Gripper Spacing

Note that the gripper does not have adaptive grasping functionality. Therefore, directly calling `gripper_close` to grasp a specific object may damage the servo.

A more reasonable approach is to use the *set gripper spacing* API function to automatically adjust the gripper spacing according to the target object to be grasped.

**Function Prototype**

```python
def set_gripper_spacing(self, spacing_mm):
```

**Input Parameters**

* `spacing_mm` : `float` Gripper spacing in mm

**Usage Example**

```python
# Set gripper spacing
spacing_mm = 20.0
arm.set_gripper_spacing(spacing_mm)
```



### Example Script - Robotic Arm Gripper API Test

`gripper.py`

```python
'''
Robotic arm gripper API test
'''
from wlkata_mirobot import WlkataMirobot
import time

arm = WlkataMirobot()
arm.home()

# Set gripper spacing
spacing_mm = 20.0
arm.set_gripper_spacing(spacing_mm)
time.sleep(2)
# Open gripper
arm.gripper_open()
time.sleep(2)
# Close gripper
arm.gripper_close()
time.sleep(2)
```



## Robotic Arm Status Information

### API-`get_status` - Get and Update Robotic Arm Status

Update the current robotic arm status. Remember to execute this function before accessing properties related to the current robotic arm state.

**Function Prototype**

```python
def get_status(self, disable_debug=False):
```

**Usage Example**

```bash
arm.get_status()
```



### Robotic Arm Status

Get the string description of the current robotic arm status.

```bash
arm.status.state
```

* `"Alarm"` :  Alarm state, self-locked state
* `"Home"` : Homing in progress
* `"Idle"` : Robotic arm idle
* `"Busy"`:  Robotic arm in motion



### Joint Angles

Get the angle of each joint of the robotic arm:

```bash
# Joint 1 angle in degrees
arm.angle.joint1
# Joint 2 angle in degrees
arm.angle.joint2
# Joint 3 angle in degrees
arm.angle.joint3
# Joint 4 angle in degrees
arm.angle.joint4
# Joint 5 angle in degrees
arm.angle.joint5
# Joint 6 angle in degrees
arm.angle.joint6
# Slider position in mm
arm.slider
```

### Tool Pose

Get the tool pose (6DoF) in the robotic arm base coordinate system:

```python
# Tool X-axis coordinate in robotic arm coordinate system
arm.pose.x
# Tool Y-axis coordinate in robotic arm coordinate system
arm.pose.y
# Tool Z-axis coordinate in robotic arm coordinate system
arm.pose.z
# Tool orientation roll angle in degrees
arm.pose.roll
# Tool orientation pitch angle in degrees
arm.pose.pitch
# Tool orientation yaw angle in degrees
arm.pose.yaw
```

### Air Pump Status

```python
# Solenoid valve PWM value
arm.valve_pwm
# Air pump PWM
arm.pump_pwm
# Gripper PWM
arm.gripper_pwm
```

### Motion Mode

```python
# Get robotic arm motion mode
# Boolean value representing whether current motion mode is relative or absolute
arm.motion_mode
```



### Example Script - Get Robotic Arm Status

`get_status.py`

```python
'''
Get robotic arm status
'''
from wlkata_mirobot import WlkataMirobot
# Create robotic arm object
arm = WlkataMirobot()
# Robotic arm home to zero point
arm.home()
# Print current robotic arm status
print("Get robotic arm status ?")
print(arm.get_status())
```



## Tool - End Effector Pose

### API-`set_tool_pose`

Set the robotic arm tool pose in the robotic arm base coordinate system.

**Function Prototype**

```python
def set_tool_pose(self, x=None, y=None, z=None, roll=0.0, pitch=0.0, yaw=0.0, \
                  mode='p2p', speed=None, is_relative=False, wait_ok=True):
```

**Input Parameters**

* `x` : `float` Tool x coordinate
* `y` : `float` Tool y coordinate
* `z` : `float` Tool z coordinate
* `roll ` : `float` Tool roll angle
* `pitch` : `float` Tool pitch angle
* `yaw` :  `float` Tool yaw angle
* `mode` : `str` Motion mode
  - `'p2p'` Point-to-point fast motion
  - `'linear'` : Linear interpolation
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

Set tool coordinates:

```python
arm.set_tool_pose(200,  20, 230)
```

Set tool coordinates + Euler angles:

```python
arm.set_tool_pose(150,  -20,  230, roll=30.0, pitch=0, yaw=45.0)
```

Set tool coordinates (relative movement):

```python
arm.set_tool_pose(5,  0, 10, is_relative=True)
```



### Example Script - Robotic Arm Tool Pose Control

`set_tool_pose.py`

```python
'''
Robotic arm tool pose control, point-to-point
'''
from wlkata_mirobot import WlkataMirobot
import time
# Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("Moving to target point A")
arm.set_tool_pose(200,  20, 230)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("Moving to target point B")
arm.set_tool_pose(200,  20, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("Moving to target point C, specifying end effector orientation")
arm.set_tool_pose(150,  -20,  230, roll=30.0, pitch=0, yaw=45.0)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("Robotic arm returning to zero")
arm.go_to_zero()
```





## Trajectory Planning - Point-to-Point (P2P)

![image-20211009075253997](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075253997.png)

### API-`p2p_interpolation`

Trajectory planning, fast motion mode. Does not care about intermediate trajectory.

**Function Prototype**

```python
def p2p_interpolation(self, x=None, y=None, z=None, a=None, b=None, c=None, \
                      speed=None, is_relative=False, wait_ok=None):
```

**Input Parameters**

* `x` : `float` Tool x coordinate
* `y` : `float` Tool y coordinate
* `z` : `float` Tool z coordinate
* `a ` : `float` Tool roll angle
* `b` : `float` Tool pitch angle
* `c` :  `float` Tool yaw angle
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
arm.p2p_interpolation(100,  100, 150)
```



```python
x, y, z = 100,  -100, 150
roll, pitch, yaw = 30.0, 0, 45.0
arm.p2p_interpolation(x, y, z, roll, pitch, yaw)
```



### Example Script - Point-to-Point Fast Movement

`p2p_interpolation.py`

```python
'''
Robotic arm tool pose control
Interpolation algorithm: Point-to-point fast movement (p2p point-to-point)
'''
from wlkata_mirobot import WlkataMirobot
import time
# Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("Moving to target point A")
arm.p2p_interpolation(100,  100, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("Moving to target point B")
x, y, z = 100,  -100, 150
roll, pitch, yaw = 30.0, 0, 45.0
arm.p2p_interpolation(x, y, z, roll, pitch, yaw)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)
```



## Trajectory Planning - Linear Interpolation

Linear interpolation motion (end effector motion trajectory is a straight line).



![image-20211009075319398](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075319398.png)

When using, note that the robotic arm's workspace is annular. When a trajectory exceeds the workspace, the robotic arm cannot properly execute the command, even if both start point A and target point B are within the workspace (as shown below). In this case, please use P2P fast motion.



![image-20211009075418760](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075418760.png)



### API-`linear_interpolation` - Linear Interpolation

**Function Prototype**

```python
def linear_interpolation(self, x=None, y=None, z=None, a=None, b=None, c=None, speed=None, is_relative=False, wait_ok=None):
```

**Input Parameters**

* `x` : `float` Tool x coordinate
* `y` : `float` Tool y coordinate
* `z` : `float` Tool z coordinate
* `a ` : `float` Tool roll angle
* `b` : `float` Tool pitch angle
* `c` :  `float` Tool yaw angle
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
arm.linear_interpolation(200,  -50, 150)
```



### Example Script - Linear Interpolation

`linear_interpolation.py`

```python
'''
Robotic arm tool pose control
Interpolation algorithm: Linear interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("Moving to target point A")
arm.linear_interpolation(200,  50, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

print("Moving to target point B")
arm.linear_interpolation(200,  -50, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

```



## Trajectory Planning - Circular Interpolation

### API-`circular_interpolation` - Circular Interpolation

![image-20211009075449020](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075449020.png)

In the XY plane, move from the current point to relative coordinates (ex, ey) with radius. The trajectory is an arc. `is_cw` determines whether the arc is clockwise or counterclockwise.

The distance between start point and end point should be less than or equal to 2 times the set arc radius (arc diameter).

**Function Prototype**

```python
def circular_interpolation(self, ex, ey, radius, is_cw=True, speed=None, wait_ok=None):
```

**Input Parameters**

Set current end effector position as arc start point.

* `ex` : `float`  Arc end point x coordinate (relative position) in mm
* `ey ` : `float` Arc end point y coordinate (relative position) in mm
* `radius` : `float`  Arc radius in mm
* `speed` : `float` Movement speed in mm/min
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
ex, ey = (0, -80) 	# End effector target coordinates in mm (relative to current point)
radius = 100		# Radius in mm
is_cw = False		# Motion direction True: clockwise, False: counterclockwise
arm.circular_interpolation(ex, ey, radius, is_cw=is_cw)
```



### Example Script - Circular Interpolation

`circular_interpolation.py`

```python
'''
Robotic arm tool pose control
Interpolation algorithm: Circular interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()

print("Moving to target point A")
arm.set_tool_pose(200,  40, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("Moving to target point B (circular interpolation)")
ex, ey = (0, -80) 	# End effector target coordinates in mm (relative to current point)
radius = 100		# Radius in mm
is_cw = False		# Motion direction True: clockwise, False: counterclockwise
arm.circular_interpolation(ex, ey, radius, is_cw=is_cw)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)

```



## Trajectory Planning - Door Trajectory Planning

![image-20211009075534615](image/Mirobot机械臂SDK使用教程(Python)/image-20211009075534615.png)



### API-`set_door_lift_distance` - Set Lift Height

**Function Prototype**

```python
def set_door_lift_distance(self, lift_distance):
```

**Input Parameters**

* `lift_distance` : `float` Lift height in mm

**Usage Example**

```python
# Set door trajectory planning lift height
arm.set_door_lift_distance(50)
```

### API-`door_interpolation` - Door Trajectory Interpolation

**Function Prototype**

```python
def door_interpolation(self, x=None, y=None, z=None, a=None, b=None, c=None, \
                       speed=None, is_relative=False, wait_ok=None):
```

**Input Parameters**

* `x` : `float` Tool x coordinate
* `y` : `float` Tool y coordinate
* `z` : `float` Tool z coordinate
* `a ` : `float` Tool roll angle
* `b` : `float` Tool pitch angle
* `c` :  `float` Tool yaw angle
* `speed` : `float` Movement speed in mm/min
* `is_relative`  : `bool` Whether relative movement
* `wait_ok` :  `bool` Whether to wait for robotic arm to return "ok" after receiving command

**Usage Example**

```python
arm.door_interpolation(200, -40, 150)
```



### Example Script - Door Interpolation

`door_interpolation.py`

```python
'''
Robotic arm tool pose control
Interpolation algorithm: Door interpolation
'''
from wlkata_mirobot import WlkataMirobot
import time
# Create robotic arm
arm = WlkataMirobot()
# Homing
arm.home()
# Set door trajectory planning lift height
arm.set_door_lift_distance(50)

print("Moving to target point A")
arm.set_tool_pose(200,  40, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)


print("Moving to target point B (door interpolation)")
arm.door_interpolation(200, -40, 150)
print(f"Current end effector pose in arm coordinate system: {arm.pose}")
time.sleep(2)
```

