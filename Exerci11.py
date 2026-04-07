def retanguloValido(x_sup_esq, y_sup_esq, x_inf_dir, y_inf_dir):
    return x_sup_esq < x_inf_dir and y_sup_esq > y_inf_dir

def verificarSobreposicao(r1, r2):

    x1_esq, y1_sup, x1_dir, y1_inf = r1
    x2_esq, y2_sup, x2_dir, y2_inf = r2

    if x1_dir <= x2_esq or x1_esq >= x2_dir or y1_inf >= y2_sup or y1_sup <= y2_inf:
        return False, None

    x_sobrep_esq = max(x1_esq, x2_esq)
    y_sobrep_sup = min(y1_sup, y2_sup)
    x_sobrep_dir = min(x1_dir, x2_dir)
    y_sobrep_inf = max(y1_inf, y2_inf)
    
    largura = x_sobrep_dir - x_sobrep_esq
    altura = y_sobrep_sup - y_sobrep_inf
    area = largura * altura
    
    return True, area

def mostrarResultado(sobrepoe, area):
    print("\n" + "-"*40)
    if sobrepoe:
        print("Os retângulos se SOBREPÕEM!")
        if area > 0:
            print(f"Área de sobreposição: {area:.2f}")
    else:
        print("Os retângulos NÃO se sobrepõem")
    print("-"*40)

def lerRetangulo(numero):
    print(f"RETÂNGULO {numero}:")
    x_esq = float(input("  X do canto superior esquerdo: "))
    y_sup = float(input("  Y do canto superior esquerdo: "))
    x_dir = float(input("  X do canto inferior direito: "))
    y_inf = float(input("  Y do canto inferior direito: "))
    return (x_esq, y_sup, x_dir, y_inf)

r1 = lerRetangulo(1)
r2 = lerRetangulo(2)

if not retanguloValido(*r1):
    print("\nERRO: Retângulo 1 inválido!")
elif not retanguloValido(*r2):
    print("\nERRO: Retângulo 2 inválido!")
else:
    sobrepoe, area = verificarSobreposicao(r1, r2)
    mostrarResultado(sobrepoe, area)