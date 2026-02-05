import json
import os

def asegurar_directorio(path_archivo: str) -> None:
    carpeta = os.path.dirname(path_archivo)
    if carpeta and not os.path.exists(carpeta):
        os.makedirs(carpeta)

def cargar_lista(path_archivo: str) -> list:
    try:
        with open(path_archivo, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def guardar_lista(path_archivo: str, data: list) -> None:
    asegurar_directorio(path_archivo)
    with open(path_archivo, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)