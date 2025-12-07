from PyQt5 import Qt

class SingletonInterface:
    Locker: Qt.QMutex = Qt.QMutex()
    _instance: 'SingletonInterface' = None
    def __new__(cls, *args, **kwargs):
        if not cls.hasInstance():
            try:
                cls.setInstance(super().__new__(cls, *args, **kwargs))
            except Exception as e:
                cls.setInstance(super().__new__(cls))
        return getattr(cls, '_instance')

    @classmethod
    def hasInstance(cls) -> bool:
        return hasattr(cls, '_instance') and getattr(cls, '_instance') is not None

    @classmethod
    def getInstance(cls):
        if cls.hasInstance():
            return getattr(cls, '_instance')
        return None

    @classmethod
    def setInstance(cls, value):
        if value is not None:
            setattr(cls, "_instance", value)

    @classmethod
    def GetInstance(cls, *args, **kwargs):
        if not cls.hasInstance():
            Locker = Qt.QMutexLocker(cls.Locker)
            if not cls.hasInstance():
                if len(args) <= 0:
                    if len(kwargs) <= 0:
                        cls.setInstance(cls())
                    else:
                        cls.setInstance(cls(**kwargs))
                else:
                    if len(kwargs) <= 0:
                        cls.setInstance(cls(*args))
                    else:
                        cls.setInstance(cls(*args, **kwargs))

        return cls.getInstance()
