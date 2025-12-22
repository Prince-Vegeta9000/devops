# A basic script that prints:
# OS name
# OS version
# CPU count
# Architecture
# Python version
# Current User

import platform
import os
import getpass

def getSystemInfo():
    info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.machine(),
        "Python Version": platform.python_version(),
        "CPU Cores": os.cpu_count(),
        "Current User": getpass.getuser()
    }
    return info

def displaySystemInfo(info):
    for key,value in info.items():
      print(key,value)
    
systemInfo = getSystemInfo()
displaySystemInfo(systemInfo)
