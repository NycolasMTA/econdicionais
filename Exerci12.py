print("POSIÇÃO ATUAL DO CAVALO:")
linhaAtual = int(input("  Linha (1-8): "))
colunaAtual = int(input("  Coluna (1-8): "))

print("\nPOSIÇÃO DE DESTINO:")
linhaDestino = int(input("  Linha (1-8): "))
colunaDestino = int(input("  Coluna (1-8): "))

if linhaAtual < 1 or linhaAtual > 8 or colunaAtual < 1 or colunaAtual > 8:
    print("\nERRO: Posição atual inválida! (use valores entre 1 e 8)")
elif linhaDestino < 1 or linhaDestino > 8 or colunaDestino < 1 or colunaDestino > 8:
    print("\nERRO: Posição de destino inválida! (use valores entre 1 e 8)")
else:
    diferencaLinha = abs(linhaDestino - linhaAtual)
    diferencaColuna = abs(colunaDestino - colunaAtual)
    
    print("\n" + "-"*40)
    print(f"Posição atual: ({linhaAtual}, {colunaAtual})")
    print(f"Posição destino: ({linhaDestino}, {colunaDestino})")
    print(f"Diferença: {diferencaLinha} linha(s) e {diferencaColuna} coluna(s)")
    print("-"*40)

    if (diferencaLinha == 2 and diferencaColuna == 1) or \
       (diferencaLinha == 1 and diferencaColuna == 2):
        print("\nMOVIMENTO VÁLIDO! O cavalo pode se mover para esta posição.")

        if diferencaLinha == 2:
            print(f"   Movimento: 2 casas na vertical e 1 casa na horizontal")
        else:
            print(f"   Movimento: 1 casa na vertical e 2 casas na horizontal")
    else:
        print("\nMOVIMENTO INVÁLIDO! O cavalo não pode se mover para esta posição.")
        print("   O cavalo se move em formato de 'L': 2 casas em uma direção + 1 casa perpendicular.")