import mysql.connector
import sys

conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="bmw"
)

cursor = conexao.cursor()

def Conect_BMW(cursor, conexao, value):
        try:
            command = f'select model, version_performance, motorization, yearly from M_Sport where model = "{value}";'
            cursor.execute(command)
            a = cursor.fetchall()

            if not a:
                return f'No data found for model: {value}'

            resultado = "\n".join([f"Model: {linha[0]}, Version: {linha[1]}, Motorization: {linha[2]}, Year: {linha[3]}" for linha in a])

            return resultado
        except Exception as e:
            return f'Error: {str(e)}'
        
def models(cursor, conexao):

    models_map = {
1: "ONEM",
2: "M2",
3: "M3",
4: "M4",
5: "M5",
6: "M6",
7: "M8",
        }

    while True: 
        value = int(input('''
        Like a sports BMW, your determination is the engine that accelerates your dreams!
                                        
                                        models in stock:
1 - 1M
2 - M2
3 - M3
4 - M4
5 - M5
6 - M6
7 - M8

'''))
    
        if value in models_map:
            model_name = models_map[value]
            conect = Conect_BMW(cursor, conexao, model_name)
            print(conect)

            question = int(input('''
1 - see another model
2 - Return to home menu
'''))   
            if question == 1:
                continue
                
            elif question == 2:
                print('Returning to the main menu...')
                break
        
            else:
                print('Invalid option!')
                



        else:
            print('Choose a valid option')
            retur = models()
            retur.models(cursor, conexao)

                  



        