#!D:\IDE\Anaconda3\envs\MicroscopeScan python
# -*- coding: UTF-8 -*-
"""
 @Author: Administrator
 @FileName: AppUtils.py
 @DateTime: 2025/3/23 11:45
 @SoftWare: PyCharm
 @Author  ：xsh
"""
from importlib import import_module
from PyQt5 import Qt
import inspect
import traceback
import time
import sys
import json
import psutil
import subprocess
class AppUtils:
    @staticmethod
    def GetPackageType(module_name: str, package_name: str) -> type:
        if not isinstance(module_name, str) or not isinstance(package_name, str):
            return None
        _module = None
        try:
            _module = import_module(module_name, package=package_name)
        except Exception as e:
            AppUtils.print_Exception(e)
            return None
        instance: object = getattr(_module, package_name, None)
        return instance

    @staticmethod
    def GetModuleInstance(module_name: str, package_name: str, isSingle: bool = False, *args, **kwargs):
        if not isinstance(module_name, str) or not isinstance(package_name, str):
            return None
        _module = None
        try:
            _module = import_module(name=module_name, package=package_name)
        except Exception as e:
            AppUtils.print_Exception(e)
            return None
        instance: object = getattr(_module, package_name, None)
        if instance is None:
            return None
        return instance(*args, **kwargs) if not isSingle else instance.GetInstance(*args, **kwargs)

    @staticmethod
    def getAllProcesses():
        processes: list[dict[str, object]] = []
        processes_iter = psutil.process_iter()
        proc: Process
        for proc in processes_iter:
            try:
                processes.append({"pid": proc.pid, "name": proc.name()})
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        return processes
    @staticmethod
    def terminate_process_by_pid(pid: int, timeout: int = 5):
        proc = psutil.Process(pid)
        proc.terminate()
        proc.wait(timeout=timeout)  # 等待进程终止，最多等待3秒
        # print(f"Terminated process: PID: {pid}")

    @staticmethod
    def getFilterProcesses(name: str = None) -> list[dict[str, object]]:
        processes: list[dict[str, object]] = []
        processes_iter = psutil.process_iter(['pid', 'name'])
        proc: Process
        for proc in processes_iter:
            if isinstance(name, str) and name.lower() not in proc.info['name'].lower():
                continue
            try:
                processes.append({"pid":  proc.info['pid'], "name":  proc.info['name']})
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        return processes

    @staticmethod
    def start_process(filename: str) -> dict[str, object]:
        result: dict[str, object] = {"pid": None, "name": None}
        info: Qt.QFileInfo = Qt.QFileInfo(filename)
        if not info.exists():
            return result
        try:
            process = subprocess.Popen(info.absoluteFilePath(), shell=True)
            # print(f"Started process: {info.completeBaseName()} (PID: {process.pid})")
            result = {"pid": process.pid, "name": info.completeBaseName()}
        except Exception as e:
            print(f"Failed to start process: {info.completeBaseName()}. Error: {e}")
        return result

    @staticmethod
    def isEmpty(string: str) -> bool:
        """检查字符串是否为空或仅包含空白字符"""
        return not string or string.isspace() or len(string) <= 0 or len(string.replace(" ", "")) <= 0


    @staticmethod
    def print_current_function_info(message: str):
        """打印当前函数名称和行号"""
        frame = inspect.currentframe().f_back
        print(f"Current function: {frame.f_code.co_name}, Line: {frame.f_lineno} Message: {message if message is not None else '' }" )

    @staticmethod
    def current_function_info(message: str) -> str:
        frame = inspect.currentframe().f_back
        return f"[function: {frame.f_code.co_name}]\t[Line: {frame.f_lineno} ]\t {message}"

    @staticmethod
    def print_Exception(e: Exception, message: str = ""):
        warning_string = AppUtils.toString(e)
        # from AppCore.AppLogHelper import logSYSTEM
        # logSYSTEM << warning_string
        if AppUtils.isEmpty(message):
            print(warning_string)
        else:
            print(f"{warning_string}\tMessage: {message}")
    @staticmethod
    def toString(e: Exception) -> str:
        # 获取当前的异常信息
        exc_type, exc_obj, tb = type(e), e, e.__traceback__

        # 获取调用栈信息
        frame = tb.tb_frame
        lineno = tb.tb_lineno
        func_name = frame.f_code.co_name
        # 获取完整的异常信息
        full_traceback = traceback.format_exception(exc_type, exc_obj, tb)
        # 构建错误信息字符串
        error_info: list[str] = [f"Error: {str(e)}", f"Function: {func_name}", f"Line: {lineno}",
                                 f"Traceback:{' '.join(full_traceback)}"]
        return "\t".join(error_info)
    
    @staticmethod
    def toSourcePath() -> str:
        return f"{Qt.QFileInfo(sys.argv[0]).absolutePath()}/Resource/"
    
    @staticmethod
    def toSourceFile(file: str) -> str:
        if not isinstance(file, str):
            return ''
        if file.find(":") >= 0:  # 如果文件路径已经是绝对路径，则直接返回
            return Qt.QFileInfo(file).absoluteFilePath()
        if file[0:2] == '//' or file[0:2] == r'\\':
            return Qt.QFileInfo(file).absoluteFilePath()
        return Qt.QFileInfo(f"{AppUtils.toSourcePath()}{file}").absoluteFilePath()
    
    
    @staticmethod
    def save_string_to_file(file_path: str, content: str):
        """将字符串保存到本地文件"""
        info: Qt.QFileInfo = Qt.QFileInfo(AppUtils.toSourceFile(file_path))
        if not info.dir().exists():
            return info.dir().mkpath(info.absolutePath())
        file = Qt.QFile(info.absoluteFilePath())
        if file.open(Qt.QIODevice.WriteOnly | Qt.QIODevice.Text):
            out = Qt.QTextStream(file)
            out.setCodec('UTF-8')
            out << content
            out.flush()
            file.close()
            return True
        else:
            return False

    @staticmethod
    def read_string_from_file(file_path: str) -> str:
        """从本地文件读取内容到字符串"""
        info: Qt.QFileInfo = Qt.QFileInfo(AppUtils.toSourceFile(file_path))
        if not info.exists():
            return None
        file = Qt.QFile(info.absoluteFilePath())
        if file.open(Qt.QIODevice.ReadOnly | Qt.QIODevice.Text):
            in_stream = Qt.QTextStream(file)
            in_stream.setCodec('UTF-8')
            content = in_stream.readAll()
            file.close()
            return content
        else:
            return None


    

def log_exceptions(func):
    def wrapper(*args, **kwargs):
        try:
            
            result = func(*args, **kwargs)
            return result
        except Exception as e:
            message = AppUtils.toString(e)
            print(message)
            return None  # 重新抛出异常，以便调用者可以处理
    return wrapper



