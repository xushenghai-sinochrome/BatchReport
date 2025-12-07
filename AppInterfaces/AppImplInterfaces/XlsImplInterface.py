#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: XlsImplInterface.py
 @DateTime: 2025/11/30 21:50
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from abc import abstractmethod
from Setting import *
from AppInterfaces.AppImplInterfaces.ImplInterface import ImplInterface
from AppContexts.XlsContext import XlsContext
from openpyxl import load_workbook
from openpyxl.workbook.workbook import Workbook, Worksheet

class XlsImplInterface(ImplInterface):
    Manager     :       Workbook    # 工作簿对象
    Sheet       :       Worksheet   # 工作表对象
    Parameter   :       XlsContext  # 工作簿参数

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
    def Read(self, buffer: list ,**args) -> int:
        pass

    @abstractmethod
    def Send(self, buffer: list ,**args) -> int:
        pass

    @property
    def isAvailable(self) -> bool:
        return self.hasManager and self.hasParameter and self.hasSheet

    @property
    def isValid(self) -> bool:
        return self.hasManager and self.hasParameter


    @property
    def hasManager(self) -> bool:
        return hasattr(self, 'Manager') and isinstance(self.Manager, Workbook)

    @property
    def hasParameter(self) -> bool:
        return hasattr(self, 'Parameter') and isinstance(self.Parameter, XlsContext)

    @property
    def IsOpen(self) -> bool:
        return self.isAvailable and self.Parameter.IsSucceed



    def ReOpen(self, **args) -> int:
        self.initParameter(**args)
        self.Close()
        return self.Open(**args)




    def WaitDone(self, **args) -> int:
        return self.Read(**args)


    def Done(self, **args) -> int:
        return self.Read(**args)


    @property
    def hasSheet(self) -> bool:
        return hasattr(self, 'Sheet') and isinstance(self.Sheet, Worksheet)
