valor = int(input("Digite o valor que deseja sacar (R$): "))

print(f"\nValor solicitado: R$ {valor}")
print("-" * 40)

if valor < 2:
    print("Valor impossível de sacar (valor mínimo é R$ 2)")
elif valor == 3:
    print(" Valor impossível de sacar com as notas disponíveis")
else:
    resto = valor
    
    notas100 = resto // 100
    resto = resto % 100
    
    notas50 = resto // 50
    resto = resto % 50
    
    notas20 = resto // 20
    resto = resto % 20
    
    notas10 = resto // 10
    resto = resto % 10
    
    notas5 = resto // 5
    resto = resto % 5
    
    notas2 = resto // 2
    resto = resto % 2

    if resto != 0:
        print("Valor impossível de sacar com as notas disponíveis")
    else:
        print("Saque aprovado! Notas entregues:\n")
        
        if notas100 > 0:
            print(f"   Notas de R$ 100: {notas100}")
        if notas50 > 0:
            print(f"   Notas de R$ 50:  {notas50}")
        if notas20 > 0:
            print(f"   Notas de R$ 20:  {notas20}")
        if notas10 > 0:
            print(f"   Notas de R$ 10:  {notas10}")
        if notas5 > 0:
            print(f"   Notas de R$ 5:   {notas5}")
        if notas2 > 0:
            print(f"   Notas de R$ 2:   {notas2}")
        
        print("\n" + "-" * 40)
        print(f"TOTAL SACADO: R$ {valor}")