# LaunchPlex


## 简介
![launchplex](icon.png)

LaunchPlex(Launchpad Platform for Light EXecution)是一个基于Python开发的， 面向Launchpad Mini MK3的插件化运行时平台。

## 支持设备
- Launchpad Mini MK3

## 项目结构
```bash
  launchplex
    ├─config
    │  ├─permission
    │  │      admin.txt
    │  │
    │  └─start
    │          auto_start.txt
    ├─launchplex
    │      api.py
    │      key.py
    │      main.py
    │      message.py
    │      pad.py
    │      plugin_manager.py
    │      shader.py
    │      __init__.py
    └─plugins
        └─PluginManager
                main.py
                __init__.py
```
## 快速开始
1. 安装Python3.7
2. 克隆本仓库
3. 安装依赖 `mido` `python-rtmidi`
4. 接入LaunchPad Mini MK3设备
5. 运行 `python launchplex/main.py`

## 插件开发
1. 在plugins目录下创建一个文件夹，文件夹名称即为插件名称。
2. 在插件目录下创建一个main.py文件，并编写插件逻辑。
3. 在插件目录下创建一个__init__.py文件，并编写插件信息。
4. 据需求添加插件权限 `echo "插件名称" >> launchplex/config/permission/admin.txt`（一般插件无需添加）
5. 运行 `python launchplex/main.py`

例如编写一个依次点亮所有案件的插件
  ```bash
    plugins
      └─light_all   # 假设插件名称为light_all
          main.py
          __init__.py
  ```
  ```python
  # main.py
  import launchplex as lpx
  import time

  def main(ctx):
      a = lpx.LaunchpadKeyboard(context=ctx)
      a.shader.set_control_color(1, False, 5)
      while True:
          for i in range(8):
              for j in range(8):
                  a.shader.set_color(row = i, col = j, color = i * 8 + j)
                  a.update()
                  time.sleep(0.1)
  ```

  ```python
  # __init__.py
  from .main import *
  ```
## 反馈
https://gitee.com/R_system/launchplex

## 项目进展
已开发一周，仓库已有可以运行插件的版本，项目仍在开发中， 目前在实现管理员权限插件的相关逻辑.


