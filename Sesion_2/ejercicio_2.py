from functools import wraps
from time import perf_counter

def medir(funcion):
    @wraps(funcion)
    def envoltura(*args, **kwargs):
        inicio = perf_counter()
        resultado = funcion(*args, **kwargs)
        print(f"Duración: {perf_counter() - inicio:.6f} s")
        return resultado
    return envoltura

@medir
def precio_final(a: float) -> float:
    return a * 1.16

precio_articulo = 1000

print("Precio con IVA: $", precio_final(precio_articulo))