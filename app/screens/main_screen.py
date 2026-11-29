import tkinter as tk

from components.chat_box import ChatBox

class MainScreen(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent,bg="#1e1e2e")

        self.chat_box = ChatBox(self, width=200, height= 600)
        self.chat_box.pack(padx=80, pady=20,side="left")
        

