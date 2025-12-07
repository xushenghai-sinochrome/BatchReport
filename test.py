#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: test.py
 @DateTime: 2025/12/6 23:20
 @SoftWare: PyCharm
 @Author  ：xsh
"""
import os
import threading
from PyQt5 import Qt
import sys
import asyncio
from qasync import QEventLoop, asyncSlot
import datetime
import time

from AppLog.logHelper import *
from AppUtils.utils import *

if __name__ == "__main__":
    app = Qt.QApplication(sys.argv)
    loop = QEventLoop(app)
    asyncio.set_event_loop(loop)

    for i in range(100):
        logDEBUG << f'测试日志 {i}'

    sys.exit(app.exec())