from factories.file_factory import FileFactory
from utils.processing_settings import ProcessingSettings
from models.file import File
from processsors.file_processor import FileProcessor
from tkinter import messagebox


class InterfaceControl:
    def __init__(self,
                 view,
                 menu,
                 proc_button,
                 file_factory: FileFactory,
                 settings: ProcessingSettings):
        self.view = view
        self.menu = menu
        self.proc_button = proc_button
        self.file_factory = file_factory
        self.settings = settings
        self.file = None
        self.processor = None

    def open_file(self, file_path):
        self.file = self.file_factory.create_file(file_path)

        if isinstance(self.file, File):
            self.view.clear_views()
            self.view.render_views(self.file.text, str(self.file))
            self.menu.enable()
            self.proc_button.enable()
            self.processor = FileProcessor(self.file, self.settings)

        else:
            self.view.clear_views()
            messagebox.showerror(
                title="Ошибка чтения файла",
                message=f"Данный файл не является файлом нивелира или поврежден и не может быть прочитан\n"
                        f"выберете другой файл"
            )
            self.menu.block()

    def process_file(self):
        self.processor.process_file()
        self.menu.enable_file_save()

    def show_source_file(self):
        self.view.clear_views()
        self.view.render_views(self.file.text, str(self.file))

    def show_result_file(self):
        self.view.clear_views()
        self.view.render_views(self.file.splitted_moves_text, str(self.file))

    def save_file(self):
        self.processor.save_file()