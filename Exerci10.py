senha = input("Digite sua senha: ")

if len(senha) < 8:
    print("\nInválida - A senha deve ter pelo menos 8 caracteres")
else:
    temMaiuscula = False
    temMinuscula = False
    temNumero = False
    temEspecial = False
    especiais = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"

    for caractere in senha:
        if caractere.isupper(): 
            temMaiuscula = True
        elif caractere.islower(): 
            temMinuscula = True
        elif caractere.isdigit(): 
            temNumero = True
        elif caractere in especiais: 
            temEspecial = True

    print("\n" + "-"*40)
    print(f"Sua senha: {senha}")
    print("-"*40)
    
    if temMaiuscula and temMinuscula and temNumero and temEspecial:
        print("FORTE - Letras maiúsculas, minúsculas, números e caracteres especiais")
    
    elif (temMinuscula or temMaiuscula) and temNumero:
        print("MÉDIA - Mistura de letras e números")
    
    elif temMinuscula or temNumero:
        print("FRACA - Apenas letras minúsculas ou apenas números")
    
    else:
        print("FRACA - Senha fraca")

    print("\nDetalhes da senha")
    print(f"Comprimento: {len(senha)} caracteres")
    print(f"Letras maiúsculas: {'Sim' if temMaiuscula else 'Não'}")
    print(f"Letras minúsculas: {'Sim' if temMinuscula else 'Não'}")
    print(f"Números: {'Sim' if temNumero else 'Não'}")
    print(f"Caracteres especiais: {'Sim' if temEspecial else 'Não'}")