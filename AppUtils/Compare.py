#!D:/IDE/Anaconda3/envs/pytorch python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: Compare.py
 @DateTime: 2025/11/30 17:50
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from PyQt5 import Qt
import math
class Compare(float):
    rel_tol: float = 0.005
    def __lt__(self, other: (float, int, 'Float')) -> bool:
        """小于（<）"""
        if isinstance(other, float):
            return float(self) < other
        elif isinstance(other, int):
            return float(self) < float(other)
        elif isinstance(other, self.__class__):
            return float(self) < float(other)
        return False
    def __le__(self, other: (float, int, 'Float')) -> bool:
        """小于等于（<=）"""
        if self.__eq__(other):
            return True
        if isinstance(other, float):
            return float(self) < other
        elif isinstance(other, int):
            return float(self) < float(other)
        elif isinstance(other, self.__class__):
            return float(self) < float(other)
        return False
    def __eq__(self, other: (float, int, 'Float')) -> bool:
        """等于（==）"""
        if isinstance(other, float):
            return math.isclose(float(self), float(other), rel_tol = self.rel_tol)
        elif isinstance(other, int):
            return math.isclose(float(self), float(other), rel_tol = self.rel_tol)
        elif isinstance(other, self.__class__):
            return math.isclose(float(self), float(other), rel_tol = self.rel_tol)
        return False
    def __ne__(self, other: (float, int, 'Float')) -> bool:
        """不等于（!=）"""
        return not self.__eq__(other)
    def __gt__(self, other: (float, int, 'Float')) -> bool:
        """大于（>）"""
        if isinstance(other, float):
            return float(self) > float(other)
        elif isinstance(other, int):
            return float(self) > float(other)
        elif isinstance(other, self.__class__):
            return float(self) > float(other)
        return False
    def __ge__(self, other: (float, int, 'Float')) -> bool:
        """大于等于（>=）  """
        if self.__eq__(other):
            return True
        if isinstance(other, float):
            return float(self) > float(other)
        elif isinstance(other, int):
            return float(self) > float(other)
        elif isinstance(other, self.__class__):
            return float(self) > float(other)
        return False