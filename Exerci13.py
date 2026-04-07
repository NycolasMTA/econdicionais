import math

print("DADOS DO CÍRCULO:")
xc = float(input("  Coordenada X do centro: "))
yc = float(input("  Coordenada Y do centro: "))
raio = float(input("  Raio do círculo: "))

print("\nDADOS DO PONTO:")
x = float(input("  Coordenada X do ponto: "))
y = float(input("  Coordenada Y do ponto: "))

if raio < 0:
    print("\nERRO: O raio não pode ser negativo!")
else:
    distancia = math.sqrt((x - xc)**2 + (y - yc)**2)
    
    print("\n" + "-"*40)
    print(f"Centro do círculo: ({xc}, {yc})")
    print(f"Raio do círculo: {raio}")
    print(f"Ponto: ({x}, {y})")
    print(f"Distância do ponto ao centro: {distancia:.4f}")
    print("-"*40)
    
    tolerancia = 0.0001
    
    if abs(distancia - raio) < tolerancia:
        print("\nO ponto está NA BORDA do círculo.")
    elif distancia < raio:
        print("\nO ponto está DENTRO do círculo.")
    else:
        print("\nO ponto está FORA do círculo.")