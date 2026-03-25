from Models.Model import Model
from bcrypt import hashpw,gensalt,checkpw
# import h




class Controller:
    @classmethod
    def get(cls):
        return Controller.select()

    def add(self,text_query,response):
        hech_query = hashpw(text_query.encode('utf-8'),gensalt())
        Controller.create(
            query = hech_query,
            response = response,
            text_query = text_query
        )

    @classmethod
    def delete(cls):
        Controller.delete().where(Controller.id == id).execute()


if __name__ == "__main__":
    Controller.add(
        text_query='Что такое файл',
        response='Это именованная область диска'

    )
    for row in Controller.get():
        print(
            row.id,
            row.query,
            row.response,
            row.response,
            row.text_query
        )


















