#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: AppContextInterface.py
 @DateTime: 2025/11/30 16:28
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from AppInterfaces.AppDataInterface import AppDataInterface


class AppContextInterface(AppDataInterface):
    IsLoad: bool = False

    @property
    def hasIsLoad(self) -> bool:
        return hasattr(self, 'IsLoad') and isinstance(self.IsLoad, bool)

    def reload(self) -> bool:
        self.IsLoad = self.load()
        if not self.IsLoad:
            self.IsLoad = self.save()
        return self.IsLoad

    def save_filename(self) -> str:
        return AppUtils.toSourceFile(f"Settings/{self.Information}.yaml")