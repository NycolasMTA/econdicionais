peso = float(input("Digite o peso do pacote (kg): "))
print("\nRegiões disponíveis:")
print("1 - Sudeste")
print("2 - Sul")
print("3 - Nordeste/Norte")
print("4 - Centro-Oeste")
regiao = int(input("Digite o número da região (1-4): "))

print("\nAssinante Premium?")
print("1 - Sim")
print("2 - Não")
premiumInput = int(input("Digite 1 para Sim ou 2 para Não: "))
premium = (premiumInput == 1)

if peso < 0:
    print("\nERRO: Peso não pode ser negativo!")
elif regiao < 1 or regiao > 4:
    print("\nERRO: Região inválida!")
else:
    if regiao == 1:  
        valorBase = 10 + (peso * 2)
        nomeRegiao = "Sudeste"
    elif regiao == 2:  
        valorBase = 15 + (peso * 3)
        nomeRegiao = "Sul"
    elif regiao == 3: 
        valorBase = 25 + (peso * 5)
        nomeRegiao = "Nordeste/Norte"
    else:
        valorBase = 20 + (peso * 4)
        nomeRegiao = "Centro-Oeste"
    
    print("\n" + "-"*50)
    print("CÁLCULO DO FRETE")
    print("-"*50)
    print(f"Região: {nomeRegiao}")
    print(f"Peso: {peso} kg")
    print(f"Valor base: R$ {valorBase:.2f}")

    taxaRisco = 0
    if peso > 20:
        taxaRisco = 30
        print(f"Taxa de risco (peso > 20kg): + R$ {taxaRisco:.2f}")
    
    subtotal = valorBase + taxaRisco
    print(f"Subtotal: R$ {subtotal:.2f}")
    desconto = 0
    if premium:
        desconto = subtotal * 0.20
        print(f"Desconto Premium (20%): - R$ {desconto:.2f}")
    
    valorFinal = subtotal - desconto
    
    print("-"*50)
    print(f"VALOR FINAL DO FRETE: R$ {valorFinal:.2f}")
    print("-"*50)