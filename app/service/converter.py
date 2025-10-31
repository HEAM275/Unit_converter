from fastapi import HTTPException, status

Converter_Factor = {
    "Lengths_Choices" : {
    'milimetros': 0.001,
    'centimetros':0.01,
    'metros':1,
    'kilometros':1000,
    'pulgadas': 0.0254,
    'pies':0.3048,
    'yardas':0.9144,
    'millas':1609.34
    },

    "Weights_Choices" : {
    'onzas':0.0283495,
    'libras':0.453592,
    'miligramos':0.000001,
    'gramos':0.001,
    'kilogramos':1
    },
    "Speed_Choices": {
        "km/h": 1.0,           
        "m/s": 3.6,            
        "mph": 1.60934,        
        "nudos": 1.852         
    }
}

def convertir_lengths(value: float, unit_from: str, unit_to:str ):
    choices = Converter_Factor['Lengths_Choices']
    if unit_from not in choices or unit_to not in choices:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail= 'Unidad no soportada')
    result = value * choices[unit_from]/choices[unit_to]
    return result

def convertir_weight(value: float, unit_from: str, unit_to: str):
    choices = Converter_Factor['Weights_Choices']
    if unit_from not in choices or unit_to not in choices:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail='Unidad de medida no soportada')
    result = value * choices[unit_from]/choices[unit_to]
    return result

def converter_temperature(value:float, unit_from:str, unit_to:str):
    if unit_from == unit_to:
        return value
    # Convertir a Celsius primero
    if unit_from == "Celsius":
        celsius = value
    elif unit_from == "Fahrenheit":
        celsius = (value - 32) * 5/9
    elif unit_from == "Kelvin":
        celsius = value - 273.15
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Unidad de temperatura de origen no soportada.")
    
    if unit_to == "Celsius":
        return celsius
    elif unit_to == "Fahrenheit":
        return celsius * 9/5 + 32
    elif unit_to == "Kelvin":
        return celsius + 273.15
    else:
        raise HTTPException(status_code=400, detail="Unidad de temperatura de destino no soportada.")

def convertir_speed(value: float, unit_from: str, unit_to: str):
    choices = Converter_Factor['Speed_Choices']
    if unit_from not in choices or unit_to not in choices:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unidad de velocidad no soportada"
        )
    # Convertir a km/h, luego a la unidad deseada
    value_in_kmh = value * choices[unit_from]
    result = value_in_kmh / choices[unit_to]
    return result