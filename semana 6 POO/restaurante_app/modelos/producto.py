# Clase padre Producto
# Contiene atributos comunes para todos los productos del restaurante
class Producto:
    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        
        # Encapsulacion: atributo privado
        self.__precio = precio
        
        self.disponible = disponible

    # Metodo getter para acceder al atributo encapsulado
    def obtener_precio(self):
        return self.__precio

    # Metodo setter con validacion
    # Se valida que el precio no sea negativo ni cero
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: el precio debe ser mayor que 0")

    # Metodo general que sera sobrescrito por las clases hijas
    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Precio: ${self.__precio}"