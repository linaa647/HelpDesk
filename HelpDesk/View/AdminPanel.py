from tkinter import *
from tkinter import ttk

class AdminPanel(Tk):
    def __init__(self):
        super().__init__()

        self.title('Админ панель')
        self.geometry('1100x900')

# Система комментариев:
# 		внутренние (для техников)
# 		публичные (видны пользователю).










if __name__=="__main__":
    window = AdminPanel()
    window.mainloop()











