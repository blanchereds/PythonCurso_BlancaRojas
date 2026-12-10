class Producto:
    """ Clase Producto: Almacena un nombre y precio de un articulo.
    """
    def __init__(self, nombre: str,precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """ Getter: permite acceder a .precio """
        return self.precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """ Setter: Asigna el valor del precio"""
        self.precio = precioNuevo

productoRandom = Producto("Telefono", 1800.50)

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio:.2f}")

productoRandom.nombre = "Laptop"
productoRandom.precio = 3500.25

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio:.2f}")
