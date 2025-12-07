#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: ReaderInterface.py
 @DateTime: 2025/11/30 22:02
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from abc import abstractmethod
from AppInterfaces.GlobalInterface import GlobalInterface
from AppInterfaces.AppImplInterfaces.ImplInterface import ImplInterface
from AppInterfaces.AppContextInterface import AppContextInterface

class ReaderInterface(GlobalInterface):
    Manager     : ImplInterface             #
    Parameter   : AppContextInterface       #


    @property
    def isValid(self) -> bool:
        return self.hasManager and self.hasParameter

    @property
    def hasManager(self) -> bool:
        return hasattr(self, 'Manager') and isinstance(self.Manager, ImplInterface)

    @property
    def hasParameter(self) -> bool:
        return hasattr(self, 'Parameter') and isinstance(self.Parameter, AppContextInterface)

    @property
    @abstractmethod
    def isAvailable(self) -> bool:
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