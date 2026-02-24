#from models_bmw.utils import files
import mysql.connector
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models_bmw.state import dados

conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='bmw'
)

cursor = conexao.cursor()


def build(models_map):
    model = int(input('''
                        Dreamns exist to come true

                    Which model do you want to purchase?
                      
1 - 1M
2 - M2
3 - M3
4 - M4
5 - M5
6 - M6
7 - M8
                      
'''))
    
    if model in models_map:
        model_name = models_map[model]
        print(f'model select: {model_name}')

        if dados["model_car"]:
            dados["model_car"][-1] = model_name
        
        else:
            dados["model_car"].append(model_name)

        dados["version_car"].clear()
        dados["color_car"].clear()
        
        select_option(cursor, dados['version_map'], dados['version_car'], dados['model_car'])
        car_color(cursor, dados['color_car'], dados['model_car'])
    else:
        print('Invalid model selected.')

def select_option(cursor, version_map, version_car, model_car):
    if model_car:
        select_model = model_car[-1]
        cursor.execute(f'select version_performance from M_Sport where model = "{select_model}";')
        result = cursor.fetchall()

        for i, (version_performance) in enumerate(result, 1):
            print(f"{i}. {version_performance}")

    else:
        print("No model selected")
        return
    
    try:
        choice = int(input('Choose a version:'))
        if choice in version_map:
            version_name = version_map[choice]
            print(f'selected version: {version_name}')
            if version_car:
                version_car[-1] = version_name
            else:
                dados['version_car'].append(version_name)
        else:
            print('Invalid option!')
    except ValueError:
        print("Invalid input! Please enter a number")
        
def car_color(cursor, color_car, model_car):
    model_car = dados['model_car']
    if not model_car:
        print("No model selected.")
        return
    
    selectcolor = model_car[-1]
    cursor.execute(f'select {selectcolor} from color;')
    result2 = cursor.fetchall()

    for i, (color,) in enumerate(result2, 1):
        print(f'{i}. {color}')
        
    try:
        choice = int(input('Choose car color: '))
        if 1 <= choice <= len(result2):  
            selected_color = result2[choice - 1][0]  
            print(f'Selected color: {selected_color}')
            if color_car:
                color_car[-1] = selected_color

            else:
                dados['color_car'].append(selected_color)
        else:
            print('Invalid option!')
    except ValueError:
        print('Invalid input! Please enter a number.')
    

def main_build():
    build(dados['models_map'])
    


if __name__ == "__main__":
    main_build()