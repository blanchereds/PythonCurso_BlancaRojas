# Lista
productos = [{"nombre":"Hamburguesa", "precio": 30,"disponible": True},
             {"nombre":"Papas", "precio": 20,"disponible": False},
             {"nombre":"Helado", "precio": 10,"disponible": True}]
for producto in productos:
    if producto["disponible"] == True:
       print("Producto disponible: ", producto["nombre"])

#Costo primer producto x 2
print("Costo de dos unidades de hamburguesa: ", productos[0]["precio"]*2)
