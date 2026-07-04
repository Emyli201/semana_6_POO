from modelos.producto import Producto

# Clase hija Bebida
# Hereda de Producto
class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, disponible=True):
        
        # Reutilizacion del constructor padre
        super().__init__(nombre, precio, disponible)
        
        # Atributo exclusivo de Bebida
        self.volumen_ml = volumen_ml

    # Polimorfismo mediante sobrescritura del metodo
    def mostrar_informacion(self):
        return (
            f"Bebida: {self.nombre} | "
            f"Precio: ${self.obtener_precio()} | "
            f"Volumen: {self.volumen_ml} ml"
        )