from tkinter import X, Y, LEFT, BOTH, END, Text
from tkinter import Frame


class FileView:
    def __init__(self, parent_container):
        self.text_container = Frame(master=parent_container)
        self.text_container.pack(fill=X, pady=(45, 0))
        self.text_view = Text(master=self.text_container,
                              height=25,
                              relief="sunken",
                              borderwidth=2,
                              state='disabled'
                              )

        self.properties_view = Text(master=self.text_container,
                                    borderwidth=2,
                                    height=25,
                                    relief="sunken",
                                    state='disabled', width=60)
        self.text_view.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 20))
        self.properties_view.pack(side=LEFT, fill=Y, padx=0)

    def render_views(self, text, file_features):
        self.text_view.config(state="normal")
        self.text_view.insert("1.0", text)
        self.text_view.config(state="disabled")
        self.properties_view.config(state="normal")
        self.properties_view.insert("1.0", file_features)
        self.properties_view.config(state="disabled")

    def clear_views(self):
        self.properties_view.config(state="normal")
        self.text_view.config(state="normal")
        self.text_view.delete("1.0", END)
        self.properties_view.delete("1.0", END)
        self.properties_view.config(state="disabled")
        self.text_view.config(state="disabled")
