from calendar import error

from peewee import *

# Первый способ
# Connect to a MySQL database on network.
# mysql_db = MySQLDatabase('BahtA64_HelpDesk',
#                          user='BahtA64_HelpDesk',
#                          password='11111',
#                          host='10.11.13.118',
#                          port=3306)
# Второй способ

def connect():
    try: # удачная попытка
        db = MySQLDatabase(
                    'BahtA64_HelpDesk',
                    user='BahtA64_HelpDesk',
                    password='11111',
                    host='10.11.13.118'
                           )
        return db
    except: # неудачная попытка
        return 'Ошибка'


if __name__ == '__main__':
    print(connect().connect())


