valores = input().split()
distancia = float(valores[0])
velocidad_max = float(valores[1])
tiempo = float(valores[2])

if distancia < 0 or velocidad_max < 0 or tiempo < 0:
    print("ERROR")
else:
    velocidad_media = (distancia / 1000) / (tiempo / 3600)
    if velocidad_media <= velocidad_max:
        print("OK")
    elif velocidad_media < velocidad_max * 1.20:
        print("MULTA")
    else:
        print("CURSO SENSIBILIZACION")
