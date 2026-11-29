import tkinter as tk

class App:

    def __init__(self,width=1280,height=760):
        
        self.root = tk.Tk()
        self.root.geometry(f"{width}x{height}")
        self.root.title("CryptoChannel")


    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    App().run()