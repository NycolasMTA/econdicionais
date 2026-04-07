valor1 = int(input("Valor do primeiro lado: "))
valor2 = int(input("Valor do segundo lado: "))
valor3 = int(input("Valor do terceiro lado: "))

if (valor1 + valor2 > valor3 and valor1 + valor3 > valor2 and valor2 + valor3 > valor1):
    print("Ele é um triangulo válido")
    if (valor1 == valor2 == valor3):
        print("O triângulo é equilatero.")
    else:
        if (valor1 == valor2 != valor3 or valor1 == valor3 != valor2 or valor2 == valor3 != valor1):
            print("O triângulo é isósceles")
        else:
            if (valor1 != valor2 != valor3):
                print("O triângulo é escaleno")
            else:
                if (valor1**2 + valor2**2) == valor3**2 or (valor1**2 + valor3**2) == valor2**2 or (valor2**2 + valor3**2) == valor1**2:
                    print("O triângulo é retângulo")
                else:
                    print("Não é um triangulo.")
else:
    print("Erro")

