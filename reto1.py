datos = input().split()
salario_base = float(datos[0])
horas_extras = int(datos[1])
bonificacion = int(datos[2])

hora_normal = salario_base / 192
pago_extras = horas_extras * hora_normal * 1.25
bonif = 0.05 * salario_base if bonificacion == 1 else 0
salario_total = salario_base + pago_extras + bonif
descuentos = salario_total * (0.035 + 0.04 + 0.01)
salario_final = salario_total - descuentos

print(round(salario_final, 1))
