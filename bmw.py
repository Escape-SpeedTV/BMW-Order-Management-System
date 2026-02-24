from models_bmw.models import models, cursor, conexao
from Build.build_bmw import main_build, dados as mapa, select_option, car_color
from models_bmw.utils import files
from Build.client import data
from data import insert_client

def main():

    while True:
        option = int(input('''
                   Welcome to BMW Motorsport
1 - Models
2 - Build Your own
3 - Service
4 - Protocol number  
                   '''))

        match option:
            case 1:
                models(cursor, conexao)

            case 2:
                main_build()

                while True:
                    question1 = int(input('''
                    Just 1 step left to own your newest BMW
1 - Proceed with your order
2 - Make any changes
3 - Return to main menu
'''))
                    
                    match question1:     
                        case 1:
                            user_data =  data()
                            insert_client(user_data)
                            break
                        case 2:
                            Finalization = True
                            while Finalization:
                                change = int(input('''
                        Which option do you want to change?
1 - Model
2 - Version
3 - Color
0 - Return
'''))
                                match change:
                                    case 1:
                                        main_build()

                                    case 2:
                                        select_option(cursor, mapa['version_map'], mapa['version_car'], mapa['model_car'])
                                        continue
                                    
                                    case 3:
                                        car_color(cursor, mapa['color_car'], mapa['model_car'])
                                        continue
                                    
                                    case 0:
                                        Finalization = False
                                        
                                    case _:
                                        print("""
Error! Something unexpected happened, please try again.
""")
                                        

                        
                        case 3:
                            main()

if __name__ == "__main__":
    main()

        