import mysql.connector

from Build.client import main_data
from models_bmw.state import dados

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bmw"
)

cursor = conexao.cursor()

def insert_client(user_data): 

    firstname = user_data['firstname']
    lastname = user_data['lastname']
    contactnumber = user_data['contactnumber']
    numberegister = user_data['number_register']

    def safe_get(lista, nome):
        if isinstance(lista, list) and lista:
            return lista[0]
        else:
            raise ValueError(f"Erro: '{nome}' está vazio. Verifique se todas as etapas foram preenchidas.")

    try:

        model_car = safe_get(dados["model_car"], "model_car")
        version_car = safe_get(dados["version_car"], "version_car")
        color_car = safe_get(dados["color_car"], "color_car")
        #age = safe_get(teste["age"], "age")


        data2 = f'''
        insert into clientt (first_name, last_name, contact_number, order_number, model_car, version, color) values (%s, %s, %s, %s, %s, %s, %s)
        ''' 

        values = (firstname, lastname, contactnumber, numberegister, model_car, version_car, color_car)

        cursor.execute(data2, values)
        conexao.commit()

    except ValueError as e:
        print(e)
        print("Inserção cancelada.")

def main_build3():
    user_data = main_data()  #Captura os dados do cliente 
    insert_client(user_data)

