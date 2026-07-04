# Clase de servicio
# Administra los productos registrados del restaurante
class Restaurante:

    def __init__(self):
        # Lista donde se almacenan los objetos Platillo y Bebida
        self.productos = []

    # Agrega un objeto de tipo Platillo
    def agregar_platillo(self, platillo):
        self.productos.append(platillo)

    # Agrega un objeto de tipo Bebida
    def agregar_bebida(self, bebida):
        self.productos.append(bebida)

    # Muestra todos los productos registrados
    # Aqui se evidencia el polimorfismo, ya que el mismo metodo
    # mostrar_informacion() responde de forma diferente segun
    # el tipo de objeto (Platillo o Bebida).
    def mostrar_productos(self):
        print("\n----- MENU DEL RESTAURANTE -----")
        for producto in self.productos:
            print(producto.mostrar_informacion())
         print()