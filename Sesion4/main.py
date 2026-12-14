class Producto:
    """ Clase Producto: Almacena un nombre y precio de un articulo."""
    def __init__(self, nombre: str,precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """ Getter: permite acceder a .precio """
        return self._precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """ Setter: Asigna el valor del precio"""
        if precioNuevo <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self._precio = precioNuevo

    def __str__(self) -> str:
        """ Convierte a string """
        return f"Producto: {self.nombre} | {self.precio}"



## Getter y Setter
productoRandom = Producto("Telefono", 1800.50)

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio:.2f}")

productoRandom.nombre = "Laptop"
productoRandom.precio = 3500.25

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio:.2f}")

# Metodos mágicos
print(f"Metodo magico: {productoRandom}")

print("-------------")

## Herencia y Mixin

class LogsMixin: 
    def log_data(self, mensaje: str):
        print(f"Ejecución de servicio - {mensaje}")

class Cliente(LogsMixin):
    def ejecutar_proceso(self):
        print("Genera un pago")
        self.log_data("Desde cliente")

class Proveedor(LogsMixin):
    def ejecutar_venta(self):
        print("Procede con algun trigger de BD")
        self.log_data("Desde proveedor")

clienteA = Cliente()
proveedorB = Proveedor()

proveedorB.ejecutar_venta()
clienteA.ejecutar_proceso()

print("-------------")

class Motor: 
    def __init__(self, tipo: str):
        self.tipo = tipo

class Rueda:
    def __init__(self, tamanio: int):
        self.tamanio = tamanio

class Auto:
    def __init__(self, motor: Motor, ruedas: list[Rueda]):
        self.motor = motor 
        self.ruedas = ruedas
    def encender(self, signal: bool):
        ## Modifica la propiedad de encendido del auto
        if signal:
            print("Auto encendido")
        else:
            print("Auto apagado")


motor = Motor("V8")
ruedas = [Rueda(18), Rueda(18), Rueda(18), Rueda(18)]
auto = Auto(motor, ruedas)
auto.encender(False)

print("-------------")

## DataClass

from dataclasses import dataclass

@dataclass
class ProductoDto:
    nombre: str
    precio: float

productoDto2 = ProductoDto("Teclado", 456.54)
print(f"Producto de dataclass: {productoDto2.nombre}")

print("-------------")

## Patrones de diseño

class Singleton: 
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

obj1 = Singleton()
obj2 = Singleton()

print(obj1 is obj2)










######

######
# 156
from dependency_injector import containers, providers
 
class Logger:
    def info(self, mgs):
        print(f"[INFO] -- {mgs}")
       
 
class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos --- {data}")
       
class ServicioOrden:
    def __init__(self, logger, repo):
        self.logger = logger
        self.repo = repo
       
    def procesar(self):
        self.logger.info("Procesando orden...")
        self.repo.guardar("Guardando")
       
class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Factory(Repositorio)
    service_orden = providers.Factory(ServicioOrden, repo=repo, logger=logger)
   
 
container_inyector = Container()
 
servicio_orden_inyectado = container_inyector.service_orden()
 
servicio_orden_inyectado.procesar()