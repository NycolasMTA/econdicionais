numero = int(input("Digite um número inteiro de exatamente 5 dígitos: "))

if numero < 10000 or numero > 99999:
    print("\nERRO: O número deve ter exatamente 5 dígitos!")
else:
    digito1 = numero // 10000 
    digito2 = (numero // 1000) % 10 
    digito3 = (numero // 100) % 10 
    digito4 = (numero // 10) % 10  
    digito5 = numero % 10  

    print(f"\nDígitos do número {numero}:")
    print(f"  d1 = {digito1}")
    print(f"  d2 = {digito2}")
    print(f"  d3 = {digito3}")
    print(f"  d4 = {digito4}")
    print(f"  d5 = {digito5}")
    
    if digito1 == digito5 and digito2 == digito4:
        print("\n" + "-"*40)
        print(f"O número {numero} é um PALÍNDROMO!")
        print(f"   Lido de trás para frente: {digito5}{digito4}{digito3}{digito2}{digito1}")
        print("-"*40)
    else:
        print("\n" + "-"*40)
        print(f"O número {numero} NÃO é um palíndromo.")
        print(f"   Lido de trás para frente: {digito5}{digito4}{digito3}{digito2}{digito1}")
        print("-"*40)