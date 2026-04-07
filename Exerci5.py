def calcularMulta(velocidadeCarro, limiteVia):
    if limiteVia <= 100:
        tolerancia = 7  
    else:
        tolerancia = limiteVia * 0.07
    
    velocidadeTolerada = limiteVia + tolerancia

    if velocidadeCarro <= velocidadeTolerada:
        return "Isento"

    excesso = velocidadeCarro - velocidadeTolerada

    percentualExcesso = (excesso / velocidadeTolerada) * 100

    if percentualExcesso <= 20:
        return "Média"
    elif percentualExcesso <= 50:
        return "Grave"
    else:
        return "Gravíssima + Suspensão"

def main():
    try:
        velocidade = float(input("Digite a velocidade do carro (km/h): "))
        limite = float(input("Digite o limite da via (km/h): "))
        
        resultado = calcularMulta(velocidade, limite)
        print(f"\nResultado: {resultado}")
        
    except ValueError:
        print("Por favor, digite valores numéricos válidos.")

if __name__ == "__main__":
    main()