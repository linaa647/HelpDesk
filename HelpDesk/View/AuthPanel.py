from tkinter import *
from tkinter import ttk
from Controller.UserController import *

class AuthPanel(Tk):
    def __init__(self):
        super().__init__()

        self.title('Окно авторизации')
        self.geometry('1100x900')

        self.auth_frame = ttk.Frame(self,borderwidth=1,relief=SOLID,padding=[8,10])
        self.auth_frame.pack(anchor=CENTER,fill=X,padx=10,pady=10)

        self.auth = Label(self.auth_frame,text='Регистрация')
        self.auth.pack()

        self.login = Label(self.auth_frame,text='Логин')
        self.login.pack()
        self.input_login = Entry(self.auth_frame)
        self.input_login.pack()
        self.password = Label(self.auth_frame,text='Пароль')
        self.password.pack()
        self.input_password = Entry(self.auth_frame,show='*')
        self.input_password.pack()

        self.button = Button(self.auth_frame,text='Зарегистрироваться')
        self.button.pack()

    # def clicked(self):
    #     self.message['text'] = 'bbnmnb'















if __name__ == "__main__":
    window = AuthPanel()
    window.mainloop()











