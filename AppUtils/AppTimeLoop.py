from PyQt5 import QtCore
MIN_WAIT_TIMES      : int = 20
DELAY_WAIT_TIME     : int = 500
PROCESS_EVENT_TIME  : int = 200

class AppTimeLoop:
    @staticmethod
    def processEvents(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = MIN_WAIT_TIMES if waittimes <= MIN_WAIT_TIMES else waittimes
        ETime: QtCore.QDateTime = QtCore.QDateTime.currentDateTime().addMSecs(waittimes)
        while True:
            if QtCore.QDateTime.currentDateTime() > ETime:
                break
            QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents, DELAY_WAIT_TIME)

    @staticmethod
    def processGlobalEvents(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = MIN_WAIT_TIMES if waittimes <= MIN_WAIT_TIMES else waittimes
        QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents, waittimes)

    @staticmethod
    def delay(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = MIN_WAIT_TIMES if waittimes <= MIN_WAIT_TIMES else waittimes
        ETime: QtCore.QDateTime = QtCore.QDateTime.currentDateTime().addMSecs(waittimes)
        while True:
            if QtCore.QDateTime.currentDateTime() > ETime:
                break
            QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents, DELAY_WAIT_TIME)

    @staticmethod
    def wait(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = MIN_WAIT_TIMES if waittimes <= MIN_WAIT_TIMES else waittimes
        QtCore.QThread.msleep(waittimes)

    @staticmethod
    def sleep(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = 1 if waittimes <= 1 else waittimes
        waittimes = waittimes * 1000
        QtCore.QThread.msleep(waittimes)

    @staticmethod
    def msleep(interVal: int):
        waittimes: int = abs(interVal)
        waittimes = MIN_WAIT_TIMES if waittimes <= MIN_WAIT_TIMES else waittimes
        QtCore.QThread.msleep(waittimes)


