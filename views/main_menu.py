from tkinter import Menu


class MainMenu(Menu):
    def __init__(self, master):
        super().__init__(master)
        self.file_menu = Menu(self, tearoff=0)
        self.file_menu.add_separator()
        self.view_menu = Menu(self, tearoff=0)
        self.settings_menu = Menu(self, tearoff=0)
        self.add_cascade(label="Файл", menu=self.file_menu)
        self.add_cascade(label="Вид", menu=self.view_menu, state="disabled")
        self.add_cascade(label="Настройки", menu=self.settings_menu, state="disabled")
        self.file_menu.add_command(label="Открыть...")
        self.file_menu.add_command(label="Сохранить", state="disabled")
        self.file_menu.add_command(label="Выход")
        self.view_menu.add_command(label="Исходный файл")
        self.view_menu.add_command(label="Итоговый файл")
        self.settings_menu.add_command(label="Названия ходов")
        self.settings_menu.add_command(label="Настройки шума")
        self.settings_menu.add_command(label="Настройки сохранения")

    def enable(self):
        self.entryconfig("Настройки", state="normal")
        self.entryconfig("Вид", state="normal")

    def block(self):
        self.entryconfig("Настройки", state="disabled")
        self.entryconfig("Вид", state="disabled")
        self.file_menu.entryconfig("Сохранить", state="disabled")

    def enable_file_save(self):
        self.file_menu.entryconfig("Сохранить", state="normal")
