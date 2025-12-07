#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: ImplInterface.py
 @DateTime: 2025/11/30 19:11
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from abc import abstractmethod
from AppInterfaces.GlobalInterface import GlobalInterface

class ImplInterface(GlobalInterface):
    @property
    @abstractmethod
    def isAvailable(self) -> bool:
        pass

    @property
    @abstractmethod
    def isValid(self) -> bool:
        pass

    @property
    @abstractmethod
    def hasManager(self) -> bool:
        pass

    @property
    @abstractmethod
    def hasParameter(self) -> bool:
        pass

    @property
    @abstractmethod
    def IsOpen(self) -> bool:
        pass

    @abstractmethod
    def initManager(self):
        pass

    @abstractmethod
    def deleManager(self):
        pass

    @abstractmethod
    def initParameter(self, **args):
        pass

    @abstractmethod
    def Open(self, **args) -> int:
        pass

    @abstractmethod
    def Close(self) -> int:
        pass

    @abstractmethod
    def ReOpen(self, **args) -> int:
        pass

    @abstractmethod
    def Read(self, **args) -> int:
        pass

    @abstractmethod
    def Send(self, **args) -> int:
        pass

    @abstractmethod
    def WaitDone(self, **args) -> int:
        pass

    @abstractmethod
    def Done(self, **args) -> int:
        pass

