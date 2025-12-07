from PyQt5 import Qt
import types

from AppUtils.AppUtils import AppUtils
from AppUtils.AppConvert import AppConvert
from AppUtils.ConvertUtils import ConvertUtils
from AppInterfaces.AppInterface import AppInterface


class GlobalInterface(AppInterface):
    m_Control       : Qt.QObject = None
    m_ParentControl : Qt.QObject = None     

    @property
    def hasControl(self) -> bool:
        return hasattr(self, "m_Control") and isinstance(self.m_Control, Qt.QObject)
    
    @property
    def hasParentControl(self) -> bool:
        return hasattr(self, "m_ParentControl") and isinstance(self.m_ParentControl, Qt.QObject)
    
    def Initialization(self, info: str, control: Qt.QObject, parent: Qt.QObject) -> None:
        self.Name = f"{self.__class__.__name__}"
        self.Information = info
        self.SetupUi(control, parent)
        self.initialize()

    def SetupUi(self, control: Qt.QObject, parent: Qt.QObject):
        self.m_Control = control
        self.m_ParentControl = parent
        if not isinstance(self.m_Control, Qt.QObject):
            return
        if self.m_Control.objectName() != self.Name:
            self.m_Control.setObjectName(self.Name)
        if self.m_Control.parent() != self.m_ParentControl and isinstance(self.m_ParentControl, Qt.QObject):
            self.m_Control.setParent(self.m_ParentControl)
        Qt.QMetaObject.connectSlotsByName(self.m_Control)



        