import tienda

def main():
    while True:
        print("\n==============================")
        print(" beinvenido a la teinda de tecnologia escoge una opcion: ")
        print("==============================")
        print("1) teinda")
        print("2) Salir")

        op = input("Elige una opción: ").strip()

        if op == "1":
            tienda.menu()
        elif op == "2":
            print(" Saliendo...")
            break
        else:
            print(" Opción inválida.")

if __name__ == "__main__":
    main()