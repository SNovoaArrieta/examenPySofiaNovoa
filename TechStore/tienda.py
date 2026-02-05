from .io_json import guardar_lista, cargar_lista

Datos = "inventario.json"

def _pedir_float(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Debes ingresar un valor valido.")

def cargar():
    return guardar_lista(Datos)

def _pedir_int(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debes ingresar un número entero.")  
def mostrar(inventario):
    if not inventario:
        print("cargando productos.")
        return
    print("\n--- prodcutos ---")
    for i, p in enumerate(inventario, start=1):
        print(f"{i}. {p['nombre']} | {p['precio']} | stock: {p['cantidad']}")

def guardar(invetario):
    cargar_lista(Datos)

def agregar(inventario):
    nombre = input("Nombre del producto: ").strip()
    precio = _pedir_float("precio del producto: ")
    cantidad = _pedir_int("ingresa la cantidad del producto: ")
    if precio< 0:
        print("El precio no puede ser negativo.")
        return

    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    print("producto agregado.")

def actulizar():{
 
}

def menu():
    inventario = cargar()
    while True:
        print("inventario: ")
        print("1) Agregar producto")
        print("2) Actualizar inventario")
        print("3) Mostrar productos")
        print("4) Guardar y volver")

        op = input("Opción: ").strip()
        if op == "1":
            agregar(inventario)
        elif op == "2":
            actulizar(inventario)
        elif op == "3":
            mostrar(inventario)
        elif op == "4":
            guardar(inventario)
            print("Guardado. Volviendo al menú principal...")
            return
        else:
            print("Opción inválida.")
