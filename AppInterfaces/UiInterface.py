from PyQt5 import Qt


from AppUtils.AppUtils import AppUtils
from AppUtils.AppConvert import AppConvert
from AppUtils.ConvertUtils import ConvertUtils
from AppInterfaces.AppInterface import AppInterface


class UiInterface(AppInterface):
    m_Control           : Qt.QWidget            = None
    m_ParentControl     : Qt.QWidget            = None  
    WindowIcon          : Qt.QIcon              = None
    Margin_Left         : int                   = None
    Margin_Top          : int                   = None
    Margin_Right        : int                   = None
    Margin_Bottom       : int                   = None
    Layout_Spacing      : int                   = None
    IsPress             : bool                  = None
    IsDoubleClick       : bool                  = None
    IsHover             : bool                  = None

    def Initialization(self, info: str, control: Qt.QWidget, parent: Qt.QWidget) -> None:
        self.Name = f"{self.__class__.__name__}"
        self.Information = info
        self.SetupUi(control, parent)
        if self.m_Control is not None:
            self.initialize()

    def SetupUi(self, control: Qt.QWidget, parent: Qt.QWidget):
        self.m_Control       = control
        self.m_ParentControl = parent
        
        if not isinstance(self.m_Control, Qt.QWidget):
            return
        if isinstance(self.Name, str) and self.m_Control.objectName() != self.Name:
            self.m_Control.setObjectName(self.Name)
        self.m_Control.setWindowTitle(self.Name if not self.hasInformation else self.Information)

        if self.m_Control.parent() != self.m_ParentControl and isinstance(self.m_ParentControl, Qt.QWidget):
            self.m_Control.setParent(self.m_ParentControl)
        Qt.QMetaObject.connectSlotsByName(self.m_Control)
    

    def initialize     (self):
        self.initData           ()
        self.initValue          ()
        self.initProperty       ()
        self.initLayouts        ()
        self.initConnect        ()

    def deinitialize   (self):
        self.deleConnect        ()
        self.deleProperty       ()
        self.deleValue          ()
        self.deleData           ()
    
    def initData            (self):
        super(UiInterface, self).initData()
        self.WindowIcon         = Qt.QIcon              ()
        self.Margin_Left         = 2
        self.Margin_Top          = 2
        self.Margin_Right        = 2
        self.Margin_Bottom       = 2
        self.Layout_Spacing      = 2
        self.IsPress             = False
        self.IsDoubleClick       = False
        self.IsHover             = False
    
    def deleData            (self):
        super(UiInterface, self).deleData()
        self.WindowIcon = None
        pass

    def initConnect    (self):
        super(UiInterface, self).initConnect()

    def deleConnect    (self):
        super(UiInterface, self).deleConnect()

    def initValue      (self):
        super(UiInterface, self).initValue()

    def deleValue      (self):
        super(UiInterface, self).deleValue()


    def initProperty   (self):
        super(UiInterface, self).initProperty()

    def deleProperty   (self):
        super(UiInterface, self).deleProperty()

    def initLayouts         (self):
        pass

    
    def refresh        (self):
        pass


    @property
    def hasLayout           (self) -> bool: 
        return self.hasControl and self.Control.layout() is not None
    
    
    def initWindowIcon      (self):
        if isinstance(self.WindowIcon, QtGui.QIcon) and not self.WindowIcon.isNull():
            if self.m_Control is not None:
                self.m_Control.setWindowIcon(self.WindowIcon)

    @property
    def hasControl             (self) -> bool: 
        return hasattr(self, 'Control'       ) and isinstance(self.Control             , Qt.QWidget  )      
    @property
    def hasParentControl        (self) -> bool: 
        return hasattr(self, 'ParentControl' ) and isinstance(self.ParentControl       , Qt.QWidget  )
    
    @property 
    def hasWindowIcon          (self) -> bool: 
        return hasattr(self, 'WindowIcon'    ) and isinstance(self.WindowIcon          , QtGui.QIcon    )
    @property 
    def hasMargin_Left         (self) -> bool: 
        return hasattr(self, 'Margin_Left'   ) and isinstance(self.Margin_Left         , int         )
    @property 
    def hasMargin_Top          (self) -> bool: 
        return hasattr(self, 'Margin_Top'    ) and isinstance(self.Margin_Top          , int         )
    @property 
    def hasMargin_Right        (self) -> bool: 
        return hasattr(self, 'Margin_Right'  ) and isinstance(self.Margin_Right        , int         )
    @property 
    def hasMargin_Bottom       (self) -> bool: 
        return hasattr(self, 'Margin_Bottom' ) and isinstance(self.Margin_Bottom       , int         )
    @property 
    def hasLayout_Spacing      (self) -> bool: 
        return hasattr(self, 'Layout_Spacing') and isinstance(self.Layout_Spacing      , int         )
    @property 
    def hasIsPress             (self) -> bool: 
        return hasattr(self, 'IsPress'       ) and isinstance(self.IsPress             , bool        )
    @property 
    def hasIsDoubleClick       (self) -> bool: 
        return hasattr(self, 'IsDoubleClick' ) and isinstance(self.IsDoubleClick       , bool        )
    @property 
    def hasIsHover             (self) -> bool: 
        return hasattr(self, 'IsHover'       ) and isinstance(self.IsHover             , bool        )