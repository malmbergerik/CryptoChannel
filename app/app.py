import tkinter as tk

from screens.main_screen import MainScreen

class App:
    def __init__(self,width=1280,height=760):
        
        self.root = tk.Tk()
        self.root.geometry(f"{width}x{height}")
        self.root.title("CryptoChannel")

        self.main_screen = MainScreen(self.root)
        self.main_screen.pack(fill="both", expand=True)


    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    App().run()