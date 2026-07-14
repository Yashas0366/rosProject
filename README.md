#Ros_day1
The program:

- Imports the ROS 2 Python client library (`rclpy`).
- Creates a ROS 2 node named `Py__test`.
- Logs the message:
  ```
  Hello world
  ```
- Keeps the node alive using `rclpy.spin()` until it is stopped.
## Step 1: Create a ROS 2 Workspace (if not already created)

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
```

---

## Step 2: Create a Python Package

```bash
cd ~/ros2_ws/src

ros2 pkg create my_python_package \
--build-type ament_python \
--dependencies rclpy
```
## Step 3: Add the Python Code

Save the provided code as:

```
my_python_package/my_node.py
```

---

## Step 4: Make the File Executable

```bash
chmod +x my_node.py
```

---
# Step 5: Update setup.py

Ensure `setup.py` contains the following entry point:

```python
entry_points={
    'console_scripts': [
        'my_node = my_python_package.my_node:main',
    ],
},
```

---## Step 6: Build the Workspace

Navigate to the workspace directory:

```bash
cd ~/ros2_ws
```

Build the package:

```bash
colcon build
```

---

## Step 7: Source the Workspace

```bash
source install/setup.bash
```

You must source the workspace every time you open a new terminal.

---

## Step 8: Run the Node

```bash
ros2 run my_python_package my_node
```

---