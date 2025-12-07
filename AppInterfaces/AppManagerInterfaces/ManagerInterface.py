#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: ManagerInterface.py
 @DateTime: 2025/11/30 17:06
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from abc import abstractmethod
from Setting import *
from AppInterfaces.GlobalInterface import GlobalInterface

class ManagerInterface(GlobalInterface):
    @property
    @abstractmethod
    def isAvailable(self) -> bool:
        pass

    @property
    @abstractmethod
    def isValid(self) -> bool:
        pass

    @abstractmethod
    def initManager(self):
        pass

    @abstractmethod
    def deleManager(self):
        pass

    @abstractmethod
    def reloadManager(self):
        pass