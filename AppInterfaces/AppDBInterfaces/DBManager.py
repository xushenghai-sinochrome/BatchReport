#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: DBManager.py
 @DateTime: 2025/11/30 17:05
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
from Setting import *
from datetime import datetime
from sqlalchemy.orm import declarative_base, mapper, sessionmaker, Session
from sqlalchemy import (Table, create_engine, Column, Integer, String, SmallInteger, DateTime, Engine,
                        Float, Date, select, Select, or_, and_, delete, update, insert)
from AppInterfaces.AppManagerInterfaces.ManagerInterface import ManagerInterface
from AppInterfaces.SingletonInterface import SingletonInterface
from AppContexts.DBContext import DBContext
from AppUtils.AppUtils import AppUtils
class DBManager(ManagerInterface, SingletonInterface):
    Locker      : Qt.QMutex   = Qt.QMutex()
    Manager     : Engine                        # 数据库对象
    Parameter   : DBContext                     # 数据库参数


    @classmethod
    def GetInstance(cls, *args, **kwargs) -> 'DBManager':
        return super(DBManager, cls).GetInstance(*args, **kwargs)

    def __init__(self, parent: Qt.QObject = None):
        super(DBManager, self).__init__(parent=parent)
        self.Initialization('DBManager', self, parent)

    def initManager(self):
        if not self.hasManager:
            self.initParameter()
            if self.hasParameter:
                try:
                    self.Manager = create_engine(self.Parameter.get_sqlalchemy_info())
                    self.Parameter.IsSucceed = True
                except Exception as e:
                    AppUtils.print_Exception(e)
                    self.Manager = None

    def deleManager(self):
        try:
            if self.hasManager:
                if self.hasParameter:
                    del self.Parameter
                self.Manager.dispose()
        except Exception as e:
            AppUtils.print_Exception(e)
        self.Manager    = None
        self.Parameter  = None


    def reloadManager(self):
        self.deleManager()
        self.initManager()

    def initParameter(self):
        if not self.hasParameter:
            self.Parameter = DBContext()
    @property
    def manager(self) -> Engine:
        return None if not self.hasManager else self.Manager

    @property
    def parameter(self) -> DBContext:
        return None if not self.hasParameter else self.Parameter

    @property
    def isAvailable(self) -> bool:
        return self.hasManager and self.hasParameter

    @property
    def isValid(self) -> bool:
        return self.hasManager and self.hasParameter

    @property
    def hasManager(self) -> bool:
        return hasattr(self, 'Manager') and isinstance(self.Manager, Engine)

    @property
    def hasParameter(self) -> bool:
        return hasattr(self, 'Parameter') and isinstance(self.Parameter, DBContext)


    @classmethod
    def GetSession(cls) -> Session:
        cls.GetInstance().initManager()
        return Session(bind=cls.GetInstance().manager)


