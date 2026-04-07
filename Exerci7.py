import math

def calcular_delta(a, b, c):
    return b**2 - 4*a*c

def resolver_equacao(a, b, c):
    if a == 0:
        return print("Não é uma equação de segundo grau")
    
    delta = calcular_delta(a, b, c)
    
    if delta < 0:
        return print("A equação não possui raízes reais")
    elif delta == 0:
        raiz = -b / (2*a)
        return print(f"Raiz única: x = {raiz}")
    else:
        raiz1 = (-b + math.sqrt(delta)) / (2*a)
        raiz2 = (-b - math.sqrt(delta)) / (2*a)
        return print(f"Raízes: x' = {raiz1} e x'' = {raiz2}")

a = float(input("Digite a: "))
b = float(input("Digite b: "))
c = float(input("Digite c: "))

print("\n" + resolver_equacao(a, b, c))