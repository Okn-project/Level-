from tkinter import Menu


class MainMenu(Menu):
    def __init__(self, master):
        super().__init__(master)
        self.file_menu = Menu(self, tearoff=0)
        self.file_menu.add_command(label="Сохранить", command=lambda: print("Сохранить файл"))
        self.file_menu.add_separator()
        self.view_menu = Menu(self, tearoff=0)
        self.settings_menu = Menu(self, tearoff=0)
        self.add_cascade(label="Файл", menu=self.file_menu)
        self.add_cascade(label="Вид", menu=self.view_menu)
        self.add_cascade(label="Настройки", menu=self.settings_menu)
        self.entryconfig("Настройки", state="disabled")
        self.entryconfig("Вид", state="disabled")
        self.file_menu.entryconfig("Сохранить", state="disabled")

    def enable(self):
        self.entryconfig("Настройки", state="normal")
        self.entryconfig("Вид", state="normal")
        self.file_menu.entryconfig("Сохранить", state="normal")

    def block(self):
        self.entryconfig("Настройки", state="disabled")
        self.entryconfig("Вид", state="disabled")
        self.file_menu.entryconfig("Сохранить", state="disabled")
