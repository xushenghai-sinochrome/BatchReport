#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: Setting.py
 @DateTime: 2025/11/30 17:04
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
SIGNAL_CONNECTION_TYPE: Qt.Qt.ConnectionType = Qt.Qt.ConnectionType(Qt.Qt.AutoConnection | Qt.Qt.UniqueConnection)

RECODE_FAILURE                      : int   = 0               #
RECODE_SUCCEED                      : int   = 1               #
RECODE_WARNING                      : int   = 2               #
RECODE_CHANGED                      : int   = 3               #
RECODE_JUMPING                      : int   = 4               #
CODE_SUCCESS                        : int   = 200             #
CODE_FAILURE                        : int   = 500             #
CODE_WARNING                        : int   = 201             #