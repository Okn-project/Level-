from tkinter import Button, TOP


class TransformButton(Button):
    def __init__(self, master, command):
        super().__init__(
            master=master,
            text="Обработка",
            width=30,
            relief="raised",
            state="disabled",
            command=command
        )
        self.pack(side=TOP, padx=(100, 0), pady=10)

    def enable(self):
        self.config(state="normal")

    def disable(self):
        self.config(state="disabled")
