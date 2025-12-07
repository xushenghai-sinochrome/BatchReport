from PyQt5 import Qt


from AppUtils.AppUtils import AppUtils
from AppUtils.AppConvert import AppConvert
from AppUtils.ConvertUtils import ConvertUtils
from AppInterfaces.AppInterface import AppInterface


class AppDataInterface(AppInterface):
    __slots__ = ()
    __types__ = ()

    def initField(self, **args) -> None:
        if not isinstance(args, dict):
            return
        self.as_fields(args)

    def as_fields(self, buffer: dict[str, object]):
        keys: list[str] = list(buffer.keys())
        for index, _property in enumerate(self.__slots__):
            if _property not in keys:
                continue
            setattr(self, _property, ConvertUtils.ObjectConvert(buffer.get(_property, None), self.__types__[index]))


    def to_fields(self) -> dict[str, object]:
        buffer: dict[str, object] = {}
        for index, _property in enumerate(self.__slots__):
            buffer[_property] = getattr(self, _property, None)
        return buffer

    def to_yaml(self) -> str:
        return AppConvert.asYaml(self.to_fields())
    
    def as_yaml(self, buffer: str):
        self.as_fields(AppConvert.asJson(buffer))

    
    def save(self) -> bool:
        return AppUtils.save_string_to_file(self.save_filename(), self.to_yaml())

    def load(self) -> bool:
        buffer: str = AppUtils.read_string_from_file(self.save_filename())
        if AppUtils.isEmpty(buffer):
            return False
        try:
            self.as_yaml(buffer)
            return True
        except Exception as e:
            AppUtils.print_Exception(e, "AppDataInterface.load")
        return False

    def reload(self) -> bool:
        isLoad: bool = self.load()
        if not isLoad:
            isLoad = self.save()
        return isLoad


    def save_filename(self):
        return AppUtils.toSourceFile(f"{self.Information}.yaml")


