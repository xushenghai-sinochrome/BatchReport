#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: CoreModel.py
 @DateTime: 2025/11/30 17:47
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5                          import Qt
from datetime                       import datetime
from AppUtils.utils                 import *
from Setting                        import *
from sqlalchemy.orm                 import declarative_base, mapper, sessionmaker, Session
from sqlalchemy                     import (Table, create_engine, Column, Integer, String, SmallInteger, DateTime, Engine,
                                            Float, Date, select, Select, or_, and_, delete, update, insert)
from sqlalchemy.orm.decl_api        import DeclarativeBase, MetaData
from AppInterfaces.AppDBInterfaces.DBManager import DBManager

class CoreModel(DeclarativeBase):
    __tablename__ = ''
    __field__ = ()
    __types__ = ()

    def initialize(self):
        self.initValue()

    def deinitialize(self):
        self.deleValue()



    def initValue(self):
        pass

    def deleValue(self):
        pass

    def initFields(self, **args):
        self.as_fields( args,  True)

    def create_table(self) -> bool:
        isWrong: int = RECODE_FAILURE
        try:
            with DBManager.GetSession() as session:
                try:
                    self.metadata.create_all(DBManager.GetInstance().manager)
                    isWrong = RECODE_SUCCEED
                except Exception as e:
                    isWrong = RECODE_FAILURE
                    session.rollback()
                session.close()
        except Exception as session_ex:
            AppUtils.print_Exception(session_ex)

        return isWrong

    def drop_table(self) -> bool:
        isWrong: int = RECODE_FAILURE
        try:
            with DBManager.GetSession() as session:
                try:
                    self.metadata.remove(self.__table__)
                    isWrong = RECODE_SUCCEED
                except Exception as e:
                    isWrong = RECODE_FAILURE
                    session.rollback()
                session.close()
        except Exception as session_ex:
            AppUtils.print_Exception(session_ex)
        return isWrong

    @classmethod
    def get_table_name(cls) -> str:
        try:
            return cls.__tablename__
        except Exception as e:
            AppUtils.print_Exception(e)
            return ""
    @classmethod
    def append_all(cls, values: list):
        pass

    @classmethod
    def append(cls, value: dict):
        pass

    @classmethod
    def all(cls) -> list:
        buffer: list[cls]
        try:
            with DBManager.GetSession() as session:
                try:
                    buffer = session.query(cls).all()
                except Exception as e:
                    AppUtils.print_Exception(e)
                    buffer = []
                session.close()
        except Exception as session_ex:
            AppUtils.print_Exception(session_ex)
        return buffer


    @classmethod
    def get(cls, *args):
        pass

    @classmethod
    def filter(cls, *args) -> list:
        pass

    def get_primary_key(self) -> str:
        primary_key_name: str = self.__table__.primary_key.columns.values()[0].name
        return primary_key_name


    def to_fields(self, isPrimaryKey: bool = False) -> dict[str, object]:
        buffer: dict[str, object] = {}
        PrimaryKey: str = self.get_primary_key()
        for index, field_name in enumerate(self.__field__):
            field_value = getattr(self, field_name, None)
            if isinstance(field_value, CoreModel):
                buffer[field_name] = field_value.to_fields(isPrimaryKey)
            else:
                if field_name == PrimaryKey:
                    if isPrimaryKey:
                        buffer[field_name] = field_value
                else:
                    if type(field_value) != self.__types__[index]:
                        buffer[field_name] = AppConvert.ObjectConvert(field_value, self.__types__[index])
                    else:
                        buffer[field_name] = field_value
        return buffer

    def as_fields(self, buffer:dict[str, object], isPrimaryKey: bool = False):
        """
        将字段数据填充到对象中
        :param buffer: 字段数据
        :param isPrimaryKey: 是否为主键
        :return:
        """
        if not isinstance(buffer, dict) or len(buffer) <= 0:
            return
        PrimaryKey: str = self.get_primary_key()
        Keys: list[str] = list(buffer.keys())
        for index, field_name in enumerate(self.__field__):
            if field_name not in Keys:
                continue
            field_value = buffer.get(field_name, None)
            if isinstance(field_value, dict):
                field_value = self.instance(**field_value)
            else:
                if type(field_value) != self.__types__[index]:
                    field_value = AppConvert.ObjectConvert(field_value, self.__types__[index])
            if field_name == PrimaryKey:
                if isPrimaryKey:
                    setattr(self, field_name, field_value)
            else:
                setattr(self, field_name, field_value)

    @classmethod
    def instance(cls, **args):
        item: cls = cls.__new__(cls)
        item.__init__()
        item.as_fields(args)
        return item

