import json
def cargar_coleccion(nombre_archivo='data.json'):
    try:
        with open(nombre_archivo, 'r') as f:
         return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
def guardar_coleccion(nombre_archivo, coleccion = 'data.json'):
    with open(nombre_archivo, 'w') as f:
        json.dump(coleccion, f, indent=4) 
        
