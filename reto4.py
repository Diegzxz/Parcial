linea1 = input().split()
n = int(linea1[0])
k = int(linea1[1])
respuestas = list(map(int, input().split()))

copias_totales = 0
copias_detectadas = 0

for i in range(1, n):
    if respuestas[i] in respuestas[:i]:
        copias_totales += 1
    if respuestas[i] in respuestas[max(0, i - k):i]:
        copias_detectadas += 1

print(copias_totales, copias_detectadas)
