from modelos.producto import Producto

# Clase hija Platillo
# Aqui se aplica herencia desde Producto
class Platillo(Producto):
    def __init__(self, nombre, precio, calorias, disponible=True):
        
        # Uso de super() para reutilizar constructor de la clase padre
        super().__init__(nombre, precio, disponible)
        
        # Atributo propio de Platillo
        self.calorias = calorias

    # Polimorfismo:
    # Sobrescritura del metodo mostrar_informacion()
    def mostrar_informacion(self):
        return (
            f"Platillo: {self.nombre} | "
            f"Precio: ${self.obtener_precio()} | "
            f"Calorias: {self.calorias}"
        )