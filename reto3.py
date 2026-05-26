n = int(input())
encontradas = []
for _ in range(n):
    valores = input().split()
    banos = int(valores[0])
    habitaciones = int(valores[1])
    tiempo = int(valores[2])
    parques = int(valores[3])
    precio = int(valores[4])
    if banos >= 3 and habitaciones >= 4 and tiempo < 35 and parques >= 4:
        encontradas.append(precio)

if not encontradas:
    print("NO DISPONIBLE")
else:
    for p in encontradas:
        print(p)
