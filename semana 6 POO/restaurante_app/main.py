from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Funcion que muestra el menu principal
def mostrar_menu():
    print("\n===== SISTEMA DEL RESTAURANTE =====")
    print("1. Registrar platillo")
    print("2. Registrar bebida")
    print("3. Mostrar productos")
    print("4. Salir")


# Funcion para registrar un objeto de tipo Platillo
def registrar_platillo(restaurante):
    nombre = input("Nombre del platillo: ")
    precio = float(input("Precio: "))
    calorias = int(input("Calorias: "))

    platillo = Platillo(nombre, precio, calorias)

    # Agrega el objeto a la lista del restaurante
    restaurante.agregar_platillo(platillo)

    print("Platillo registrado correctamente.")


# Funcion para registrar un objeto de tipo Bebida
def registrar_bebida(restaurante):
    nombre = input("Nombre de la bebida: ")
    precio = float(input("Precio: "))
    volumen = int(input("Volumen (ml): "))

    bebida = Bebida(nombre, precio, volumen)

    # Agrega el objeto a la lista del restaurante
    restaurante.agregar_bebida(bebida)

    print("Bebida registrada correctamente.")


# Funcion principal del programa
def main():

    # Crear objeto de la clase de servicio
    mi_restaurante = Restaurante()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_platillo(mi_restaurante)

        elif opcion == "2":
            registrar_bebida(mi_restaurante)

        elif opcion == "3":

            # Mostrar informacion de los productos

            # Aqui se demuestra polimorfismo:
            # El mismo metodo mostrar_informacion()
            # genera resultados distintos segun el tipo de objeto
            mi_restaurante.mostrar_productos()

        elif opcion == "4":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("Opcion no valida. Intente nuevamente.")


# Punto de inicio del programa
if __name__ == "__main__":
    main()