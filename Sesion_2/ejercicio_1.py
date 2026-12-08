def precio_final(a: float) -> float:
    return a * 1.16

precio_articulo = 1000
print("Precio del articulo: $", precio_articulo)
print("Precio con IVA: $", precio_final(precio_articulo))