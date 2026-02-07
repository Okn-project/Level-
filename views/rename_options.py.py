from tkinter import X, LEFT, RIGHT, TOP, BOTH, BOTTOM, W
from tkinter import Radiobutton, Button, Label
from tkinter import Frame, Toplevel, Scrollbar, Canvas, StringVar, Entry


class RenameOptionsWindow:
    def __init__(self, parent, num):
        # Создаём новое окно (диалоговое)
        self.window = Toplevel(parent)
        self.window.title("Названия ходов")
        self.window.geometry("500x200")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()

        # 1. Canvas для прокрутки
        self.canvas = Canvas(self.window)
        self.canvas.pack(side="left", fill="both", expand=True)

        # 2. Вертикальная полоса прокрутки
        self.scrollbar = Scrollbar(
            self.window,
            orient="vertical",
            command=self.canvas.yview
        )
        self.scrollbar.pack(side="right", fill="y")

        # 3. Внутренний Frame для виджетов
        self.frame = Frame(self.canvas, padx=10, pady=10)

        # Связываем Canvas с внутренним Frame
        self.canvas.create_window((0, 0), window=self.frame, anchor="nw")

        # Обновляем область прокрутки при изменении размера frame
        self.frame.bind("<Configure>", self._on_frame_configure)

        # Настраиваем связь Canvas и Scrollbar
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.num = 15
        self.radio_var = StringVar(value="auto")

        # Радиокнопка 1: задать имена вручную
        rb1 = Radiobutton(
            self.frame,
            text="Задать имена ходов в файле",
            variable=self.radio_var,
            value="manual",
            command=self.on_radio_change
        )
        rb1.pack(anchor="w", pady=(0, 5))

        # Контейнер для динамических полей (изначально скрыт)
        self.manual_frame = Frame(self.frame)
        # НЕ pack здесь — покажем при переключении

        # Радиокнопка 2: автоматическое наименование
        rb2 = Radiobutton(
            self.frame,
            text="Автоматическое наименование ходов",
            variable=self.radio_var,
            value="auto",
            command=self.on_radio_change
        )
        rb2.pack(anchor="w", pady=(10, 5))

        # Контейнер для авто-полей (изначально виден)
        self.auto_frame = Frame(self.frame)
        self.create_auto_entries()
        self.auto_frame.pack(fill="x", pady=(0, 10), padx=(20, 0), anchor="w")

        # Контейнер для кнопок
        self.buttons_frame = Frame(self.frame)
        # Кнопка закрытия
        close_btn = Button(self.buttons_frame, text="Закрыть", command=self.window.destroy)

        ok_btn = Button(self.buttons_frame, text="Ok", command=self.ok_btn)
        ok_btn.pack(pady=10, side=RIGHT)
        close_btn.pack(padx=150, pady=10, side=RIGHT)
        self.buttons_frame.pack(side=BOTTOM)

    def ok_btn(self):
        print("Ok_button")
        for entry in self.manual_frame.winfo_children():
            name = entry.children['!label'].cget('text')
            new_name = entry.children['!entry'].get()
            print(name, new_name)

        # self.window.destroy()

    def _on_frame_configure(self, event=None):
        """Обновляет область прокрутки Canvas при изменении размера внутреннего Frame"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def create_manual_entries(self):
        """Создаёт X полей Entry с Label 'переименовать ход'"""
        for i in range(self.num):
            row = Frame(self.manual_frame)
            row.pack(fill="x", pady=2)

            label = Label(row, text=f"переименовать ход {i + 1}:")
            label.pack(side="left", padx=(0, 10))

            entry = Entry(row, width=30)
            entry.pack(side="left", fill="x", expand=True)

    def create_auto_entries(self):
        """Создаёт два поля: префикс и суффикс"""
        # Строка 1: префикс
        row1 = Frame(self.auto_frame)
        row1.pack(fill="x", pady=2)

        label1 = Label(row1, text="добавить префикс:")
        label1.pack(side="left", padx=(0, 10))

        self.prefix_entry = Entry(row1, width=30)
        self.prefix_entry.pack(side="left", fill="x", expand=True)

        # Строка 2: суффикс
        row2 = Frame(self.auto_frame)
        row2.pack(fill="x", pady=2)

        label2 = Label(row2, text="добавить суффикс:")
        label2.pack(side="left", padx=(0, 10))

        self.suffix_entry = Entry(row2, width=30)
        self.suffix_entry.pack(side="left", fill="x", expand=True)

    def on_radio_change(self):
        """Показывает/скрывает блоки в зависимости от выбранной радиокнопки"""
        if self.radio_var.get() == "manual":
            # Скрываем auto_frame
            self.auto_frame.pack_forget()
            # Очищаем manual_frame (если уже были поля)
            for widget in self.manual_frame.winfo_children():
                widget.destroy()
            # Создаём новые поля
            self.create_manual_entries()
            # Показываем manual_frame
            self.manual_frame.pack(
                fill="x", pady=(0, 15), padx=(20, 0), anchor="w"
            )
        else:
            # Скрываем manual_frame
            self.manual_frame.pack_forget()
            # Показываем auto_frame
            self.auto_frame.pack(
                fill="x", pady=(0, 10), padx=(20, 0), anchor="w"
            )

    def create_manual_entries(self):
        """Создаёт X полей Entry с Label 'переименовать ход'"""

        for i in range(self.num):
            row = Frame(self.manual_frame)
            row.pack(fill=X, pady=2)

            label = Label(row, text=f"переименовать ход {i + 1}:")
            label.pack(side=LEFT, padx=(0, 10))

            entry = Entry(row, width=30)
            entry.pack(side=LEFT, fill=X, expand=True)

    def create_auto_entries(self):
        """Создаёт два поля: префикс и суффикс"""
        # Строка 1: префикс
        row1 = Frame(self.auto_frame)
        row1.pack(fill=X, pady=2)

        label1 = Label(row1, text="добавить префикс:")
        label1.pack(side=LEFT, padx=(0, 10))

        self.prefix_entry = Entry(row1, width=30)
        self.prefix_entry.pack(side=LEFT, fill=X, expand=True)

        # Строка 2: суффикс
        row2 = Frame(self.auto_frame)
        row2.pack(fill=X, pady=2)

        label2 = Label(row2, text="добавить суффикс:")
        label2.pack(side=LEFT, padx=(0, 10))

        self.suffix_entry = Entry(row2, width=30)
        self.suffix_entry.pack(side=LEFT, fill=X, expand=True)

    def on_radio_change(self):
        """Показывает/скрывает блоки в зависимости от выбранной радиокнопки"""
        if self.radio_var.get() == "manual":
            self.auto_frame.pack_forget()
            self.create_manual_entries()
            self.manual_frame.pack(
                fill=X, pady=(0, 15), padx=(20, 0), anchor=W
            )



        else:
            self.manual_frame.pack_forget()
            self.auto_frame.pack(
                fill=X, pady=(0, 10), padx=(20, 0), anchor=W
            )
