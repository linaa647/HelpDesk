from tkinter import *
from tkinter import ttk


class UserPanel(Tk):
    def __init__(self):
        super().__init__()

        self.title('Окно Пользователя')
        self.geometry('1100x900')

        self.form_frame = ttk.Frame(self, borderwidth=1, relief=SOLID, padding=[18])
        self.form_frame.pack(anchor=CENTER, fill=X, padx=10, pady=10)

        self.form = Label(self.form_frame, text='Форма заполнения заявки')
        self.form.pack()

        # self.add_input_frame = Frame(self.form_frame,relief=SOLID,borderwidth=1,padding=[8,10])
        self.add_input_frame = Frame(self.form_frame, relief=SOLID)
        self.add_input_frame.pack(fill=X, padx=10, pady=10)

        self.tema = Label(self.add_input_frame, text='Тема')
        self.tema.grid(row=0, column=0, sticky='nsew', pady=5, padx=5)
        self.descrip = Label(self.add_input_frame, text='Описание проблемы')
        self.descrip.grid(row=2, column=0, sticky='nsew', pady=5, padx=5)
        self.category = Label(self.add_input_frame, text='Категория')
        self.category.grid(row=3, column=0, sticky='nsew', pady=5, padx=5)
        self.urgency = Label(self.add_input_frame, text='Срочность')
        self.urgency.grid(row=4, column=0, sticky='nsew', pady=5, padx=5)
        self.file = Label(self.add_input_frame, text='Прикрепите файл(при возможности)')
        self.file.grid(row=5, column=0, sticky='nsew', pady=5, padx=5)

        self.add_tema = ttk.Entry(self.add_input_frame,)
        self.add_tema.grid(row=0, column=1, sticky='nsew', pady=10, padx=5)
        self.add_descrip = Text(self.add_input_frame, height=5, width=50)
        self.add_descrip.grid(row=2, column=1, sticky='nsew', pady=10, padx=5)
        self.add_category = ttk.Entry(self.add_input_frame)
        self.add_category.grid(row=3, column=1, sticky='nsew', pady=10, padx=5)
        self.add_urgency = ttk.Entry(self.add_input_frame)
        self.add_urgency.grid(row=4, column=1, sticky='nsew', pady=10, padx=5)

        self.send_button = ttk.Button(self.form_frame, text='Отправить форму')
        self.send_button.pack()

    def send_button(self):
        pass


# Пользователь заполняет форму: «Тема», «Описание проблемы», «Категория» (e.g., ПО, Железо, Сеть, 1С), «Срочность».
# 	Возможность прикрепления файлов (скриншоты, документы).


# Статусы:
# 		Новая,
# 		В работе,
# 		На паузе(с указанием причины),
# 		Решена,
# 		Закрыта.


if __name__ == "__main__":
    window = UserPanel()
    window.mainloop()
