from abc import ABC, abstractmethod
from models.file import File
from parsers.file_parser import FileParser


class IFileCreate(ABC):
    @abstractmethod
    def create_file(self, file_path: str) -> File:
        """Создание файла"""
        pass


class FileFactory(IFileCreate):

    def create_file(self, file_path: str) -> File:
        try:
            with open(file_path, mode='r', encoding="cp1251") as file:
                text = file.read()
                moves = FileParser.parse_moves(text)
                deltas = FileParser.parse_deltas(text)
                names = FileParser.parse_names(text)
                file = File(text, file_path, moves, deltas, names)
                return file

        except FileNotFoundError:
            raise FileNotFoundError("Файл не найден по указанному пути")
        except PermissionError:
            raise PermissionError("Нет прав доступа к файлу")
        except UnicodeDecodeError:
            raise UnicodeDecodeError("Ошибка декодирования файла")
        except Exception as e:
            raise SystemError(f"Непредвиденная ошибка при чтении файла: {str(e)}")
