from PyQt5 import Qt
from abc import abstractmethod
import types
class AppInterface:
    Name        : str
    Information : str

    @property
    def hasName(self):
        return hasattr(self, "Name") and isinstance(self.Name, str)

    @property
    def hasInformation(self):
        return hasattr(self, "Information") and isinstance(self.Information, str)
    def initData(self): 
        pass

    def initValue(self): 
        pass

    def initProperty(self): 
        pass

    def initConnect(self):
        pass


    def deleData(self):
        pass

    def deleValue(self):
        pass

    def deleProperty(self):
        pass

    def deleConnect(self):
        pass

    def initialization(self, info: str):
        self.Name = f"{self.__class__.__name__}"
        self.Information = info
        self.initialize()


    def initialize(self):
        self.initData       ()
        self.initValue      ()
        self.initProperty   ()
        self.initConnect    ()

    def deinitialize(self):
        self.deleConnect    ()
        self.deleProperty   ()
        self.deleValue      ()
        self.deleData       ()

    
    def InvokeMethod(self, method: str, **args):
        func = self.get_method(method)
        if func is not None:
            return func(**args)
        return None
    

    def get_method(self, method: str):
        if hasattr(self, method) and callable(getattr(self, method, None)):
            return getattr(self, method, None)
        return None

    def set_method(self, method: str, func):
        if isinstance(func, types.FunctionType) and isinstance(method, str):
            if len(method) > 0:
                setattr(self, method, types.MethodType(func, self))