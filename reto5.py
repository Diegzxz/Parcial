inventario = {
    1: {"nombre": "Manzanas", "precio": 5000.0, "inventario": 25},
    2: {"nombre": "Limones", "precio": 2300.0, "inventario": 15},
    3: {"nombre": "Peras", "precio": 2700.0, "inventario": 33},
    4: {"nombre": "Arandanos", "precio": 9300.0, "inventario": 5},
    5: {"nombre": "Tomates", "precio": 2100.0, "inventario": 42},
    6: {"nombre": "Fresas", "precio": 4100.0, "inventario": 3},
    7: {"nombre": "Helado", "precio": 4500.0, "inventario": 41},
    8: {"nombre": "Galletas", "precio": 500.0, "inventario": 8},
    9: {"nombre": "Chocolates", "precio": 3500.0, "inventario": 80},
    10: {"nombre": "Jamon", "precio": 15000.0, "inventario": 10},
}

operacion = input()
datos = input().split()
codigo = int(datos[0])
nombre = datos[1]
precio = float(datos[2])
inv = int(datos[3])

error = False

if operacion == "AGREGAR":
    if codigo in inventario:
        error = True
    else:
        inventario[codigo] = {"nombre": nombre, "precio": precio, "inventario": inv}
elif operacion == "BORRAR":
    if codigo not in inventario:
        error = True
    else:
        del inventario[codigo]
elif operacion == "ACTUALIZAR":
    if codigo not in inventario:
        error = True
    else:
        inventario[codigo] = {"nombre": nombre, "precio": precio, "inventario": inv}

if error:
    print("ERROR")
else:
    mayor = max(inventario.values(), key=lambda x: x["precio"])["nombre"]
    menor = min(inventario.values(), key=lambda x: x["precio"])["nombre"]
    precios = [p["precio"] for p in inventario.values()]
    promedio = round(sum(precios) / len(precios), 1)
    valor = sum(p["precio"] * p["inventario"] for p in inventario.values())
    print(f"{mayor} {menor} {promedio} {valor}")
