#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: RoleLevel.py
 @DateTime: 2025/11/30 17:41
 @SoftWare: PyCharm
 @Author  ：xsh
"""


class RoleLevel(int):

    Guest: int = 0
    Users: int = 1
    Admin: int = 2

    @classmethod
    def all(cls) -> list:
        return [cls.Guest, cls.Users, cls.Admin]


    @classmethod
    def exists(cls, level: int) -> bool:
        return isinstance(level, int) and level in cls.all()

    @classmethod
    def toList(cls) -> list[str]:
        return {
            "访客"     ,
            "用户"     ,
            "管理员"   ,
        }

    @classmethod
    def toItem(cls) -> dict[str, int]:
        return {
            "访客"     : cls.Guest    ,
            "用户"     : cls.Users    ,
            "管理员"   : cls.Admin    ,
        }

    @classmethod
    def toString(cls, level: int) -> str:
        if not cls.exists(level):
            return "访客"
        try:
            return cls.toList()[level]
        except Exception as e:
            return "访客"

    @classmethod
    def toValue(cls, level: str) -> int:
        if not cls.exists(level):
            return cls.Guest
        try:
            return cls.toItem().get(level, cls.Guest)
        except Exception as e:
            return cls.Guest
