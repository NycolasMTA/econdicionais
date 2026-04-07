import math
Altura = float(input("Qual a altura inicial: "))

if Altura < 0:
    print("Altura invalida: a altura não pode ser negativa")
else:
    g = -9.8

    t = math.sqrt((-2 * Altura) / g)

print(f"O tempo de queda é: {t:.2f} segundos")