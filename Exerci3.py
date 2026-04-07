ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print("Ele é um ano bissexto.")
else:
    print("Ele não é um ano bissexto.")
