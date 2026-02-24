import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models_bmw.utils import files



class Update:

    def __init__(self, cursor):
        self.data = files()
        self.cursor = cursor
    
    def update_model(self):
        model = int(input('''
                    Select a new model:

1 - 1M
2 - M2
3 - M3
4 - M4
5 - M5
6 - M6
7 - M8
                      
'''))
        
        models_map = self.data["models_map"]
        model_car = self.data["model_car"]
    
        if model in models_map:
            model_name = models_map[model]
            print(f'New model selected: {model_name}')
            
            if model_car:
                model_car[-1] = model_name

            else:
                model_car.append(model_name)
        
        else:
            print('invalid model selected!')

        self.update_version()
        self.select_version2()
        self.update_color()
        self.select_color()

    def update_version(self):
        model_car = self.data["model_car"]

        if model_car:
            select_model = model_car[-1]
            self.cursor.execute(f'select version_performance from M_Sport where model = "{select_model}";')
            result = self.cursor.fetchall()

            if not result:
                print("No versions found!")
                return None

            version_map = {}
            for i, (version_performance) in enumerate(result, 1):
                print(f'{i}. {version_performance}')
                version_map[i] = version_performance

            self.data['version_map'] = version_map
            return result
        
        
        else:
            print("No templates selected.")
            return None
        
     
    def select_version2(self):
        version_map = self.data.get('version_map', {})
        version_car = self.data['version_car']
        
        
        model = int(input(f'''
                        Select a new version:       
'''))
        
        if model in version_map:
            version_name = version_map[model]
            print(f'New version selected: {version_name}')
            if version_car:
                version_car[-1] = version_name

            else:
                version_car.append(version_name)
            
        else:
            print('Invalid option!')
            return None
        
    def update_color(self):
        model_car = self.data["model_car"]

        select_color = model_car[-1]
        self.cursor.execute(f'select {select_color} from color;')
        result2 = self.cursor.fetchall()

        if result2:
            self.result2 = result2
            for i, (color) in enumerate(result2, 1):
                print(f'{i}. {color}')
            return result2
        
        else:
            print('No colors available!')
            return []
        
    def select_color(self):
        color_car = self.data["color_car"]

        color1 = int(input('Choose car color: '))
        if 1 <= color1 <= len(self.result2):  
            selected_color = self.result2[color1 - 1][0]  
            
            print(f'New color selected: {selected_color}')
            if color_car:
                color_car[-1]= color1

            else:
                color_car.append(color1)
        else:
            print('Invalid option!')
            return None
        color_car = self.data["color_car"]
