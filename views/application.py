# импорт интерфейсов
from tkinter import Tk, BOTH, Frame
from tkinter.filedialog import askopenfilename

# импорт внутренних модулей
from controllers.interface_control import InterfaceControl
from factories.file_factory import FileFactory
from views.main_menu import MainMenu
from views.file_view import FileView
from views.transform_button import TransformButton
from utils.processing_settings import ProcessingSettings


class Application(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("1400x600")
        self.title("Nivelir")
        self.menu = MainMenu(self)
        # Настройки
        self.move_start = 100
        main_container = Frame(self)
        self.view = FileView(main_container)
        self.transform_button = TransformButton(main_container, self.transform_file)
        # подключение кнопок к командам
        self.connect_menu_commands()
        main_container.pack(fill=BOTH, expand=True, padx=5, pady=1)
        self.interface_control = InterfaceControl(self.view,
                                                  self.menu,
                                                  self.transform_button,
                                                  FileFactory(),
                                                  ProcessingSettings())

        # Разметка окна

        # Кнопки

    def connect_menu_commands(self):
        # Команды меню
        self.config(menu=self.menu)
        self.menu.file_menu.entryconfig("Открыть...", command=self.open_file)
        self.menu.file_menu.entryconfig("Выход", command=self.destroy)
        self.menu.file_menu.entryconfig("Сохранить", command=self.save_file)
        self.menu.settings_menu.entryconfig("Названия ходов", command=lambda: print("Открыть окно настроек"))
        self.menu.settings_menu.entryconfig("Настройки шума", command=lambda: print("Настроить шум"))
        self.menu.settings_menu.entryconfig("Настройки сохранения", command=lambda: print("Формат сохранения"))
        self.menu.view_menu.entryconfig("Исходный файл", command=self.show_source_file)
        self.menu.view_menu.entryconfig("Итоговый файл", command=self.show_result_file)

    # Обработка файла - основа приложения
    def transform_file(self):
        self.interface_control.process_file()

    # подключение кнопок к функциям - вводам данных
    def open_file(self):
        file_path = askopenfilename(title="Выберите файл", filetypes=[
            ("Текстовые файлы", "*.txt"),
            ("CSV", "*.csv"),
            ("Файлы нивелира", "*.DAT"),
            ("Все файлы", "*.*"),
        ])
        self.interface_control.open_file(file_path)

    def show_source_file(self):
        self.interface_control.show_source_file()

    def show_result_file(self):
        self.interface_control.show_result_file()

    def save_file(self):
        self.interface_control.save_file()
