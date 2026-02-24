import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'models_bmw')))



def files():
    age = []
    #protocol = []
    model_car = []
    version_car = []
    color_car = []


    models_map = {
    1: "ONEM",
    2: "M2",
    3: "M3",
    4: "M4",
    5: "M5",
    6: "M6",
    7: "M8",
            }

    version_map = {
    1: "Standard",
    2: "Competition",
    3: "CS",
    4: "GTS",
    5: "Competition Package",
    6: "Gran Coupe",
    7: "Competition Edition",
    8: "Standard Coupe",
    9: "First Edition",
    10: "Competition xDrive",
    11: "Competition Coupe",
    12: "Competition Convertible"
    }

    return {
        "age": age,
        "model_car": model_car,
        "version_car": version_car,
        "color_car": color_car,
        "models_map": models_map,
        "version_map": version_map,
    }

#Colocar o protocol no 'return' caso veja necessidade.
